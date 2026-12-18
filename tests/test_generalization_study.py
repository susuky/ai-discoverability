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
        import subprocess
        import sys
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


if __name__ == "__main__":
    unittest.main()
