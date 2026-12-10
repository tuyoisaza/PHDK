#!/usr/bin/env python3
"""Suggest the next Auto action from factual state; never grant authority or execute it.

Local standard-library only: no network, shell, GitHub review lookup or state writes.
Missing bookkeeping calls for internal repair, not a new owner approval.
"""

from phdk_continuity_validate import state_findings

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


MODES = {"auto", "auto_force"}
KINDS = {"work", "review_diff", "required_check", "delivery", "verify_delivery"}
STATES = {"pending", "running", "blocked", "done"}
BLOCKERS = {
    "phdk_human_review",
    "design_choice",
    "real_failure",
    "external_dependency",
    "owner_decision",
    "owner_stop",
}


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def choice(value, options):
    return isinstance(value, str) and value in options


def string_list(value, required=False):
    return (
        isinstance(value, list)
        and (bool(value) or not required)
        and all(nonempty(x) for x in value)
    )


def aware_time(value):
    if not nonempty(value):
        return None
    try:
        stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (TypeError, ValueError, OverflowError):
        return None
    return stamp if stamp.tzinfo is not None else None


def result(disposition, actions=None, **details):
    return {
        "disposition": disposition,
        "actions": actions or [],
        **details,
        "authority": "Advisory only; reconcile with the current user instruction. No action executed.",
    }


def validate(state, mode):
    errors = []
    if not isinstance(state, dict):
        return ["state must be an object"]
    continuity_errors, _ = state_findings(state)
    errors.extend(continuity_errors)
    if not choice(mode, MODES):
        errors.append("current mode must be auto or auto_force")
    if type(state.get("schema_version")) is not int or state["schema_version"] != 1:
        errors.append("schema_version must be 1")
    if state.get("mode") != mode:
        errors.append("recorded mode must be reconciled with the current invocation")
    for key in ("run_id", "repository", "goal", "target_branch", "candidate_ref"):
        if not nonempty(state.get(key)):
            errors.append(f"missing {key}")
    if not string_list(state.get("completion_criteria"), required=True):
        errors.append("completion_criteria must be a nonempty string list")
    if "unresolved_commitments" in state and not string_list(state["unresolved_commitments"]):
        errors.append("unresolved_commitments must be a string list")
    watch = state.get("delivery_watch")
    if not isinstance(watch, dict):
        errors.append("delivery_watch missing; reconstruct factual delivery evidence")
    else:
        if aware_time(watch.get("window_started_at")) is None:
            errors.append("delivery_watch requires timezone-aware window_started_at")
        if not string_list(watch.get("active_milestones")):
            errors.append("delivery_watch active_milestones must be a string list")
        for name in ("active_minutes_before_session", "product_files_pending",
                     "standards_files_pending", "nonprogress_cycles"):
            number = watch.get(name)
            if type(number) is not int or number < 0:
                errors.append(f"delivery_watch {name} must be nonnegative integer")
        if not nonempty(watch.get("observed_source")):
            errors.append("delivery_watch needs observed git/PR source reference")
        if "wip_override_ref" in watch and not nonempty(watch["wip_override_ref"]):
            errors.append("delivery_watch wip_override_ref must cite owner authorization")
        if "allowance_pct_since_delivery" in watch:
            pct = watch["allowance_pct_since_delivery"]
            if type(pct) not in (int, float) or not 0 <= pct <= 100:
                errors.append("delivery_watch allowance percentage must be 0..100")
            if not nonempty(watch.get("allowance_source")):
                errors.append("delivery_watch allowance source must cite host telemetry")
    grant = state.get("authorization")
    if not isinstance(grant, dict):
        errors.append("authorization must record the actual user mandate")
    else:
        for key in ("source_ref", "instruction"):
            if not nonempty(grant.get(key)):
                errors.append(f"authorization missing {key}")
        if not choice(
            grant.get("status"), {"active", "paused", "revoked", "completed"}
        ):
            errors.append("invalid authorization status")
        if not string_list(grant.get("scope"), required=True):
            errors.append("authorization scope must be a nonempty string list")
        if not string_list(grant.get("restrictions")):
            errors.append("authorization restrictions must be a string list")
    steps, blockers = state.get("steps"), state.get("blockers")
    if not isinstance(steps, list) or not steps:
        errors.append("steps must be a nonempty list")
    if not isinstance(blockers, list):
        errors.append("blockers must be a list")
    if errors:
        return errors

    step_ids, blocker_ids = set(), set()
    for item in blockers:
        if not isinstance(item, dict) or not nonempty(item.get("id")):
            errors.append("each blocker needs an id")
            continue
        bid = item["id"]
        if bid in blocker_ids:
            errors.append(f"duplicate blocker {bid}")
        blocker_ids.add(bid)
        if not choice(item.get("kind"), BLOCKERS):
            errors.append(f"{bid}: invalid blocker kind")
        if not nonempty(item.get("reason")):
            errors.append(f"{bid}: missing reason")
        if item.get("kind") == "phdk_human_review":
            # FORCE never demands provenance research to waive a PHDK-only review.
            continue
        for key in ("evidence", "observed_at"):
            if not nonempty(item.get(key)):
                errors.append(f"{bid}: missing actual {key}")
        if item.get("kind") == "real_failure":
            if not nonempty(item.get("failed_operation")):
                errors.append(f"{bid}: missing failed_operation")
            if "repair_action" in item and not nonempty(item["repair_action"]):
                errors.append(f"{bid}: repair_action must describe a concrete action")
        else:
            for key in ("source_ref", "next_action"):
                if not nonempty(item.get(key)):
                    errors.append(f"{bid}: missing {key}")
            # A Design choice is intentional product input, not a failed repair.
            if item.get("kind") != "design_choice" and not string_list(
                item.get("resolution_attempts"), required=True
            ):
                errors.append(f"{bid}: record attempted resolution before waiting")
    for item in steps:
        if not isinstance(item, dict) or not nonempty(item.get("id")):
            errors.append("each step needs an id")
            continue
        sid = item["id"]
        if sid in step_ids:
            errors.append(f"duplicate step {sid}")
        step_ids.add(sid)
        if not choice(item.get("kind"), KINDS) or not choice(
            item.get("status"), STATES
        ):
            errors.append(f"{sid}: invalid kind/status")
        if not nonempty(item.get("action")):
            errors.append(f"{sid}: missing executable action")
        for key in ("depends_on", "blocked_by"):
            if not string_list(item.get(key)):
                errors.append(f"{sid}: {key} must be a string list")
        if item.get("status") == "done" and not nonempty(item.get("evidence")):
            errors.append(f"{sid}: completed step needs observed evidence")
    if errors:
        return errors
    graph = {}
    unresolved_design_ids = {b["id"] for b in blockers if b["kind"] == "design_choice"}
    done = {item["id"] for item in steps if item["status"] == "done"}
    for item in steps:
        sid = item["id"]
        for dep in item["depends_on"]:
            if dep not in step_ids:
                errors.append(f"{sid}: unknown dependency {dep}")
        for bid in item["blocked_by"]:
            if bid not in blocker_ids:
                errors.append(f"{sid}: unknown blocker {bid}")
        if sid in done and any(dep not in done for dep in item["depends_on"]):
            errors.append(
                f"{sid}: completed evidence has an unfinished prerequisite; reconcile and revalidate"
            )
        if sid in done and unresolved_design_ids.intersection(item["blocked_by"]):
            errors.append(
                f"{sid}: completed step retains an unresolved design_choice; record the decision and resolve its blocker"
            )
        graph[sid] = set(item["depends_on"])
    # A dependency-cycle is bookkeeping to repair, not a request for approval.
    while graph:
        ready = {sid for sid, deps in graph.items() if not deps}
        if not ready:
            errors.append("dependency graph contains a cycle or unknown dependency")
            break
        graph = {sid: deps - ready for sid, deps in graph.items() if sid not in ready}
    return errors


def session_boundary(state, now=None):
    """Evaluate the session budget before selecting further work."""
    session = state.get("session")
    if not isinstance(session, dict) or not nonempty(session.get("id")):
        return result("REPAIR_STATE", [
            "Recover the session and its original start. If elapsed time is unknown, hand off now."
        ])
    handoff = "Stop selecting work. Present the checkpoint, status image and fresh-session prompt."
    if session.get("closed") is True:
        return result("SESSION_HANDOFF", ["This session ended. Use its handoff in a fresh conversation."])
    if session.get("close_early") is True:
        return result("SESSION_HANDOFF", [handoff], reason="EARLY_HANDOFF")
    current = now if now is not None else datetime.now(timezone.utc)
    budget = session.get("budget_minutes", 240)
    next_slice = session.get("next_slice_minutes", 0)
    reserve = session.get("closeout_minutes", 15)
    try:
        started = datetime.fromisoformat(session["started_at"].replace("Z", "+00:00"))
        elapsed = (current - started).total_seconds() / 60
    except (KeyError, ValueError, TypeError, AttributeError, OverflowError):
        return result("SESSION_HANDOFF", [handoff], reason="UNKNOWN_START")
    valid_minutes = all(type(value) is int for value in (budget, next_slice, reserve))
    valid_flags = all(type(session.get(key, False)) is bool for key in ("closed", "close_early"))
    if not valid_flags or not valid_minutes or not (1 <= budget <= 240 and reserve > 0 and next_slice >= 0 and elapsed >= 0):
        return result("SESSION_HANDOFF", [handoff], reason="UNRELIABLE_SESSION_BUDGET")
    if elapsed + next_slice + reserve >= budget:
        return result("SESSION_HANDOFF", [handoff], reason="SESSION_BUDGET")
    return None


def delivery_pressure(state, now=None):
    """Read-only delivery stop-loss; carry foreground time across sessions."""
    watch = state["delivery_watch"]
    current = now if now is not None else datetime.now(timezone.utc)
    start = max(aware_time(state["session"]["started_at"]),
                aware_time(watch["window_started_at"]))
    duration = (current - start).total_seconds() / 60
    if duration < -1:
        return result("REPAIR_STATE",
                      ["Reconcile the inconsistent delivery and session clock evidence."])
    minutes = watch["active_minutes_before_session"] + max(0, int(duration))
    allowance = watch.get("allowance_pct_since_delivery")
    wip = len(watch["active_milestones"])
    facts = {
        "active_minutes_without_merge": minutes,
        "unintegrated_product_files": watch["product_files_pending"],
        "unintegrated_standards_files": watch["standards_files_pending"],
        "active_milestones": watch["active_milestones"],
        "allowance_pct_since_delivery": allowance if allowance is not None else "UNKNOWN",
        "scope_frozen": True,
    }
    if minutes >= 120 or watch["nonprogress_cycles"] >= 6 or (
        allowance is not None and allowance >= 50
    ):
        return result("DELIVERY_STOP_LOSS", [
            "No new features or repeat diagnostics. Publish an already safe increment if "
            "possible; otherwise preserve branch and evidence, report exact blocker and "
            "recovery action, then end this invocation without claiming completion."
        ], **facts)
    if minutes >= 75 or watch["nonprogress_cycles"] >= 4 or (
        allowance is not None and allowance >= 35
    ):
        return result("RECOVER_DELIVERY", [
            "Freeze new scope and unrelated PHDK upgrades. Safely integrate and deliver "
            "the smallest coherent existing milestone with required checks, PR/merge and "
            "verified target readback. Do not bypass real gates or run UAT."
        ], **facts)
    if minutes >= 45 or watch["product_files_pending"] >= 100 or (
        wip > 1 and not nonempty(watch.get("wip_override_ref"))
    ) or (allowance is not None and allowance >= 20):
        return result("FOCUS_DELIVERY", [
            "Stop opening fronts. Finish the active value milestone and perform its "
            "safe required check, branch, PR and remote-target verification sequence."
        ], **facts)
    return None


def evaluate(state, mode, now=None):
    # A documented stop remains visible even while unrelated state needs repair.
    grant = state.get("authorization") if isinstance(state, dict) else None
    status = grant.get("status") if isinstance(grant, dict) else None
    if status == "completed":
        # A stale assistant-written COMPLETE is not evidence that outstanding
        # authorized work, checks or publication obligations disappeared.
        steps = state.get("steps") if isinstance(state, dict) else None
        unfinished = [
            item.get("id", "UNKNOWN") for item in steps or []
            if isinstance(item, dict) and item.get("status") != "done"
        ]
        remaining = state.get("unresolved_commitments", []) if isinstance(state, dict) else []
        invalid = validate(state, mode)
        if unfinished or remaining or invalid:
            return result(
                "REPAIR_STATE",
                ["Reconcile the premature or unverified COMPLETE with actual repository facts and the live mandate; resume only if current authorization remains active."],
                premature_completion=True, unfinished_step_ids=unfinished,
                unresolved_commitments=remaining, state_errors=invalid,
            )
        return result(
            "STOPPED", ["The recorded goal ended; do not reactivate it from a file."],
            status=status, state_errors=[],
        )
    if choice(status, {"paused", "revoked"}):
        return result(
            "STOPPED",
            ["Honor the recorded user stop; reconcile bookkeeping only, without restarting work."],
            status=status, state_errors=validate(state, mode),
        )
    errors = validate(state, mode)
    if errors:
        return result(
            "REPAIR_STATE",
            [
                "Repair the record from current task facts and continue; do not ask for renewed permission."
            ],
            errors=errors,
        )
    boundary = session_boundary(state, now)
    if boundary is not None:
        return boundary
    steps = state["steps"]
    by_id = {item["id"]: item for item in state["blockers"]}
    done = {item["id"] for item in steps if item["status"] == "done"}
    pending = [item for item in steps if item["status"] != "done"]
    ignored = sorted(
        {
            bid
            for item in pending
            for bid in item["blocked_by"]
            if mode == "auto_force" and by_id[bid]["kind"] == "phdk_human_review"
        }
    )
    notes = {
        "non_blocking_reviews": ignored,
        "review_disposition": "NON_BLOCKING_BY_MODE" if ignored else "NONE",
    }
    if not pending:
        _, continuity_pending = state_findings(state)
        remaining = state.get("unresolved_commitments", []) + continuity_pending
        if remaining:
            return result(
                "REPAIR_STATE",
                ["Reconcile the unfinished in-scope commitments into executable steps; do not close the goal from a partial delivery."],
                unresolved_commitments=remaining,
                **notes,
            )
        return result(
            "VERIFY_DELIVERY",
            [
                "Verify the actual target content/version and completion evidence before reporting complete."
            ],
            **notes,
        )
    pressure = delivery_pressure(state, now)
    if pressure is not None:
        return pressure
    waiting, ready, repairs = [], [], []
    verification = {
        item["id"]
        for item in pending
        if item["kind"] in {"review_diff", "required_check"}
    }
    for item in pending:
        if any(dep not in done for dep in item["depends_on"]):
            continue
        if item["kind"] in {"delivery", "verify_delivery"} and verification:
            continue
        real = [by_id[bid] for bid in item["blocked_by"] if bid not in ignored]
        external = [
            b
            for b in real
            if b["kind"] in {"external_dependency", "owner_decision", "owner_stop"}
        ]
        if external:
            waiting.extend(
                {
                    "step_id": item["id"],
                    "blocker_id": b["id"],
                    "action": b["next_action"],
                }
                for b in external
            )
            continue
        failures = [b for b in real if b["kind"] == "real_failure"]
        if failures:
            for b in failures:
                repair = (
                    b.get("repair_action")
                    or "Diagnose the observed rejection and repair its cause within the current scope."
                )
                repairs.append(
                    {
                        "step_id": item["id"],
                        "blocker_id": b["id"],
                        "action": repair,
                        "then": f"Revalidate affected checks, retry the failed delivery operation, and verify remote {state['target_branch']}.",
                    }
                )
            continue
        designs = [b for b in real if b["kind"] == "design_choice"]
        if designs:
            if mode == "auto":
                # Present only the current unresolved choice, never a questionnaire.
                b = designs[0]
                waiting.append(
                    {
                        "step_id": item["id"],
                        "blocker_id": b["id"],
                        "reason": "DESIGN_AWAITING_OWNER",
                        "action": b["next_action"],
                    }
                )
            else:
                # FORCE must select first; it must not skip straight to dependent UI.
                ready.append(
                    {
                        "step_id": item["id"],
                        "design_blockers": [b["id"] for b in designs],
                        "action": "Compare the available design alternatives, select and record AGENT_SELECTED_AUTO_FORCE with rationale and visual evidence limits, resolve the design_choice blockers, then continue dependent implementation. Do not wait for PHDK visual approval.",
                    }
                )
            continue
        reviews = [b for b in real if b["kind"] == "phdk_human_review"]
        action = (
            item["action"]
            if not reviews
            else "Perform the pending PHDK technical diff review within current permissions, then continue delivery."
        )
        ready.append({"step_id": item["id"], "action": action})
    if repairs:
        return result(
            "REPAIR_AND_RETRY",
            repairs,
            independent_actions=ready,
            waiting=waiting,
            **notes,
        )
    if ready:
        return result("CONTINUE", ready, waiting=waiting, **notes)
    if waiting:
        if all(item.get("reason") == "DESIGN_AWAITING_OWNER" for item in waiting):
            return result(
                "WAITING_EXTERNAL",
                waiting[:1],
                pending_design_choices=len(waiting),
                **notes,
            )
        return result("WAITING_EXTERNAL", waiting, **notes)
    return result(
        "REPAIR_STATE",
        [
            "Reconcile step dependencies and missing prerequisites internally; do not turn a stale status into a human gate."
        ],
        **notes,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state", required=True, help="Run-local AUTO_STATE.json")
    parser.add_argument(
        "--mode",
        required=True,
        choices=sorted(MODES),
        help="Mode from the current user instruction, not authority restored from a file",
    )
    args = parser.parse_args()
    try:
        state = json.loads(Path(args.state).read_text(encoding="utf-8"))
        outcome = evaluate(state, args.mode)
    except (OSError, ValueError) as exc:
        outcome = result(
            "REPAIR_STATE",
            [
                "Reconstruct the record from the current authorized request and observed progress."
            ],
            errors=[str(exc)],
        )
    print(json.dumps(outcome, ensure_ascii=False, indent=2))
    # An absent/stale record is not a publication control or approval rejection.
    return 0


if __name__ == "__main__":
    sys.exit(main())
