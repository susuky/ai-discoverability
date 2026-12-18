import json
import unittest
from pathlib import Path



class GeneralizationStudyTest(unittest.TestCase):
    ROOT = Path(__file__).resolve().parents[1] / "examples" / "generalization-study"
    SCENARIOS = [
        ("scenario-1-ferrule-cli", "https://ferrule-cli.dev", 4),
        ("scenario-2-kiln-and-crumb", "https://kilnandcrumb.example", 3),
        ("scenario-3-cronloom", "https://cronloom.tools", 2),
    ]

    def test_study_artifacts_present(self):
        self.assertTrue((self.ROOT / "README.md").is_file())
        self.assertTrue((self.ROOT / "rubric.md").is_file())
        self.assertTrue((self.ROOT / "results.md").is_file())
        self.assertTrue((self.ROOT / "verify_study.py").is_file())

    def test_baseline_and_after_audits_recorded(self):
        for name, _origin, expected_before in self.SCENARIOS:
            sdir = self.ROOT / name
            baseline = json.loads((sdir / "audit-baseline.json").read_text(encoding="utf-8"))
            after = json.loads((sdir / "audit-after.json").read_text(encoding="utf-8"))
            self.assertEqual(len(baseline.get("findings", [])), expected_before, name)
            self.assertEqual(len(after.get("findings", [])), 0, name)

    def test_live_verify_study_passes(self):
        import hashlib
        import subprocess
        import sys
        before_hashes = {
            name: hashlib.sha256((self.ROOT / name / "audit-after.json").read_bytes()).hexdigest()
            for name, _o, _c in self.SCENARIOS
        }
        proc = subprocess.run(
            [sys.executable, str(self.ROOT / "verify_study.py")],
            capture_output=True,
            text=True,
            check=True,
        )
        rows = json.loads(proc.stdout)
        self.assertEqual(len(rows), 3)
        for row in rows:
            self.assertEqual(row["after_count"], 0, row["scenario"])
        for name, before_h in before_hashes.items():
            after_h = hashlib.sha256((self.ROOT / name / "audit-after.json").read_bytes()).hexdigest()
            self.assertEqual(after_h, before_h, f"verify_study.py mutated tracked {name}/audit-after.json")


if __name__ == "__main__":
    unittest.main()
