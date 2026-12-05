"""Offline synthetic inventory regressions; no TLS/network/production testing."""
from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/phdk_crypto_validate.py"
EXAMPLE = ROOT / "examples/cryptography/inventory.example.json"
SCHEMA = ROOT / "schemas/cryptography-inventory.v1.schema.json"
spec = importlib.util.spec_from_file_location("phdk_crypto_validate", SCRIPT)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)
AS_OF = "2026-12-05"


def inventory():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


def verified(purpose="tls_key_establishment", algorithm="X25519MLKEM768"):
    data = inventory()
    boundary = data["boundaries"][0]
    boundary.update(purpose=purpose, status="PQC_VERIFIED",
                    current_algorithm=algorithm, target_algorithm=algorithm,
                    deployed_revision="synthetic-deployment-17", next_action=None)
    boundary["verification"] = {
        "method": validator.METHODS[purpose], "algorithm": algorithm,
        "observed_at": AS_OF, "environment": "synthetic",
        "deployed_revision": "synthetic-deployment-17",
        "source": "synthetic-proof-reference-not-real-evidence",
        "peer_identity": "synthetic-peer", "peer_verified": True,
        "protocol": "TLSv1.3" if purpose == "tls_key_establishment" else None,
    }
    return data


def exception():
    data = inventory()
    boundary = data["boundaries"][0]
    boundary.update(status="PQC_EXCEPTION", support="UNSUPPORTED",
                    current_algorithm="X25519", implementation=None)
    boundary["exception"] = {
        "owner": "example-risk-owner",
        "reason": "Synthetic peer lacks the specified hybrid group.",
        "evidence": ["synthetic-peer-version-compatibility-record"],
        "review_by": "2027-01-31",
        "remediation": "Migrate the identified peer through authorized work.",
    }
    return data


class CryptoInventoryTests(unittest.TestCase):
    def assertInvalid(self, data, contains=None, as_of=AS_OF):
        errors = validator.validate(data, as_of)
        self.assertTrue(errors)
        if contains:
            self.assertIn(contains, "\n".join(errors))

    def test_example_is_explicitly_synthetic_and_unverified(self):
        data = inventory()
        self.assertIn("SYNTHETIC", data["project"])
        self.assertEqual(validator.validate(data, AS_OF), [])
        self.assertFalse(any(b["status"] == "PQC_VERIFIED" for b in data["boundaries"]))
        self.assertTrue(any(b["status"] == "UNVERIFIED" for b in data["boundaries"]))

    def test_three_correct_pqc_purposes(self):
        for purpose, algorithm in (("tls_key_establishment", "X25519MLKEM768"),
                                    ("key_establishment", "ML-KEM-768"),
                                    ("signature", "ML-DSA-65")):
            with self.subTest(purpose=purpose):
                self.assertEqual(validator.validate(verified(purpose, algorithm), AS_OF), [])

    def test_algorithm_name_or_protocol_alone_cannot_claim_pqc(self):
        for algorithm in ("X25519", "AES-256-GCM", "TLS_AES_256_GCM_SHA384",
                          "TLSv1.3", "ML-KEM-768"):
            with self.subTest(algorithm=algorithm):
                data = verified()
                data["boundaries"][0]["current_algorithm"] = algorithm
                data["boundaries"][0]["verification"]["algorithm"] = algorithm
                self.assertInvalid(data, "current_algorithm")

    def test_wrong_primitive_for_purpose(self):
        data = verified("signature", "ML-DSA-65")
        data["boundaries"][0]["current_algorithm"] = "ML-KEM-768"
        self.assertInvalid(data, "primitive does not serve")
        data = inventory()
        data["boundaries"][2]["current_algorithm"] = "ML-DSA-65"
        self.assertInvalid(data, "primitive does not serve")

    def test_missing_observed_evidence_cannot_be_verified(self):
        data = verified()
        data["boundaries"][0]["verification"] = None
        self.assertInvalid(data, "requires effective verification")

    def test_configuration_only_keeps_implemented_status(self):
        data = inventory()
        data["boundaries"][0]["implementation"] = None
        self.assertInvalid(data, "requires support and source evidence")
        data = inventory()
        data["boundaries"][0]["verification"] = verified()["boundaries"][0]["verification"]
        self.assertInvalid(data, "reserved for PQC_VERIFIED")

    def test_tls_requires_peer_verification_and_tls13(self):
        for key, value in (("peer_verified", False), ("peer_verified", "true"),
                           ("protocol", "TLSv1.2"), ("protocol", None),
                           ("method", "KEM_INTEROP")):
            with self.subTest(key=key, value=value):
                data = verified()
                data["boundaries"][0]["verification"][key] = value
                self.assertInvalid(data)

    def test_observation_must_match_algorithm_environment_and_deployment(self):
        for key, value in (("algorithm", "SecP256r1MLKEM768"),
                           ("environment", "another-environment"),
                           ("deployed_revision", "old-deployment")):
            with self.subTest(key=key):
                data = verified()
                data["boundaries"][0]["verification"][key] = value
                self.assertInvalid(data, "differs")

    def test_source_and_deployment_are_distinct_but_each_must_match_its_proof(self):
        data = verified()
        self.assertNotEqual(data["repository_sha"], data["boundaries"][0]["deployed_revision"])
        self.assertEqual(validator.validate(data, AS_OF), [])
        data["boundaries"][0]["implementation"]["repository_sha"] = "b" * 40
        self.assertInvalid(data, "stale source revision")

    def test_future_and_malformed_dates(self):
        for value in ("2026-12-06", "2026-02-30", "today", [], "20261205"):
            with self.subTest(value=value):
                data = verified()
                data["boundaries"][0]["verification"]["observed_at"] = value
                self.assertInvalid(data)
        data = verified()
        data["reviewed_at"] = "2026-12-04"
        self.assertInvalid(data, "later than review")
        data = inventory()
        data["reviewed_at"] = "2026-12-06"
        self.assertInvalid(data, "future")
        self.assertInvalid(inventory(), "as_of", as_of="2026-02-30")

    def test_documented_exception_with_expiry_is_a_record_not_protection(self):
        data = exception()
        self.assertEqual(validator.validate(data, AS_OF), [])
        self.assertEqual(data["boundaries"][0]["current_algorithm"], "X25519")
        self.assertEqual(data["boundaries"][0]["status"], "PQC_EXCEPTION")
        for value in ("2026-12-05", "2026-12-04"):
            data["boundaries"][0]["exception"]["review_by"] = value
            self.assertInvalid(data, "expired")

    def test_unknown_or_supported_capability_cannot_be_an_unsupported_exception(self):
        for support in ("UNKNOWN", "SUPPORTED"):
            data = exception()
            data["boundaries"][0]["support"] = support
            self.assertInvalid(data, "unsupported capability")
        data = exception()
        data["boundaries"][0]["exception"]["evidence"] = []
        self.assertInvalid(data, "evidence references")

    def test_supported_and_unsupported_need_evidence(self):
        for status in ("PQC_IMPLEMENTED", "PQC_GAP"):
            data = inventory()
            data["boundaries"][0].update(status=status, support_evidence=[])
            self.assertInvalid(data, "support_evidence")

    def test_gaps_and_unknowns_are_valid_only_with_action(self):
        data = inventory()
        data["boundaries"][0].update(status="PQC_GAP", current_algorithm="X25519", implementation=None)
        self.assertEqual(validator.validate(data, AS_OF), [])
        data["boundaries"][0]["support"] = "UNKNOWN"
        self.assertInvalid(data, "PQC_GAP requires established support")
        data = inventory()
        data["boundaries"][1]["next_action"] = None
        self.assertInvalid(data, "next_action")

    def test_no_fake_na_for_existing_asymmetric_use_or_fake_pqc_for_aes(self):
        data = inventory()
        data["boundaries"][0].update(status="NOT_APPLICABLE", not_applicable_reason="test")
        self.assertInvalid(data, "existing asymmetric use")
        data["boundaries"][0].update(current_algorithm=None, target_algorithm=None, implementation=None)
        self.assertEqual(validator.validate(data, AS_OF), [])
        data = inventory()
        data["boundaries"][2]["status"] = "PQC_IMPLEMENTED"
        self.assertInvalid(data, "symmetric encryption/password hashing")

    def test_duplicate_boundary_ids_and_unknown_fields(self):
        data = inventory()
        data["boundaries"].append(copy.deepcopy(data["boundaries"][0]))
        self.assertInvalid(data, "duplicate boundary")
        for target in ("top", "boundary", "implementation", "verification", "exception"):
            with self.subTest(target=target):
                data = exception() if target == "exception" else verified()
                obj = data if target == "top" else data["boundaries"][0]
                if target in ("implementation", "verification", "exception"):
                    obj = obj[target]
                obj["unknown_flag"] = True
                self.assertInvalid(data, "unexpected fields")

    def test_malformed_json_types_fail_without_crashing(self):
        for value in (None, [], "text", True, 4):
            with self.subTest(top=value):
                self.assertInvalid(value)
        for key in validator.BOUNDARY_KEYS:
            data = verified()
            data["boundaries"][0][key] = {} if key == "support_evidence" else ["invalid"]
            self.assertInvalid(data)
        data = inventory()
        data["schema_version"] = True
        self.assertInvalid(data, "integer 1")
        data = inventory()
        data["boundaries"][0]["confidentiality_years"] = True
        self.assertInvalid(data, "integer")

    def test_required_fields_and_counts_are_bounded(self):
        for key in validator.TOP_KEYS:
            data = inventory()
            del data[key]
            self.assertInvalid(data)
        data = inventory()
        data["boundaries"] = []
        self.assertInvalid(data)
        data["boundaries"] = [None] * 257
        self.assertInvalid(data)

    def test_schema_names_enums_and_closed_objects_match_validator(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertEqual(set(schema["required"]), validator.TOP_KEYS)
        boundary = schema["$defs"]["boundary"]
        self.assertEqual(set(boundary["required"]), validator.BOUNDARY_KEYS)
        self.assertEqual(set(schema["$defs"]["verification"]["required"]), validator.PROOF_KEYS)
        self.assertEqual(set(schema["$defs"]["exception"]["required"]), validator.EXCEPTION_KEYS)
        for key, choices in (("purpose", validator.PURPOSES), ("status", validator.STATUSES),
                             ("support", validator.SUPPORT)):
            self.assertEqual(set(boundary["properties"][key]["enum"]), choices)
        for obj in (schema, *schema["$defs"].values()):
            self.assertIs(obj["additionalProperties"], False)
            self.assertEqual(set(obj["required"]), set(obj["properties"]))

    def test_cli_counts_never_turn_unknowns_into_clearance(self):
        result = subprocess.run([sys.executable, str(SCRIPT), str(EXAMPLE), "--as-of", AS_OF],
                                capture_output=True, text=True, timeout=5, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["result"], "CONSISTENT_INVENTORY")
        self.assertEqual(report["as_of"], AS_OF)
        self.assertEqual(report["status_counts"]["UNVERIFIED"], 1)
        self.assertEqual(report["status_counts"]["PQC_VERIFIED"], 0)
        self.assertIn("not runtime verification", report["notice"])

    def test_cli_rejects_unreadable_malformed_duplicate_and_inconsistent_input(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "inventory.json"
            for payload, expected in (("{", 2), ('{"schema_version":1,"schema_version":1}', 2),
                                      ('{"number":NaN}', 2), ("{}", 1),
                                      (" " * (validator.MAX_BYTES + 1), 2)):
                with self.subTest(expected=expected, length=len(payload)):
                    path.write_text(payload, encoding="utf-8")
                    result = subprocess.run([sys.executable, str(SCRIPT), str(path), "--as-of", AS_OF],
                                            capture_output=True, text=True, timeout=5, check=False)
                    self.assertEqual(result.returncode, expected)
            path.unlink()
            result = subprocess.run([sys.executable, str(SCRIPT), str(path)],
                                    capture_output=True, text=True, timeout=5, check=False)
            self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
