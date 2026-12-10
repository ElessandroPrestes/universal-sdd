"""Operational limits use caller observations; no provider access is implied."""
import json
import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/budget.py"


class ExecutionBudgetTests(unittest.TestCase):
    def run_budget(self, *options, code=0):
        result = subprocess.run([sys.executable, str(SCRIPT), "FULL", "--source",
                                 "unavailable", *options], capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stderr)
        return json.loads(result.stdout) if code == 0 else None

    def test_unknown_quota_bounds_execution_even_with_measured_tokens(self):
        result = self.run_budget("--source", "measured", "--input", "1", "--output", "1")
        self.assertEqual(result["execution"]["max_units"], 1)
        self.assertIsNone(result["execution"]["quota"]["remaining"])
        self.assertFalse(result["enforced"])

    def test_each_operation_requests_checkpoint_at_eighty_percent(self):
        for name in ("researches", "tool-calls", "retries", "scope-expansions"):
            with self.subTest(name=name):
                before = self.run_budget("--" + name, "7", "--" + name + "-limit", "10")
                self.assertEqual(before["execution"]["review_reasons"], [])
                for used in ("8", "10", "11"):
                    at = self.run_budget("--" + name, used, "--" + name + "-limit", "10")
                    self.assertEqual(at["action"], "checkpoint_and_review")
                    self.assertEqual(at["execution"]["review_reasons"], [name.replace("-", "_")])

    def test_quota_requires_review_with_twenty_percent_or_less_remaining(self):
        for remaining, expected in (("21", "collect_usage"), ("20", "checkpoint_and_review"),
                                     ("0", "checkpoint_and_review")):
            result = self.run_budget("--quota-remaining", remaining, "--quota-limit", "100")
            self.assertEqual(result["action"], expected)
            self.assertIsNone(result["execution"]["max_units"])
            self.assertIsNone(result["accumulated"])

    def test_incomplete_or_invalid_observations_are_rejected(self):
        for options in (("--retries", "1"), ("--retries-limit", "1"),
                        ("--retries", "-1", "--retries-limit", "2"),
                        ("--tool-calls", "0", "--tool-calls-limit", "0"),
                        ("--quota-remaining", "0"), ("--quota-limit", "100"),
                        ("--quota-remaining", "-1", "--quota-limit", "100"),
                        ("--quota-remaining", "101", "--quota-limit", "100"),
                        ("--quota-remaining", "0", "--quota-limit", "0")):
            with self.subTest(options=options):
                self.run_budget(*options, code=2)


if __name__ == "__main__":
    unittest.main()
