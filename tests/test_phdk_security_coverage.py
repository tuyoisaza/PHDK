"""Offline synthetic evidence regression checks; no product runtime or network."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from phdk_security_coverage import CATEGORIES, validate_completion


def evidence():
    row = dict(applicability="NOT_APPLICABLE", rationale="Synthetic documentation project",
               evidence=["synthetic-source-review"], evaluation="COMPLETE",
               conclusion="No product component", authorization="source review only",
               implementation="not applicable", verification="source inspected",
               next_action="none", disposition="RESOLVED", remaining_authorized_actions=0)
    return dict(version="2", profile="security-maintenance", required_commitments=["SEC-1"],
                commitments={"SEC-1": {"status": "DONE", "evidence": ["synthetic-proof"]}},
                security_review=dict(repository_sha="a" * 40, reviewed_at="2026-12-05",
                                     input_evidence=["synthetic-input-hash"],
                                     categories={k: copy.deepcopy(row) for k in CATEGORIES}))


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.data = evidence()

    def errors(self, claim="goal"):
        return validate_completion(self.data, self.base, claim, "security-maintenance")

    def crypto(self):
        inventory = json.loads((ROOT / "examples/cryptography/inventory.example.json").read_text())
        inventory["repository_sha"] = "a" * 40
        # Use the native implemented synthetic boundary only, avoiding dated exceptions.
        inventory["boundaries"] = [b for b in inventory["boundaries"] if b["status"] == "PQC_IMPLEMENTED"][:1]
        self.assertTrue(inventory["boundaries"])
        (self.base / "crypto.json").write_text(json.dumps(inventory))
        review = self.data["security_review"]
        review["categories"]["cryptography"]["applicability"] = "APPLICABLE"
        review["crypto_inventory"] = "crypto.json"
        review["crypto_coverage"] = {b["id"]: dict(evaluation="COMPLETE", research=["both peers reviewed"],
                                                 next_action="authorized observation only", action="DONE")
                                    for b in inventory["boundaries"]}
        return inventory, review

    def test_complete_scoped_record(self):
        self.assertEqual(self.errors(), [])

    def test_missing_category(self):
        del self.data["security_review"]["categories"]["runtime"]
        self.assertTrue(self.errors())

    def test_omitted_commitment(self):
        self.data["required_commitments"].append("SEC-2")
        self.assertTrue(self.errors())

    def test_pending_evaluation_allows_partial_delivery_only(self):
        self.data["security_review"]["categories"]["runtime"]["evaluation"] = "INCOMPLETE"
        self.assertTrue(self.errors())
        self.assertEqual(self.errors("delivery"), [])

    def test_missing_major_assessment(self):
        self.data["security_review"]["categories"]["runtime"].update(applicability="APPLICABLE", node_present=True)
        self.assertTrue(self.errors())

    def test_negative_conclusion_requires_research(self):
        self.data["security_review"]["categories"]["dependencies"]["conclusion"] = "NO_COMPATIBLE_CHANGE"
        self.assertTrue(self.errors())

    def test_remaining_work_blocks_even_with_resolved_label(self):
        self.data["security_review"]["categories"]["dependencies"]["remaining_authorized_actions"] = 1
        self.assertTrue(self.errors())

    def test_external_unknown_does_not_require_uat(self):
        self.data["security_review"]["categories"]["build_images"].update(
            disposition="EXTERNAL_EVIDENCE", boundary="deployed observation excluded",
            independent_work_complete=True)
        self.data["acceptance"] = {"status": "UAT NOT RUN"}
        self.assertEqual(self.errors(), [])

    def test_external_block_cannot_hide_work(self):
        self.data["security_review"]["categories"]["runtime"]["disposition"] = "EXTERNAL_EVIDENCE"
        self.assertTrue(self.errors())

    def test_outside_scope_needs_concrete_proposal(self):
        row = self.data["security_review"]["categories"]["runtime"]
        row.update(disposition="OUTSIDE_SCOPE", independent_work_complete=True, boundary="major migration not authorized")
        self.assertTrue(self.errors())
        row["proposal"] = "Evaluate-only goal satisfied; propose approved upgrade with rollback"
        row["owner_choice"] = dict(status="EXCLUDED_BY_OWNER", standard="runtime major",
            recommendation="Keep current supported major", impact="No migration", rollback="No change",
            next_action="None within explicit exclusion", assessment_evidence=["source assessment"],
            owner_source_ref="synthetic owner message", owner_quote="Do not migrate runtime major")
        self.assertEqual(self.errors(), [])

    def test_legacy_only_proves_delivery(self):
        data = {"version": "1"}
        self.assertTrue(validate_completion(data, self.base))
        self.assertEqual(validate_completion(data, self.base, "delivery"), [])

    def test_profile_cannot_downgrade_requested_scope(self):
        self.data["profile"] = "delivery"
        self.assertTrue(self.errors())

    def test_missing_inventory(self):
        self.data["security_review"]["categories"]["cryptography"]["applicability"] = "APPLICABLE"
        self.assertTrue(self.errors())

    def test_implemented_crypto_is_not_runtime_verified(self):
        self.crypto()
        self.assertEqual(self.errors(), [])

    def test_boundary_omission(self):
        _, review = self.crypto()
        review["crypto_coverage"] = {}
        self.assertTrue(self.errors())

    def test_boundary_evaluation_incomplete(self):
        _, review = self.crypto()
        next(iter(review["crypto_coverage"].values()))["evaluation"] = "INCOMPLETE"
        self.assertTrue(self.errors())

    def test_revision_mismatch(self):
        _, review = self.crypto()
        review["repository_sha"] = "b" * 40
        self.assertTrue(self.errors())

    def test_inventory_path_escape(self):
        _, review = self.crypto()
        for path in ("../crypto.json", "C:/private/crypto.json", "/etc/passwd"):
            review["crypto_inventory"] = path
            self.assertTrue(self.errors())

    def test_unknown_peer_not_exception_or_resolved(self):
        inventory, review = self.crypto()
        boundary = inventory["boundaries"][0]
        boundary.update(status="UNVERIFIED", support="UNKNOWN", implementation=None,
                        next_action="Read existing provider capability evidence")
        (self.base / "crypto.json").write_text(json.dumps(inventory))
        self.assertTrue(self.errors())
        row = next(iter(review["crypto_coverage"].values()))
        row.update(action="EXTERNAL_EVIDENCE", independent_work_complete=True,
                   boundary="No live negotiation authorized")
        self.assertEqual(self.errors(), [])

    def test_known_gap_cannot_be_external_verification(self):
        inventory, review = self.crypto()
        boundary = inventory["boundaries"][0]
        boundary.update(status="PQC_GAP", implementation=None,
                        current_algorithm="X25519", next_action="implement compatible change")
        (self.base / "crypto.json").write_text(json.dumps(inventory))
        row = next(iter(review["crypto_coverage"].values()))
        row.update(action="EXTERNAL_EVIDENCE", independent_work_complete=True,
                   boundary="UAT not authorized")
        self.assertTrue(self.errors())
        row.update(action="AUTHORIZED_PENDING")
        self.assertTrue(self.errors())
        self.assertEqual(self.errors("delivery"), [])

    def test_malformed_enum_values_fail_closed(self):
        for field in ("applicability", "evaluation", "disposition"):
            for value in ([], {}, None, True):
                self.data = evidence()
                self.data["security_review"]["categories"]["runtime"][field] = value
                self.assertTrue(self.errors(), (field, value))

    def test_duplicate_inventory_json_rejected(self):
        _, review = self.crypto()
        path = self.base / review["crypto_inventory"]
        body = path.read_text()
        path.write_text(body.replace('{', '{"project":"duplicate",', 1))
        self.assertTrue(self.errors())

    def test_malformed_rows_fail_closed(self):
        self.data["security_review"]["categories"]["runtime"] = None
        self.assertTrue(self.errors())


if __name__ == "__main__":
    unittest.main()
