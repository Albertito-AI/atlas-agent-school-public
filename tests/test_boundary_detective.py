"""Replay both published Foundation 01 classroom files through the student command."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]


class BoundaryDetectiveTests(unittest.TestCase):
    def test_additional_moment_changes_the_verdict(self):
        cases = [
            ("purity-only.json", False, 4, 2, {"Flat": False, "Half": True}),
            ("purity-and-cube.json", True, 8, 1, None),
        ]
        for filename, valid, total, consistent, counterexample in cases:
            with self.subTest(filename=filename):
                result = subprocess.run(
                    [sys.executable, "-m", "agent_school.foundation", "logic", "--input",
                     str(Path("methods/boundary-detective") / filename)],
                    cwd=ROOT, capture_output=True, text=True, check=True,
                )
                record = json.loads(result.stdout)
                self.assertEqual(record["valid"], valid)
                self.assertEqual(record["assignments_checked"], total)
                self.assertEqual(record["satisfying_premise_assignments"], consistent)
                self.assertEqual(record["counterexample"], counterexample)
