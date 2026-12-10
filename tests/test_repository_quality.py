import json
import re
from pathlib import Path
import tempfile
import subprocess
import unittest

from scripts.check_repository import check
from scripts.metrics import summarize

ROOT = Path(__file__).resolve().parents[1]


class RepositoryQualityTests(unittest.TestCase):
    def test_sample_metrics_deduplicate_pr_and_release(self):
        doc = (ROOT / "docs/metrics.md").read_text()
        row, = json.loads(re.search(r"```json\n(.*?)\n```", doc, re.S)[1])
        rows = [row, dict(row, task="segunda", tokens=200)]
        result = summarize(rows)
        self.assertEqual(result["tokens_per_accepted_pr"]["value"], 3000)
        self.assertEqual(result["regression_rate"]["observed_releases"], 1)
        self.assertEqual(result["cache_hit_rate"]["value"], .25)
        self.assertIsNone(summarize([{"task": "parcial"}])["tokens_per_task"]["value"])
        with self.assertRaises(ValueError):
            summarize([dict(row, duplicates=99)])

    def test_checks_detect_broken_link_and_credential_without_printing_secret(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q", root], check=True)
            token = "ghp_" + "a" * 36
            (root / "doc.md").write_text("[arquivo](ausente.md)\n" + token)
            findings = list(check(root))
            self.assertEqual(len(findings), 2)
            self.assertNotIn(token, str(findings))
