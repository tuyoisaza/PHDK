"""Synthetic scope history and local Git tests, no products or remote services."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from phdk_continuity_validate import reconcile, state_findings, validate_continuity
from phdk_security_coverage import CATEGORIES, validate_owner_choice, validate_review


def state():
    return {
        "run_id": "run-one", "repository": "example/product", "target_branch": "main",
        "schema_version": 1, "mode": "auto_force",
        "authorization": {"status": "active", "source_ref": "synthetic user message", "instruction": "Complete both commitments"},
        "goal_status": "COMPLETE", "next_action": {"kind": "NONE"},
        "scope_ledger": {"initial_commitments": ["SEC", "PACK"], "changes": []},
        "commitments": {k: {"status": "DONE", "evidence": ["synthetic source and merge"]}
                        for k in ("SEC", "PACK")},
        "milestones": [{"id": k, "commitment_ids": [k], "status": "COMPLETE",
                        "delivery_status": "PUBLISHED", "evidence": ["synthetic merge"]}
                       for k in ("SEC", "PACK")],
        "steps": [], "unresolved_commitments": [],
    }


def evidence():
    return {"run_id": "run-one", "execution_mode": "auto_force", "target_branch": "main",
            "required_commitments": ["SEC", "PACK"],
            "commitments": copy.deepcopy(state()["commitments"])}


def decision(kind="REMOVE", names=None):
    return {"id": "scope-1", "kind": kind, "commitment_ids": names or ["SEC"],
            "reason": "Actual owner narrowed this goal",
            "owner_decision": {"source_ref": "synthetic message-2", "quote": "Only packaging now",
                               "recorded_at": "2026-12-10T06:00:00Z",
                               "explicit_scope_reduction": True}}


class ScopeTests(unittest.TestCase):
    def setUp(self):
        self.baseline = state()
        self.current = state()
        self.proof = evidence()

    def check(self, claim="goal"):
        return reconcile(self.current, self.baseline, self.proof, claim)

    def test_complete_cumulative_goal(self):
        self.assertEqual(self.check(), [])

    def test_latest_scope_does_not_replace_security(self):
        self.proof["required_commitments"] = ["PACK"]
        del self.proof["commitments"]["SEC"]
        self.assertTrue(self.check())

    def test_original_baseline_cannot_be_rewritten(self):
        self.current["scope_ledger"]["initial_commitments"] = ["PACK"]
        self.assertIn("initial mandate baseline was rewritten", self.check())

    def test_published_milestone_can_remain_incomplete(self):
        self.current["goal_status"] = "PARTIALLY_DELIVERED"
        self.current["next_action"] = {"kind": "WORK", "action": "Finish security investigation"}
        self.current["milestones"][0]["status"] = "ACTIVE"
        self.current["commitments"]["SEC"]["status"] = "PENDING"
        self.proof["commitments"]["SEC"]["status"] = "PENDING"
        self.assertEqual(self.check("delivery"), [])
        self.assertTrue(self.check("goal"))

    def test_keledon_custom_completion_suffix_rejected(self):
        self.current["status"] = "COMPLETED_AUTHORIZED_MIGRATION_SCOPE"
        self.current["milestones"][0]["status"] = "SOURCE_PUBLISHED_SECURITY_EVALUATION_INCOMPLETE"
        self.assertTrue(self.check())

    def test_pending_work_cannot_have_no_next_action(self):
        self.current["goal_status"] = "PARTIALLY_DELIVERED"
        self.current["milestones"][0]["status"] = "ACTIVE"
        self.assertTrue(self.check("delivery"))

    def test_missing_old_milestone_rejected(self):
        self.current["milestones"] = self.current["milestones"][1:]
        self.assertTrue(any("historical milestone" in e for e in self.check()))

    def test_remapped_milestone_rejected(self):
        self.current["milestones"][0]["commitment_ids"] = ["PACK"]
        self.assertTrue(self.check())

    def test_new_authorized_scope_accumulates(self):
        self.current["scope_ledger"]["changes"] = [decision("ADD", ["NEW"])]
        self.current["commitments"]["NEW"] = {"status": "DONE", "evidence": ["synthetic new work"]}
        self.current["milestones"].append({"id": "NEW", "commitment_ids": ["NEW"],
            "status": "COMPLETE", "delivery_status": "PUBLISHED", "evidence": ["synthetic merge"]})
        self.proof["required_commitments"].append("NEW")
        self.proof["commitments"]["NEW"] = copy.deepcopy(self.current["commitments"]["NEW"])
        self.assertEqual(self.check(), [])

    def test_explicit_owner_reduction_preserves_removed_history(self):
        self.current["scope_ledger"]["changes"] = [decision()]
        self.current["commitments"]["SEC"]["status"] = "REMOVED"
        self.current["milestones"][0]["status"] = "REMOVED"
        self.proof["required_commitments"] = ["PACK"]
        del self.proof["commitments"]["SEC"]
        self.assertEqual(self.check(), [])
        self.current["scope_ledger"]["changes"][0]["owner_decision"]["explicit_scope_reduction"] = False
        self.assertTrue(self.check())

    def test_prior_events_are_append_only(self):
        self.baseline["scope_ledger"]["changes"] = [decision("ADD", ["OLD"])]
        self.assertTrue(any("append-only" in e for e in self.check()))

    def test_fake_owner_decision_rejected(self):
        self.current["scope_ledger"]["changes"] = [decision()]
        del self.current["scope_ledger"]["changes"][0]["owner_decision"]["source_ref"]
        self.assertTrue(self.check())

    def test_cross_run_or_target_substitution_rejected(self):
        for field in ("run_id", "repository", "target_branch"):
            self.current = state()
            self.current[field] = "unrelated"
            self.assertTrue(self.check())

    def test_pending_execution_step_blocks_goal(self):
        self.current["steps"] = [{"id": "investigate", "status": "pending"}]
        self.assertTrue(self.check())

    def test_evidence_status_cannot_override_state(self):
        self.current["commitments"]["SEC"]["status"] = "PENDING"
        self.assertTrue(any("status disagree" in e for e in self.check()))

    def test_real_owner_stop_not_completion(self):
        self.current["authorization"]["status"] = "revoked"
        self.assertTrue(self.check())

    def test_malformed_records_fail_closed(self):
        for key in ("scope_ledger", "commitments", "milestones", "steps", "next_action"):
            self.current = state()
            self.current[key] = None
            self.assertTrue(self.check(), key)


class FileProofTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "--initial-branch=main")
        self.git("config", "user.name", "Synthetic test")
        self.git("config", "user.email", "test@example.invalid")
        self.path = self.root / "AUTO_STATE.json"
        self.path.write_text(json.dumps(state()), encoding="utf-8")
        self.git("add", "AUTO_STATE.json")
        self.git("commit", "-m", "synthetic baseline")
        self.baseline = self.git("rev-parse", "HEAD")
        (self.root / "VERSION").write_text("0.0.1\n")
        self.git("add", "VERSION")
        self.git("commit", "-m", "synthetic delivery")
        self.proof = evidence()
        self.proof.update(merged_commit_sha=self.git("rev-parse", "HEAD"), continuity={
            "state_file": "AUTO_STATE.json", "baseline_path": "AUTO_STATE.json", "baseline_commit": self.baseline})

    def git(self, *args):
        proc = subprocess.run(["git", *args], cwd=self.root, capture_output=True, text=True, check=False)
        if proc.returncode:
            raise RuntimeError(proc.stderr)
        return proc.stdout.strip()

    def check(self):
        return validate_continuity(self.proof, self.root, "goal", self.git)

    def test_pinned_ancestor_blob_is_read_independently(self):
        self.assertEqual(self.check(), [])
        data = state()
        data["scope_ledger"]["initial_commitments"] = ["PACK"]
        self.path.write_text(json.dumps(data))
        self.assertTrue(self.check())

    def test_missing_reference_is_not_legacy_success(self):
        del self.proof["continuity"]
        self.assertTrue(self.check())

    def test_current_merge_cannot_be_its_own_baseline(self):
        self.proof["continuity"]["baseline_commit"] = self.proof["merged_commit_sha"]
        self.assertTrue(self.check())

    def test_unsafe_paths_and_missing_blobs_rejected(self):
        for path in ("../AUTO_STATE.json", "C:/secret.json", "--option", "missing.json"):
            self.proof["continuity"]["state_file"] = path
            self.assertTrue(self.check())

    def test_duplicate_json_cannot_hide_prior_state(self):
        self.path.write_text('{"run_id":"first","run_id":"second"}')
        self.assertTrue(self.check())

    def test_non_auto_v2_compatibility(self):
        self.assertEqual(validate_continuity({"version": "2"}, self.root, "goal", self.git), [])

    def test_cli_requires_continuity_even_when_source_is_delivered(self):
        # Local repository is the only remote; no network or provider calls.
        self.git("remote", "add", "origin", str(self.root))
        row = dict(applicability="NOT_APPLICABLE", rationale="Synthetic metadata-only fixture",
                   evidence=["synthetic sources"], evaluation="COMPLETE", conclusion="No service",
                   authorization="fixture review", implementation="none", verification="source",
                   next_action="none", disposition="RESOLVED", remaining_authorized_actions=0)
        self.proof.update(version="2", profile="security-maintenance", goal="Complete fixture",
                          expected_version="0.0.1", version_file="VERSION",
                          pr_url="https://github.com/example/product/pull/1",
                          checks={"fixture": {"status": "PASS", "evidence": "synthetic source"}},
                          security_review={"repository_sha": self.baseline, "reviewed_at": "2026-12-10",
                              "input_evidence": ["synthetic input"],
                              "categories": {k: copy.deepcopy(row) for k in CATEGORIES}})
        proof_path = self.root / "proof.json"
        proof_path.write_text(json.dumps(self.proof))
        command = [sys.executable, str(ROOT / "scripts/phdk_completion_gate.py"),
                   "--evidence", str(proof_path), "--auto-state", "AUTO_STATE.json"]
        result = subprocess.run(command, cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        current = state()
        current["milestones"][0]["status"] = "ACTIVE"
        self.path.write_text(json.dumps(current))
        result = subprocess.run(command, cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("unfinished", result.stdout)


def owner_choice():
    return {"status": "ASKED", "standard": "Node target in PHDK_SECURE.md",
            "question": "Apply evaluated Node major migration now?",
            "question_ref": "synthetic current conversation question",
            "recommendation": "Migrate after listed compatibility fixes",
            "impact": "Update runtime pins and native tooling",
            "rollback": "Restore previous pins and immutable artifact",
            "next_action": "Owner selects migration or retention",
            "assessment_evidence": ["synthetic completed compatibility assessment"]}


class OwnerChoiceTests(unittest.TestCase):
    def test_no_question_no_silent_skip(self):
        self.assertTrue(validate_owner_choice(None, "goal"))

    def test_unanswered_choice_allows_partial_delivery_not_goal(self):
        self.assertTrue(validate_owner_choice(owner_choice(), "goal"))
        self.assertEqual(validate_owner_choice(owner_choice(), "delivery"), [])

    def test_decision_needs_owner_evidence(self):
        choice = owner_choice()
        choice["status"] = "APPROVED"
        self.assertTrue(validate_owner_choice(choice, "goal"))
        choice.update(owner_source_ref="synthetic response", owner_quote="Yes, apply the migration")
        self.assertEqual(validate_owner_choice(choice, "goal"), [])

    def test_existing_explicit_exclusion_does_not_repeat_question(self):
        choice = owner_choice()
        choice.update(status="EXCLUDED_BY_OWNER", owner_source_ref="actual exclusion",
                      owner_quote="Keep Node major unchanged for this task")
        del choice["question"]
        del choice["question_ref"]
        self.assertEqual(validate_owner_choice(choice, "goal"), [])

    def test_decline_is_not_approval(self):
        choice = owner_choice()
        choice.update(status="DECLINED", owner_source_ref="synthetic response", owner_quote="No migration")
        self.assertEqual(validate_owner_choice(choice, "goal"), [])

    def test_recommendation_alone_does_not_prove_question_was_asked(self):
        choice = owner_choice()
        del choice["question_ref"]
        self.assertTrue(validate_owner_choice(choice, "delivery"))

    def test_direct_owner_authorization_does_not_need_repeat_question(self):
        choice = owner_choice()
        choice.update(status="APPROVED", owner_source_ref="current instruction",
                      owner_quote="Migrate to the evaluated Node target")
        del choice["question"]
        del choice["question_ref"]
        self.assertEqual(validate_owner_choice(choice, "goal"), [])

    def test_node_major_cannot_silently_omit_choice(self):
        row = dict(applicability="NOT_APPLICABLE", rationale="Synthetic fixture", evidence=["source"],
                   evaluation="COMPLETE", conclusion="reviewed", authorization="scoped review",
                   implementation="none", verification="source", next_action="none",
                   remaining_authorized_actions=0, disposition="RESOLVED")
        review = {"repository_sha": "a" * 40, "reviewed_at": "2026-12-10",
                  "input_evidence": ["synthetic"], "categories": {k: copy.deepcopy(row) for k in CATEGORIES}}
        runtime = review["categories"]["runtime"]
        runtime.update(applicability="APPLICABLE", node_present=True, major_assessment={
            "current_major": 24, "target_major": 26, "target": "Node 26",
            "framework": "assessed", "native_addons": "assessed", "dependencies": "assessed",
            "build_host": "assessed", "rollback": "prior pins", "recommendation": "migration proposal",
            "evidence": ["synthetic compatibility evidence"]})
        self.assertTrue(validate_review(review, ROOT, "goal"))
        runtime["owner_choice"] = owner_choice()
        self.assertTrue(validate_review(review, ROOT, "goal"))
        self.assertEqual(validate_review(review, ROOT, "delivery"), [])
        runtime["owner_choice"].update(status="DECLINED", owner_source_ref="actual answer", owner_quote="Keep current major")
        self.assertEqual(validate_review(review, ROOT, "goal"), [])
        runtime["owner_choice"].update(status="APPROVED", owner_quote="Migrate now")
        self.assertTrue(validate_review(review, ROOT, "goal"))
        runtime["major_assessment"]["current_major"] = 26
        self.assertEqual(validate_review(review, ROOT, "goal"), [])


if __name__ == "__main__":
    unittest.main()
