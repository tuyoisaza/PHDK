"""Offline completion coverage checks. No probes, permissions or risk acceptance.

Evidence authenticity, applicability and research quality require source review.
This module detects omitted categories and contradictory declared dispositions.
"""
import json
from datetime import date, datetime, timezone
from pathlib import Path, PureWindowsPath
import re

from phdk_crypto_validate import validate as validate_crypto
from phdk_crypto_validate import _unique_object, _reject_non_json_number

CATEGORIES = {"runtime", "dependencies", "frameworks_native", "build_images",
              "data_engines", "cryptography"}
SHA = re.compile(r"[a-f0-9]{40}")


def text(value):
    return isinstance(value, str) and bool(value.strip())


def refs(value):
    return isinstance(value, list) and bool(value) and all(text(x) for x in value)


def validate_owner_choice(value, claim):
    """A recommendation is not a question asked or an owner decision."""
    if not isinstance(value, dict):
        return ["nonautomatic standard application requires owner_choice"]
    errors = []
    status = value.get("status")
    if status not in ("ASKED", "APPROVED", "DECLINED", "EXCLUDED_BY_OWNER"):
        errors.append("invalid owner_choice status")
    for key in ("standard", "recommendation", "impact", "rollback", "next_action"):
        if not text(value.get(key)):
            errors.append("owner_choice missing " + key)
    if not refs(value.get("assessment_evidence")):
        errors.append("owner_choice requires completed assessment evidence")
    if status == "ASKED":
        if not text(value.get("question")) or not text(value.get("question_ref")):
            errors.append("owner_choice requires actual question and conversation reference")
    if status in ("APPROVED", "DECLINED", "EXCLUDED_BY_OWNER"):
        if not text(value.get("owner_source_ref")) or not text(value.get("owner_quote")):
            errors.append("owner_choice needs actual owner response/exclusion; never infer consent")
    if claim == "goal" and status == "ASKED":
        errors.append("unanswered standard-application choice prevents whole-goal completion")
    return errors


def read_inventory(base, relative):
    if not text(relative) or PureWindowsPath(relative).is_absolute():
        raise ValueError("inventory must be a project-relative path")
    path = Path(relative)
    target = (base / path).resolve()
    if path.is_absolute() or ".." in path.parts or not target.is_relative_to(base.resolve()):
        raise ValueError("unsafe inventory path")
    if target.stat().st_size > 1_048_576:
        raise ValueError("inventory too large")
    return json.loads(target.read_text(encoding="utf-8"), object_pairs_hook=_unique_object,
                      parse_constant=_reject_non_json_number)


def validate_completion(data, base, claim="goal", profile=None):
    errors = []
    version = data.get("version")
    # Legacy evidence can still establish publication, never whole-goal coverage.
    if version not in ("1", "2"):
        errors.append("unsupported completion evidence version")
    if version != "2" and claim == "goal":
        errors.append("goal completion requires evidence version 2; legacy records prove delivery only")
    actual_profile = data.get("profile")
    if version == "2" and actual_profile not in ("delivery", "security-maintenance"):
        errors.append("missing/invalid completion profile")
    if data.get("execution_mode") in ("auto", "auto_force") and claim == "goal" and actual_profile != "security-maintenance":
        errors.append("Auto whole-goal completion requires security-maintenance coverage")
    if profile and actual_profile != profile:
        errors.append("requested profile does not match evidence profile")
    required = data.get("required_commitments")
    commitments = data.get("commitments")
    if version == "2":
        if not refs(required) or len(set(required)) != len(required):
            errors.append("required_commitments must contain unique baseline IDs")
        if not isinstance(commitments, dict):
            errors.append("missing commitments mapping")
        elif refs(required):
            if set(required) != set(commitments):
                errors.append("commitments do not match confirmed baseline IDs")
            for key in required:
                row = commitments.get(key)
                if not isinstance(row, dict):
                    errors.append(f"{key}: missing commitment record")
                    continue
                if not refs(row.get("evidence")):
                    errors.append(f"{key}: missing evidence")
                if row.get("status") not in ("DONE", "PENDING", "BLOCKED"):
                    errors.append(f"{key}: invalid commitment status")
                if claim == "goal" and row.get("status") != "DONE":
                    errors.append(f"{key}: unfinished commitment prevents goal completion")
    review = data.get("security_review")
    if actual_profile == "security-maintenance" and not isinstance(review, dict):
        errors.append("security-maintenance requires security_review")
    elif isinstance(review, dict):
        errors.extend(validate_review(review, base, claim))
    return errors


def validate_review(review, base, claim):
    errors = []
    source = review.get("repository_sha")
    if not isinstance(source, str) or not SHA.fullmatch(source):
        errors.append("security review needs exact repository_sha")
    try:
        reviewed = date.fromisoformat(review.get("reviewed_at", ""))
        if reviewed > datetime.now(timezone.utc).date():
            raise ValueError("future review")
    except (TypeError, ValueError):
        errors.append("invalid security reviewed_at")
    if not refs(review.get("input_evidence")):
        errors.append("security review needs input hashes/revision evidence")
    categories = review.get("categories")
    if not isinstance(categories, dict) or set(categories) != CATEGORIES:
        return errors + ["security review must enumerate all six categories exactly once"]
    for name, row in categories.items():
        if not isinstance(row, dict):
            errors.append(f"{name}: invalid coverage row")
            continue
        if row.get("applicability") not in ("APPLICABLE", "NOT_APPLICABLE"):
            errors.append(f"{name}: missing applicability")
        if not text(row.get("rationale")) or not refs(row.get("evidence")):
            errors.append(f"{name}: missing rationale/evidence")
        if row.get("evaluation") not in ("COMPLETE", "INCOMPLETE"):
            errors.append(f"{name}: invalid evaluation")
        if claim == "goal" and row.get("evaluation") != "COMPLETE":
            errors.append(f"{name}: incomplete evaluation")
        for field in ("conclusion", "authorization", "implementation", "verification", "next_action"):
            if not text(row.get(field)):
                errors.append(f"{name}: missing {field}")
        outcome = row.get("disposition")
        if outcome not in ("RESOLVED", "DECISION_REQUIRED", "EXTERNAL_EVIDENCE", "OUTSIDE_SCOPE", "PENDING"):
            errors.append(f"{name}: invalid disposition")
        if claim == "goal" and outcome in ("PENDING", "DECISION_REQUIRED"):
            errors.append(f"{name}: unresolved action/decision prevents goal completion")
        if outcome in ("EXTERNAL_EVIDENCE", "OUTSIDE_SCOPE"):
            if row.get("independent_work_complete") is not True or not text(row.get("boundary")):
                errors.append(f"{name}: external evidence cannot hide independent work")
        if outcome == "OUTSIDE_SCOPE" and not text(row.get("proposal")):
            errors.append(f"{name}: outside-scope decision requires concrete proposal")
        if outcome == "OUTSIDE_SCOPE" or "owner_choice" in row:
            errors.extend(f"{name}: {e}" for e in validate_owner_choice(row.get("owner_choice"), claim))
            if isinstance(row.get("owner_choice"), dict) and row["owner_choice"].get("status") == "APPROVED" and outcome == "OUTSIDE_SCOPE":
                errors.append(f"{name}: approved standard must be reconciled into authorized work")
        remaining = row.get("remaining_authorized_actions")
        if type(remaining) is not int or remaining < 0:
            errors.append(f"{name}: missing valid remaining_authorized_actions")
        elif claim == "goal" and remaining:
            errors.append(f"{name}: authorized work remains")
        if row.get("conclusion") == "NO_COMPATIBLE_CHANGE" and not refs(row.get("support_research")):
            errors.append(f"{name}: negative conclusion requires support research")
    runtime = categories.get("runtime", {})
    if isinstance(runtime, dict) and runtime.get("applicability") == "APPLICABLE":
        if not isinstance(runtime.get("node_present"), bool):
            errors.append("runtime: explicitly identify Node applicability")
        if runtime.get("node_present") is True:
            assessment = runtime.get("major_assessment")
            if not isinstance(assessment, dict):
                errors.append("runtime: missing major compatibility assessment")
            else:
                for key in ("target", "framework", "native_addons", "dependencies",
                            "build_host", "rollback", "recommendation"):
                    if not text(assessment.get(key)):
                        errors.append(f"runtime major assessment: missing {key}")
                if not refs(assessment.get("evidence")):
                    errors.append("runtime major assessment: missing evidence")
                current, target = assessment.get("current_major"), assessment.get("target_major")
                if type(current) is not int or type(target) is not int or min(current, target) < 1:
                    errors.append("runtime assessment needs actual current_major and target_major")
                elif current != target and runtime.get("evaluation") == "COMPLETE":
                    errors.extend("runtime migration: " + e for e in validate_owner_choice(runtime.get("owner_choice"), claim))
                    if claim == "goal" and isinstance(runtime.get("owner_choice"), dict) and runtime["owner_choice"].get("status") == "APPROVED":
                        errors.append("approved runtime migration remains unfinished while current_major differs from target_major")
    crypto = categories.get("cryptography", {})
    if isinstance(crypto, dict) and crypto.get("applicability") == "APPLICABLE":
        try:
            inventory = read_inventory(base, review.get("crypto_inventory"))
            crypto_errors = validate_crypto(inventory)
            errors.extend("crypto inventory: " + e for e in crypto_errors)
            if crypto_errors:
                return errors
            if inventory.get("repository_sha") != source:
                errors.append("crypto inventory and security review source revisions differ")
            boundaries = {b["id"]: b for b in inventory["boundaries"]}
            coverage = review.get("crypto_coverage")
            if not boundaries or not isinstance(coverage, dict) or set(coverage) != set(boundaries):
                return errors + ["crypto coverage must map every inventory boundary exactly once"]
            for key, boundary in boundaries.items():
                row = coverage[key]
                if not isinstance(row, dict):
                    errors.append(f"{key}: invalid boundary assessment")
                    continue
                if not refs(row.get("research")) or not text(row.get("next_action")):
                    errors.append(f"{key}: missing peer research/next action")
                if row.get("evaluation") not in ("COMPLETE", "INCOMPLETE"):
                    errors.append(f"{key}: invalid evaluation")
                if claim == "goal" and row.get("evaluation") != "COMPLETE":
                    errors.append(f"{key}: incomplete boundary evaluation")
                action = row.get("action")
                if action not in ("DONE", "NONE", "AUTHORIZED_PENDING", "DECISION_REQUIRED", "EXTERNAL_EVIDENCE", "OUTSIDE_SCOPE"):
                    errors.append(f"{key}: invalid action")
                if claim == "goal" and action in ("AUTHORIZED_PENDING", "DECISION_REQUIRED"):
                    errors.append(f"{key}: unresolved crypto action")
                if action == "OUTSIDE_SCOPE":
                    if row.get("independent_work_complete") is not True or not text(row.get("boundary")) or not text(row.get("proposal")):
                        errors.append(f"{key}: outside-scope action requires boundary and concrete proposal")
                    errors.extend(f"{key}: {e}" for e in validate_owner_choice(row.get("owner_choice"), claim))
                    if isinstance(row.get("owner_choice"), dict) and row["owner_choice"].get("status") == "APPROVED":
                        errors.append(f"{key}: approved crypto action cannot remain outside scope")
                if boundary["status"] == "PQC_GAP" and action in ("DONE", "NONE"):
                    errors.append(f"{key}: crypto gap cannot be resolved/no-action")
                if boundary["status"] in ("UNVERIFIED", "PQC_GAP") and action == "EXTERNAL_EVIDENCE":
                    if row.get("independent_work_complete") is not True or not text(row.get("boundary")):
                        errors.append(f"{key}: unknown external evidence needs bounded disposition")
                if boundary["status"] == "PQC_GAP" and action == "EXTERNAL_EVIDENCE":
                    errors.append(f"{key}: known implementation gap is not deferred verification")
                if boundary["status"] == "UNVERIFIED" and action in ("DONE", "NONE"):
                    errors.append(f"{key}: unknown protection cannot be closed as resolved")
        except (OSError, ValueError, TypeError, KeyError) as exc:
            errors.append(f"invalid crypto inventory: {exc}")
    return errors
