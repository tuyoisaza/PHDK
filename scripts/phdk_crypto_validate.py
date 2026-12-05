#!/usr/bin/env python3
"""Offline cryptography-inventory v1 structure and evidence-consistency checks.

No cryptography, network requests, evidence retrieval or deployment verification.
A consistent record may contain gaps, exceptions and unknowns. Its assertions
must be checked independently; this tool never certifies effective protection.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date, datetime, timezone
import json
from pathlib import Path
import re
import sys

MAX_BYTES = 1_048_576
STATUSES = {"PQC_VERIFIED", "PQC_IMPLEMENTED", "PQC_EXCEPTION", "PQC_GAP",
            "UNVERIFIED", "NOT_APPLICABLE"}
SUPPORT = {"SUPPORTED", "UNSUPPORTED", "UNKNOWN"}
PQC = {
    "tls_key_establishment": {"X25519MLKEM768", "SecP256r1MLKEM768",
                              "SecP384r1MLKEM1024"},
    "key_establishment": {"ML-KEM-512", "ML-KEM-768", "ML-KEM-1024"},
    "signature": {"ML-DSA-44", "ML-DSA-65", "ML-DSA-87"} | {
        f"SLH-DSA-{hash_name}-{size}{variant}"
        for hash_name in ("SHA2", "SHAKE")
        for size in (128, 192, 256) for variant in ("s", "f")},
}
PURPOSES = set(PQC) | {"symmetric_encryption", "password_hashing"}
METHODS = {"tls_key_establishment": "TLS_NEGOTIATION",
           "key_establishment": "KEM_INTEROP",
           "signature": "SIGNATURE_VERIFICATION"}
TOP_KEYS = {"schema_version", "project", "repository_sha", "reviewed_at",
            "boundaries"}
BOUNDARY_KEYS = {"id", "scope", "purpose", "environment", "deployed_revision",
                 "data_class", "confidentiality_years", "owner", "support",
                 "support_evidence", "current_algorithm", "target_algorithm",
                 "status", "implementation", "verification", "exception",
                 "not_applicable_reason", "next_action"}
PROOF_KEYS = {"method", "algorithm", "observed_at", "environment",
              "deployed_revision", "source", "peer_identity", "peer_verified",
              "protocol"}
EXCEPTION_KEYS = {"owner", "reason", "evidence", "review_by", "remediation"}
SHA = re.compile(r"^[0-9a-f]{40}$")
IDENTIFIER = re.compile(r"^[a-z][a-z0-9_.-]{0,79}$")
DAY = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")


def _object(value, keys, path, errors):
    if not isinstance(value, dict):
        errors.append(f"{path}: expected object")
        return False
    if keys - value.keys():
        errors.append(f"{path}: missing required fields")
    if value.keys() - keys:
        errors.append(f"{path}: unexpected fields")
    return True


def _text(value, path, errors, limit=512, nullable=False):
    if value is None and nullable:
        return True
    if (not isinstance(value, str) or not value.strip()
            or len(value) > limit or any(ord(c) < 32 for c in value)):
        errors.append(f"{path}: expected nonempty single-line text (max {limit})")
        return False
    return True


def _choice(value, choices, path, errors):
    if not isinstance(value, str) or value not in choices:
        errors.append(f"{path}: invalid value")
        return False
    return True


def _day(value, path, errors):
    if isinstance(value, str) and DAY.fullmatch(value):
        try:
            return date.fromisoformat(value)
        except ValueError:
            pass
    errors.append(f"{path}: valid YYYY-MM-DD date required")
    return None


def _sha(value, path, errors):
    if not isinstance(value, str) or not SHA.fullmatch(value):
        errors.append(f"{path}: full lowercase 40-character Git SHA required")


def _refs(value, path, errors, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= 20:
        errors.append(f"{path}: expected {minimum}..20 evidence references")
        return
    seen = set()
    for index, item in enumerate(value):
        if _text(item, f"{path}[{index}]", errors):
            if item in seen:
                errors.append(f"{path}: duplicate reference")
            seen.add(item)


def _algorithm(value, purpose, path, errors):
    if value is None or not _text(value, path, errors, 128):
        return
    known_purposes = {kind for kind, algorithms in PQC.items()
                      if value in algorithms}
    if value.startswith(("AES-", "ChaCha20")):
        known_purposes.add("symmetric_encryption")
    if value.startswith(("Argon2", "scrypt", "bcrypt", "PBKDF2")):
        known_purposes.add("password_hashing")
    if known_purposes and purpose not in known_purposes:
        errors.append(f"{path}: primitive does not serve this purpose")


def _proof(boundary, path, reviewed, as_of, errors):
    proof = boundary.get("verification")
    if proof is None:
        return
    if not _object(proof, PROOF_KEYS, path, errors):
        return
    for key in ("algorithm", "environment", "deployed_revision", "source",
                "peer_identity"):
        _text(proof.get(key), f"{path}.{key}", errors)
    _choice(proof.get("method"), set(METHODS.values()), path + ".method", errors)
    purpose = boundary.get("purpose")
    if proof.get("method") != METHODS.get(purpose):
        errors.append(f"{path}.method: does not verify the stated purpose")
    observed = _day(proof.get("observed_at"), path + ".observed_at", errors)
    if observed and (observed > as_of or (reviewed and observed > reviewed)):
        errors.append(f"{path}.observed_at: future or later than review date")
    for key in ("environment", "deployed_revision"):
        if proof.get(key) != boundary.get(key):
            errors.append(f"{path}.{key}: differs from the assessed boundary")
    if proof.get("algorithm") != boundary.get("current_algorithm"):
        errors.append(f"{path}.algorithm: differs from current_algorithm")
    if type(proof.get("peer_verified")) is not bool:
        errors.append(f"{path}.peer_verified: boolean required")
    if purpose == "tls_key_establishment":
        if proof.get("protocol") != "TLSv1.3":
            errors.append(f"{path}.protocol: TLSv1.3 required for hybrid TLS")
    elif proof.get("protocol") is not None:
        errors.append(f"{path}.protocol: must be null outside TLS")


def _boundary(boundary, path, inventory, reviewed, as_of, errors):
    if not _object(boundary, BOUNDARY_KEYS, path, errors):
        return
    for key, maximum in (("id", 80), ("scope", 256), ("environment", 128),
                         ("data_class", 128), ("owner", 128)):
        _text(boundary.get(key), f"{path}.{key}", errors, maximum)
    ident = boundary.get("id")
    if not isinstance(ident, str) or not IDENTIFIER.fullmatch(ident):
        errors.append(f"{path}.id: lowercase stable identifier required")
    for key in ("deployed_revision", "not_applicable_reason", "next_action"):
        _text(boundary.get(key), f"{path}.{key}", errors, nullable=True)
    years = boundary.get("confidentiality_years")
    if years is not None and (type(years) is not int or not 0 <= years <= 1000):
        errors.append(f"{path}.confidentiality_years: integer 0..1000 or null required")
    purpose = boundary.get("purpose")
    purpose_valid = _choice(purpose, PURPOSES, path + ".purpose", errors)
    status = boundary.get("status")
    status_valid = _choice(status, STATUSES, path + ".status", errors)
    support = boundary.get("support")
    _choice(support, SUPPORT, path + ".support", errors)
    _refs(boundary.get("support_evidence"), path + ".support_evidence", errors,
          1 if isinstance(support, str) and support != "UNKNOWN" else 0)
    if not purpose_valid or not status_valid:
        return
    for key in ("current_algorithm", "target_algorithm"):
        _algorithm(boundary.get(key), purpose, f"{path}.{key}", errors)
    implementation = boundary.get("implementation")
    if implementation is not None and _object(
            implementation, {"source", "repository_sha"}, path + ".implementation", errors):
        _text(implementation.get("source"), path + ".implementation.source", errors)
        _sha(implementation.get("repository_sha"), path + ".implementation.repository_sha", errors)
        if implementation.get("repository_sha") != inventory.get("repository_sha"):
            errors.append(f"{path}.implementation: stale source revision")
    _proof(boundary, path + ".verification", reviewed, as_of, errors)
    exception = boundary.get("exception")
    if exception is not None and _object(exception, EXCEPTION_KEYS,
                                          path + ".exception", errors):
        for key in ("owner", "reason", "remediation"):
            _text(exception.get(key), f"{path}.exception.{key}", errors)
        _refs(exception.get("evidence"), path + ".exception.evidence", errors, 1)
        review_by = _day(exception.get("review_by"), path + ".exception.review_by", errors)
        if review_by and review_by <= as_of:
            errors.append(f"{path}.exception.review_by: expired; reassess the exception")
    if status == "NOT_APPLICABLE":
        _text(boundary.get("not_applicable_reason"), path + ".not_applicable_reason", errors)
        if boundary.get("verification") is not None or exception is not None:
            errors.append(f"{path}: NOT_APPLICABLE cannot assert PQC verification or exception")
        if purpose in PQC and any(boundary.get(key) is not None for key in
                                  ("current_algorithm", "target_algorithm", "implementation")):
            errors.append(f"{path}: an existing asymmetric use cannot be NOT_APPLICABLE")
        return
    if boundary.get("not_applicable_reason") is not None:
        errors.append(f"{path}.not_applicable_reason: only for NOT_APPLICABLE")
    if purpose not in PQC:
        errors.append(f"{path}: symmetric encryption/password hashing are NOT_APPLICABLE to PQC migration")
        return
    target = boundary.get("target_algorithm")
    if not isinstance(target, str) or target not in PQC[purpose]:
        errors.append(f"{path}.target_algorithm: standardized PQC primitive for purpose required")
    if status in {"PQC_VERIFIED", "PQC_IMPLEMENTED"}:
        current = boundary.get("current_algorithm")
        if not isinstance(current, str) or current not in PQC[purpose]:
            errors.append(f"{path}.current_algorithm: classical/unknown algorithm cannot claim implemented PQC")
        if support != "SUPPORTED" or not isinstance(implementation, dict):
            errors.append(f"{path}: implemented PQC requires support and source evidence")
    if status == "PQC_VERIFIED":
        proof = boundary.get("verification")
        if not isinstance(proof, dict):
            errors.append(f"{path}: PQC_VERIFIED requires effective verification evidence")
        elif proof.get("peer_verified") is not True:
            errors.append(f"{path}.verification.peer_verified: verified peer required")
        _text(boundary.get("deployed_revision"), path + ".deployed_revision", errors)
    elif boundary.get("verification") is not None:
        errors.append(f"{path}: effective verification is reserved for PQC_VERIFIED")
    if status == "PQC_EXCEPTION":
        if support != "UNSUPPORTED" or not isinstance(exception, dict):
            errors.append(f"{path}: exception requires evidenced unsupported capability; UNKNOWN is insufficient")
        _text(boundary.get("current_algorithm"), path + ".current_algorithm", errors, 128)
    elif exception is not None:
        errors.append(f"{path}: exception record only for PQC_EXCEPTION")
    if status == "PQC_GAP" and support != "SUPPORTED":
        errors.append(f"{path}: PQC_GAP requires established support; use UNVERIFIED for unknowns")
    if status in {"PQC_GAP", "UNVERIFIED", "PQC_EXCEPTION", "PQC_IMPLEMENTED"}:
        _text(boundary.get("next_action"), path + ".next_action", errors)


def validate(inventory, as_of=None):
    """Return consistency violations; never read files or contact peers."""
    errors = []
    if as_of is None:
        as_of = datetime.now(timezone.utc).date()
    if isinstance(as_of, str):
        as_of = _day(as_of, "as_of", errors)
    if type(as_of) is not date:
        return errors or ["as_of: date required"]
    if not _object(inventory, TOP_KEYS, "inventory", errors):
        return errors
    if type(inventory.get("schema_version")) is not int or inventory.get("schema_version") != 1:
        errors.append("schema_version: integer 1 required")
    _text(inventory.get("project"), "project", errors, 128)
    _sha(inventory.get("repository_sha"), "repository_sha", errors)
    reviewed = _day(inventory.get("reviewed_at"), "reviewed_at", errors)
    if reviewed and reviewed > as_of:
        errors.append("reviewed_at: future date")
    boundaries = inventory.get("boundaries")
    if not isinstance(boundaries, list) or not 1 <= len(boundaries) <= 256:
        return errors + ["boundaries: expected 1..256 boundary records"]
    seen = set()
    for index, boundary in enumerate(boundaries):
        path = f"boundaries[{index}]"
        _boundary(boundary, path, inventory, reviewed, as_of, errors)
        ident = boundary.get("id") if isinstance(boundary, dict) else None
        if isinstance(ident, str):
            if ident in seen:
                errors.append(f"{path}.id: duplicate boundary identifier")
            seen.add(ident)
    return errors


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON field")
        result[key] = value
    return result


def _reject_non_json_number(_value):
    raise ValueError("non-JSON number")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--as-of", help="assessment date YYYY-MM-DD (default: today UTC)")
    args = parser.parse_args(argv)
    try:
        with args.inventory.open("rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("inventory exceeds one MiB")
        inventory = json.loads(raw, object_pairs_hook=_unique_object,
                               parse_constant=_reject_non_json_number)
        errors = validate(inventory, args.as_of)
    except (OSError, ValueError, UnicodeError, RecursionError):
        print("INVALID_INVENTORY: unreadable, oversized or malformed JSON", file=sys.stderr)
        return 2
    if errors:
        print(json.dumps({"result": "INCONSISTENT_INVENTORY", "errors": errors}, indent=2))
        return 1
    counts = Counter(item["status"] for item in inventory["boundaries"])
    print(json.dumps({"result": "CONSISTENT_INVENTORY",
                      "as_of": args.as_of or datetime.now(timezone.utc).date().isoformat(),
                      "notice": "Record consistency only; not runtime verification or security clearance.",
                      "status_counts": {status: counts[status] for status in sorted(STATUSES)}}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
