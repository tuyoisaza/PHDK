"""Canonical PHDK source-only self-coherence regression cases."""
from pathlib import Path
from shutil import copyfile
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]


def mappings():
    lines = (ROOT / "PHDK_MANIFEST.txt").read_text(encoding="utf-8").splitlines()
    return [tuple(x.strip() for x in line.split("|"))
            for line in lines if line.strip() and not line.lstrip().startswith("#")]


def run_checker(root):
    return subprocess.run([sys.executable, str(root / "scripts/phdk_coherence_check.py")],
                          cwd=root, capture_output=True, text=True, check=False)


class SelfCoherenceTest(unittest.TestCase):
    def test_python_budget(self):
        files = list((ROOT / "scripts").glob("*.py")) + list((ROOT / "tests").glob("*.py"))
        for file in files:
            with self.subTest(file=file.name):
                self.assertLessEqual(len(file.read_text(encoding="utf-8").splitlines()), 600)

    def test_manifest_dependencies(self):
        for file in ("phdk_coherence_check.py", "phdk_coherence_routing.py",
                     "phdk_coherence_quality.py"):
            path = "scripts/" + file
            self.assertEqual(mappings().count((path, path)), 1)

    def test_canonical_static_check(self):
        proc = run_checker(ROOT)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("static only", proc.stdout)

    def test_installed_layout_and_over_limit_rejection(self):
        with TemporaryDirectory() as temp:
            root = Path(temp) / "phdk-standards"
            root.mkdir()
            for source, destination in mappings():
                target = root / destination
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(ROOT / source, target)
            proc = run_checker(root)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            with (root / "scripts/phdk_coherence_routing.py").open("a", encoding="utf-8") as out:
                out.write("# limit fixture\n" * 601)
            proc = run_checker(root)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("vendored Python exceeds 600 lines", proc.stderr)



    def test_missing_native_security_route_is_rejected(self):
        with TemporaryDirectory() as temp:
            root = Path(temp) / "phdk-standards"
            root.mkdir()
            for source, destination in mappings():
                target = root / destination
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(ROOT / source, target)
            native = root / "PHDK_NATIVE_RULES.md"
            native.write_text(native.read_text(encoding="utf-8").replace(
                "PHDK_SECURE.md#stack-security-review", "PHDK_SECURE.md"),
                encoding="utf-8")
            proc = run_checker(root)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("PHDK_NATIVE_RULES.md missing Stack Security Review routing", proc.stderr)
            self.assertIn("managed block missing PHDK_SECURE.md#stack-security-review", proc.stderr)

    def test_missing_threat_intelligence_route_is_rejected(self):
        with TemporaryDirectory() as temp:
            root = Path(temp) / "phdk-standards"
            root.mkdir()
            for source, destination in mappings():
                target = root / destination
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(ROOT / source, target)
            native = root / "PHDK_NATIVE_RULES.md"
            native.write_text(native.read_text(encoding="utf-8").replace(
                "PHDK_SECURE.md#current-threat-intelligence-and-agent-trust-review",
                "PHDK_SECURE.md"), encoding="utf-8")
            proc = run_checker(root)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("threat intelligence route missing in PHDK_NATIVE_RULES.md", proc.stderr)
            self.assertIn("threat intelligence route missing from native managed block", proc.stderr)

    def test_missing_threat_intelligence_contract_is_rejected(self):
        with TemporaryDirectory() as temp:
            root = Path(temp) / "phdk-standards"
            root.mkdir()
            for source, destination in mappings():
                target = root / destination
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(ROOT / source, target)
            secure = root / "PHDK_SECURE.md"
            secure.write_text(secure.read_text(encoding="utf-8").replace(
                "NO_MATCH_IN_REVIEWED_SCOPE", "CLEAN"), encoding="utf-8")
            proc = run_checker(root)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("threat intelligence contract missing: NO_MATCH_IN_REVIEWED_SCOPE", proc.stderr)

    def test_obsolete_pmo_only_handoff_is_rejected(self):
        with TemporaryDirectory() as temp:
            root = Path(temp) / "phdk-standards"
            root.mkdir()
            for source, destination in mappings():
                target = root / destination
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(ROOT / source, target)
            handoff = root / "PROJECT_HANDOFF_TO_DEVELOPMENT_KIT_PROMPT.md"
            with handoff.open("a", encoding="utf-8") as output:
                output.write("\n- Delegation outside explicit PMO is forbidden.\n")
            proc = run_checker(root)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("deprecated PMO-only delegation rule", proc.stderr)

    def test_missing_crypto_distribution_dependency_is_rejected(self):
        with TemporaryDirectory() as temp:
            root = Path(temp) / "phdk-standards"
            root.mkdir()
            for source, destination in mappings():
                target = root / destination
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(ROOT / source, target)
            manifest = root / "PHDK_MANIFEST.txt"
            dependency = "examples/cryptography/node-tls-profile.mjs"
            manifest.write_text(manifest.read_text(encoding="utf-8").replace(
                f"{dependency} | {dependency}\n", ""), encoding="utf-8")
            (root / dependency).unlink()
            proc = run_checker(root)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn(f"cryptography manifest must vendor {dependency}", proc.stderr)

    def test_missing_completion_companion_is_rejected(self):
        with TemporaryDirectory() as temp:
            root = Path(temp) / "phdk-standards"
            root.mkdir()
            for source, destination in mappings():
                target = root / destination
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(ROOT / source, target)
            (root / "scripts/phdk_security_coverage.py").unlink()
            proc = run_checker(root)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("missing completion companion", proc.stderr)

    def test_missing_continuity_companion_is_rejected(self):
        with TemporaryDirectory() as temp:
            root = Path(temp) / "phdk-standards"
            root.mkdir()
            for source, destination in mappings():
                target = root / destination
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(ROOT / source, target)
            (root / "scripts/phdk_continuity_validate.py").unlink()
            proc = run_checker(root)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("missing completion companion", proc.stderr)

    def test_crypto_route_outside_managed_block_is_insufficient(self):
        with TemporaryDirectory() as temp:
            root = Path(temp) / "phdk-standards"
            root.mkdir()
            for source, destination in mappings():
                target = root / destination
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(ROOT / source, target)
            native = root / "PHDK_NATIVE_RULES.md"
            route = "phdk-standards/PHDK_CRYPTOGRAPHY_STANDARD.md"
            body = native.read_text(encoding="utf-8").replace(route, "unrouted-policy")
            native.write_text(f"External note: {route}\n" + body, encoding="utf-8")
            proc = run_checker(root)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("cryptography route missing from native managed block", proc.stderr)

if __name__ == "__main__":
    unittest.main()
