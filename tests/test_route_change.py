import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.route_change import AXES, classify

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/route_change.py"


class RoutingTests(unittest.TestCase):
    def setUp(self):
        self.change = {"axes": dict.fromkeys(AXES, "low"), "kinds": ["local-fix"]}

    def test_examples_and_escalation(self):
        self.assertEqual(classify(self.change), "FAST")
        self.change["kinds"] = ["endpoint"]
        self.change["axes"]["dependencies"] = "moderate"
        self.assertEqual(classify(self.change), "STANDARD")
        for critical in ("auth", "architecture", "payments", "sensitive-data", "destructive"):
            self.change["kinds"] = ["local-fix", critical]
            self.assertEqual(classify(self.change), "FULL")
        self.change["kinds"] = ["refactor"]
        self.change["axes"]["uncertainty"] = "unknown"
        self.assertEqual(classify(self.change), "FULL")

    def test_scope_and_mode_are_blocking(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)
            git("init", "-q")
            git("-c", "user.name=QA", "-c", "user.email=qa@example.invalid", "commit",
                "--allow-empty", "-qm", "base")
            self.change["paths"] = ["ticket.json", "fix.py"]
            def run():
                (root / "ticket.json").write_text(json.dumps(self.change))
                return subprocess.run([sys.executable, SCRIPT, "ticket.json", "--scope-base",
                                       "HEAD", "--authorized-mode", "FAST"], cwd=root, capture_output=True)
            (root / "fix.py").touch()
            self.assertEqual(run().returncode, 0)
            self.change["kinds"].append("auth")
            self.assertEqual(run().returncode, 1)
            self.change["kinds"].remove("auth")
            extra = root / "extra.py"
            extra.touch()
            self.assertEqual(run().returncode, 1)
            git("add", "extra.py")
            extra.unlink()
            self.assertEqual(run().returncode, 1)
