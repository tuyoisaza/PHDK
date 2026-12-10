"""Read-only scope continuity: local Git baseline + current run, never authority.

No fetch, provider access or execution of recorded actions. Owner evidence still
requires independent review; JSON cannot authenticate a conversation or intent.
"""
import json
from datetime import datetime
from pathlib import Path, PureWindowsPath
import re
import subprocess


def text(value):
    return isinstance(value, str) and bool(value.strip())


def ids(value, allow_empty=False):
    return (isinstance(value, list) and (allow_empty or bool(value))
            and all(text(x) for x in value) and len(value) == len(set(value)))


def decode(raw):
    def unique(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError("duplicate continuity field")
            obj[key] = value
        return obj

    def invalid(_):
        raise ValueError("non-JSON number")

    if len(raw) > 1_048_576:
        raise ValueError("continuity record too large")
    value = json.loads(raw, object_pairs_hook=unique, parse_constant=invalid)
    if not isinstance(value, dict):
        raise ValueError("continuity record must be an object")
    return value


def safe_path(value):
    return (text(value) and not PureWindowsPath(value).is_absolute()
            and not Path(value).is_absolute() and ".." not in value.split("/")
            and re.fullmatch(r"[A-Za-z0-9._/-]+", value) is not None)


def scope(state):
    """Replay append-only scope events; reductions need explicit owner evidence."""
    errors = []
    ledger = state.get("scope_ledger")
    if not isinstance(ledger, dict) or not ids(ledger.get("initial_commitments")):
        return set(), set(), ["missing scope_ledger initial commitment IDs"]
    active = set(ledger["initial_commitments"])
    known = set(active)
    changes = ledger.get("changes")
    if not isinstance(changes, list):
        return active, known, ["scope changes must be a list"]
    events = set()
    for change in changes:
        if not isinstance(change, dict) or not text(change.get("id")):
            errors.append("scope change needs an ID")
            continue
        if change["id"] in events:
            errors.append("duplicate scope event")
        events.add(change["id"])
        if not ids(change.get("commitment_ids")):
            errors.append("scope change needs unique commitment IDs")
            continue
        decision = change.get("owner_decision")
        if not isinstance(decision, dict) or any(not text(decision.get(k)) for k in
                                                ("source_ref", "quote", "recorded_at")):
            errors.append("scope change needs traceable owner instruction")
        elif text(decision.get("recorded_at")):
            try:
                if datetime.fromisoformat(decision["recorded_at"].replace("Z", "+00:00")).tzinfo is None:
                    raise ValueError("timestamp must include timezone")
            except ValueError:
                errors.append("scope decision needs a timezone-aware timestamp")
        kind = change.get("kind")
        affected = set(change["commitment_ids"])
        if kind == "ADD":
            if affected & known:
                errors.append("ADD cannot reuse or replace historical commitment IDs")
            active |= affected
            known |= affected
        elif kind == "REMOVE":
            if not affected <= active:
                errors.append("REMOVE references inactive/unknown commitments")
            if not isinstance(decision, dict) or decision.get("explicit_scope_reduction") is not True:
                errors.append("removal requires explicit owner scope reduction")
            if not text(change.get("reason")):
                errors.append("scope reduction needs a reason")
            active -= affected
        else:
            errors.append("scope changes support ADD/REMOVE only; no implicit replacement")
    return active, known, errors


def state_findings(state, require_contract=False):
    """Return (structural/contradiction errors, pending IDs); no source reads."""
    if not isinstance(state, dict):
        return ["state must be an object"], []
    errors, pending = [], []
    enabled = require_contract or "scope_ledger" in state
    if enabled and (type(state.get("schema_version")) is not int or state["schema_version"] != 1):
        errors.append("scope continuity requires AUTO_STATE schema_version 1")
    statuses = ("ACTIVE", "PARTIALLY_DELIVERED", "BLOCKED", "COMPLETE", "STOPPED")
    status = state.get("goal_status")
    if enabled and status not in statuses:
        errors.append("goal_status must be a canonical whole-goal state")
    if "status" in state and state["status"] not in statuses:
        errors.append("custom top-level completion label is not a whole-goal state")
    if "status" in state and status is not None and state["status"] != status:
        errors.append("top-level status conflicts with goal_status")
    active, known, ledger_errors = scope(state) if enabled else (set(), set(), [])
    errors.extend(ledger_errors)
    commitments = state.get("commitments", {})
    if enabled:
        if not isinstance(commitments, dict) or set(commitments) != known:
            errors.append("state commitments must retain all baseline and added IDs")
            commitments = commitments if isinstance(commitments, dict) else {}
        for key in known:
            row = commitments.get(key)
            if not isinstance(row, dict) or row.get("status") not in ("DONE", "PENDING", "BLOCKED", "REMOVED"):
                errors.append(f"{key}: invalid/missing commitment disposition")
                continue
            if not ids(row.get("evidence")):
                errors.append(f"{key}: missing commitment evidence")
            if (row["status"] == "REMOVED") != (key not in active):
                errors.append(f"{key}: removal disagrees with explicit scope history")
            if key in active and row["status"] != "DONE":
                pending.append(key)
    milestones = state.get("milestones", [])
    if not isinstance(milestones, list) or (enabled and not milestones):
        return errors + ["milestones must be a nonempty list"], pending
    seen, mapped = set(), set()
    for row in milestones:
        if not isinstance(row, dict) or not text(row.get("id")):
            errors.append("milestone needs an ID")
            continue
        key = row["id"]
        if key in seen:
            errors.append("duplicate milestone ID")
        seen.add(key)
        if enabled:
            links = row.get("commitment_ids")
            if not ids(links) or not set(links) <= known:
                errors.append(f"{key}: invalid milestone commitment mapping")
                continue
            mapped.update(links)
            if row.get("status") not in ("PENDING", "ACTIVE", "BLOCKED", "COMPLETE", "REMOVED"):
                errors.append(f"{key}: milestone status must separate completion from publication")
            if row.get("delivery_status") not in ("PENDING", "PUBLISHED", "NOT_APPLICABLE"):
                errors.append(f"{key}: invalid milestone delivery status")
            if row.get("delivery_status") in ("PUBLISHED", "NOT_APPLICABLE") and not ids(row.get("evidence")):
                errors.append(f"{key}: milestone needs delivery evidence or inapplicability rationale")
            if row.get("status") == "REMOVED" and set(links) & active:
                errors.append(f"{key}: milestone removed with active commitments")
            if row.get("status") == "COMPLETE":
                if row.get("delivery_status") == "PENDING" or any(
                    commitments.get(c, {}).get("status") != "DONE" for c in set(links) & active
                    if isinstance(commitments.get(c), dict)
                ):
                    errors.append(f"{key}: complete milestone has unfinished work/delivery")
        if row.get("status") not in ("COMPLETE", "REMOVED"):
            pending.append(key)
    if enabled and mapped != known:
        errors.append("milestone coverage omits baseline/added commitments")
    steps = state.get("steps", [])
    if not isinstance(steps, list):
        errors.append("steps must be a list")
    else:
        for row in steps:
            if not isinstance(row, dict) or row.get("status") != "done":
                sid = row.get("id") if isinstance(row, dict) else None
                pending.append(sid if text(sid) else "invalid-step")
    unresolved = state.get("unresolved_commitments", [])
    if not ids(unresolved, allow_empty=True):
        errors.append("invalid unresolved_commitments")
    else:
        pending.extend(unresolved)
    grant = state.get("authorization", {})
    if enabled and (not isinstance(grant, dict) or any(not text(grant.get(k)) for k in
                                                     ("source_ref", "instruction"))):
        errors.append("current authorization needs actual source_ref and instruction")
    if enabled and isinstance(grant, dict) and grant.get("status") == "completed" and status != "COMPLETE":
        errors.append("completed authorization conflicts with whole-goal state")
    completed = status == "COMPLETE" or (isinstance(grant, dict) and grant.get("status") == "completed")
    if completed and pending:
        errors.append("whole-goal completion contradicts unfinished commitments/milestones/steps")
    if enabled:
        next_action = state.get("next_action")
        if not isinstance(next_action, dict) or next_action.get("kind") not in ("WORK", "DECISION", "HANDOFF", "NONE"):
            errors.append("next_action needs a canonical structured kind")
        elif pending and (next_action["kind"] == "NONE" or not text(next_action.get("action"))):
            errors.append("unfinished goal cannot have no next action")
        elif status == "COMPLETE" and next_action["kind"] != "NONE":
            errors.append("complete goal cannot retain an executable next action")
    return errors, sorted(set(pending))


def reconcile(state, baseline, evidence, claim):
    if not isinstance(state, dict) or not isinstance(evidence, dict):
        return ["current state and delivery evidence must be objects"]
    errors, pending = state_findings(state, require_contract=True)
    if not isinstance(baseline, dict):
        return errors + ["missing pinned baseline state"]
    _, _, baseline_errors = scope(baseline)
    errors.extend("baseline: " + e for e in baseline_errors)
    for key in ("run_id", "repository", "target_branch"):
        if not text(state.get(key)) or state.get(key) != baseline.get(key):
            errors.append(f"current and pinned baseline disagree on {key}")
    if evidence.get("run_id") != state.get("run_id"):
        errors.append("delivery evidence run_id does not match active mandate")
    if evidence.get("target_branch") != state.get("target_branch"):
        errors.append("delivery target differs from active mandate")
    if state.get("mode") not in ("auto", "auto_force") or evidence.get("execution_mode") != state.get("mode"):
        errors.append("completion execution_mode must match Auto state")
    authorization = state.get("authorization")
    if not isinstance(authorization, dict) or authorization.get("status") not in ("active", "completed", "paused", "revoked"):
        errors.append("invalid/missing current authorization status")
    elif claim == "goal" and authorization["status"] in ("paused", "revoked"):
        errors.append("stopped authorization cannot establish goal completion")
    old, new = baseline.get("scope_ledger", {}), state.get("scope_ledger", {})
    if isinstance(old, dict) and isinstance(new, dict):
        if old.get("initial_commitments") != new.get("initial_commitments"):
            errors.append("initial mandate baseline was rewritten")
        before, after = old.get("changes"), new.get("changes")
        if not isinstance(before, list) or not isinstance(after, list) or after[:len(before)] != before:
            errors.append("scope history is not append-only")
    current_ms = {m["id"]: m for m in state.get("milestones", [])
                  if isinstance(m, dict) and text(m.get("id"))} if isinstance(state.get("milestones"), list) else {}
    old_ms = baseline.get("milestones")
    if not isinstance(old_ms, list):
        errors.append("baseline milestones missing")
    else:
        for row in old_ms:
            if not isinstance(row, dict) or not text(row.get("id")):
                errors.append("invalid baseline milestone")
                continue
            current = current_ms.get(row["id"])
            if not current or current.get("commitment_ids") != row.get("commitment_ids"):
                errors.append("historical milestone dropped or remapped: " + row["id"])
    active, _, _ = scope(state)
    required = evidence.get("required_commitments")
    if not ids(required, allow_empty=True) or set(required) != active:
        errors.append("completion commitments omit or replace the cumulative mandate")
    records, actual = evidence.get("commitments"), state.get("commitments")
    if isinstance(records, dict) and isinstance(actual, dict):
        for key in active:
            if isinstance(records.get(key), dict) and isinstance(actual.get(key), dict):
                if records[key].get("status") != actual[key].get("status"):
                    errors.append(f"{key}: evidence and continuity status disagree")
    if claim == "goal":
        if pending:
            errors.append("cumulative goal unfinished: " + ", ".join(pending))
        if state.get("goal_status") != "COMPLETE":
            errors.append("goal claim requires COMPLETE whole-goal state")
    return errors


def validate_continuity(evidence, base, claim, git, state_override=None):
    """Read a run's current file and an ancestor Git blob, never search old goals."""
    contract = evidence.get("continuity")
    required = (state_override is not None or evidence.get("execution_mode") in ("auto", "auto_force")
                or "run_id" in evidence or contract is not None)
    if not required:
        return []  # Non-Auto delivery v2 remains compatible.
    if not isinstance(contract, dict):
        return ["Auto completion requires continuity references and pinned baseline"]
    current = state_override or contract.get("state_file")
    baseline_path, sha = contract.get("baseline_path"), contract.get("baseline_commit")
    if not safe_path(current) or not safe_path(baseline_path):
        return ["unsafe/missing continuity paths"]
    if not isinstance(sha, str) or not re.fullmatch(r"[a-f0-9]{40}", sha):
        return ["baseline_commit must be a pinned full Git SHA"]
    try:
        path = (base / current).resolve()
        if not path.is_relative_to(base.resolve()):
            raise ValueError("state symlink escapes evidence directory")
        if path.stat().st_size > 1_048_576:
            raise ValueError("state too large")
        state = decode(path.read_text(encoding="utf-8"))
        merged = evidence.get("merged_commit_sha")
        if not isinstance(merged, str) or not re.fullmatch(r"[a-f0-9]{40}", merged):
            raise ValueError("merged SHA required for baseline ancestry")
        if sha == merged:
            raise ValueError("baseline must precede the closing merge")
        git("merge-base", "--is-ancestor", sha, merged)
        baseline = decode(git("show", sha + ":" + baseline_path))
        return reconcile(state, baseline, evidence, claim)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        return ["continuity proof unavailable: " + str(exc)]
