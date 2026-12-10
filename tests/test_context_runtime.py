import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class ContextRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.root = Path(self.scratch.name)
        self.git("init", "-q", "-b", "original")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        for name, data in [("app/main.py", "print(1)"), ("qa/check.md", "Run steps"),
                           ("package.json", "{}"), ("task.md", "Task scope and evidence")]:
            self.write(name, data)
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(data)

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, capture_output=True, check=True)

    def run_tool(self, script, *args, code=0):
        result = subprocess.run([sys.executable, str(SCRIPTS / script), *args],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stderr)
        return json.loads(result.stdout) if result.stdout else None

    def index(self, *args):
        return self.run_tool("context.py", "index", *args)

    def entries(self):
        return json.loads((self.root / ".sdd-local/index.json").read_text())["payload"]["files"]

    def matches_rebuild(self):
        first = self.entries()
        self.index("--rebuild")
        self.assertEqual(first, self.entries())

    def test_unchanged_reuses_index_without_reading_sources(self):
        self.assertEqual(self.index()["mode"], "rebuild")
        self.assertEqual(self.index()["reads"], 0)
        second = self.index()
        self.assertEqual(second["reused"], 4)
        self.assertEqual(second["changed"], [])
        self.assertEqual(second["affected_modules"], [])
        self.assertEqual(self.index("--module", "app")["paths"], ["app/main.py"])

    def test_incremental_and_clean_results_agree(self):
        self.index()
        self.write("app/main.py", "staged")
        self.git("add", "app/main.py")
        self.write("app/main.py", "unstaged")
        self.write("package.json", '{"dependency":"1"}')
        self.write("fresh.md", "new")
        (self.root / "qa/check.md").unlink()
        delta = self.index()
        self.assertEqual(delta["affected_modules"], [".", "app", "qa"])
        self.assertEqual(len(delta["changed"]), 4)
        self.assertIsNone(self.entries()["qa/check.md"]["worktree"])
        self.assertIsNotNone(self.entries()["app/main.py"]["index"])
        self.matches_rebuild()
        self.git("add", "app/main.py")
        self.assertIn("app/main.py", self.index()["changed"])
        self.matches_rebuild()
        self.git("switch", "-qc", "feature")
        self.assertEqual(self.index()["mode"], "rebuild")
        self.matches_rebuild()

    def test_rewritten_branch_and_invalid_cache_rebuild(self):
        self.index()
        self.git("commit", "--amend", "-qm", "rewritten")
        self.assertEqual(self.index()["mode"], "rebuild")
        self.matches_rebuild()
        (self.root / ".sdd-local/index.json").write_text("broken")
        self.assertEqual(self.index()["mode"], "rebuild")

    def test_private_names_binary_and_symlinks_are_omitted(self):
        self.write(".env", "fixture")
        self.write("credentials.json", "{}")
        (self.root / "report.md").write_bytes(b"blocked\x00fixture")
        os.symlink(self.root / ".env", self.root / "alias.md")
        self.index()
        for name in [".env", "credentials.json", "report.md", "alias.md"]:
            self.assertNotIn(name, self.entries())
        for arg in ("../private", ".env", "report.md"):
            self.run_tool("context.py", "checkpoint", "TASK-1", "--record", arg, code=2)

    def test_checkpoint_validates_evidence_and_repo(self):
        self.run_tool("context.py", "checkpoint", "TASK-1", "--record", "task.md",
                      "--watch", "app/main.py", "--evidence", "qa/check.md")
        good = self.run_tool("context.py", "resume", "TASK-1")
        self.assertTrue(good["valid"])
        self.assertEqual(good["record"], "task.md")
        self.write("qa/check.md", "result changed")
        stale = self.run_tool("context.py", "resume", "TASK-1", code=1)
        self.assertEqual(stale["changed_references"], ["qa/check.md"])
        self.git("switch", "-qc", "feature")
        self.assertTrue(self.run_tool("context.py", "resume", "TASK-1", code=1)["branch_changed"])
        self.run_tool("context.py", "checkpoint", "../outside", "--record", "task.md", code=2)
        self.run_tool("context.py", "resume", "unknown", code=2)

    def test_budget_provenance_threshold_and_limits(self):
        def budget(*args, **kwargs):
            return self.run_tool("budget.py", *args, **kwargs)
        self.assertEqual(budget("FULL", "--source", "unavailable")["action"], "collect_usage")
        for source in ["measured", "estimated"]:
            below = budget("FAST", "--source", source, "--input", "22000", "--output", "1999")
            self.assertEqual(below["action"], "continue")
            at = budget("FAST", "--source", source, "--input", "22000", "--output", "2000",
                        "--cache", "700", "--reasoning", "600", "--context", "5000")
            self.assertEqual(at["source"], source)
            self.assertEqual(at["accumulated"], 24000)
            self.assertTrue(at["initial_exceeded"])
            self.assertFalse(at["enforced"])
            self.assertEqual(at["action"], "checkpoint_and_review")
        custom = budget("STANDARD", "--source", "estimated", "--limit", "10", "--input", "7", "--output", "1")
        self.assertEqual(custom["action"], "checkpoint_and_review")
        budget("FAST", "--source", "unavailable", "--input", "10", code=2)
        budget("FAST", "--source", "measured", "--input", "10", "--output", "0", "--cache", "11", code=2)

    def test_budget_checkpoint_compacted_record_and_expansion_preserve_gates(self):
        # Synthetic executor fixture: compacts a session into the existing TASK,
        # without claiming to invoke a provider's context-compaction API.
        invariants = {
            "objective": "Fixture: complete the assigned correction",
            "scope": ["app/main.py"],
            "criteria": ["AC-001"],
            "restrictions": ["no production access", "no scope expansion"],
            "pending_gates": ["QA-Verifier", "independent review"],
        }
        for source in ("measured", "estimated", "unavailable"):
            with self.subTest(source=source):
                usage_args = ["FAST", "--source", source]
                if source != "unavailable":
                    usage_args += ["--input", "22000", "--output", "2000",
                                   "--cache", "700", "--reasoning", "600"]
                report = self.run_tool("budget.py", *usage_args)
                self.assertEqual(report["action"], "collect_usage" if source == "unavailable"
                                 else "checkpoint_and_review")
                self.write("qa/budget.json", json.dumps(report))
                compacted = dict(invariants, usage=report, evidence=["qa/check.md", "qa/budget.json"],
                                 expansion_request={"previous_limit": 30000, "requested_limit": 60000,
                                                    "reason": "Fixture: finish remaining validation",
                                                    "status": "requested"},
                                 next_action="Review budget expansion; preserve pending gates")
                # Only a bounded, sanitized record crosses the session boundary.
                self.write("task.md", json.dumps(compacted))
                self.run_tool("context.py", "checkpoint", "TASK-1", "--record", "task.md",
                              "--evidence", "qa/check.md", "--evidence", "qa/budget.json",
                              "--watch", "app/main.py")
                del compacted, report
                resumed = self.run_tool("context.py", "resume", "TASK-1")
                self.assertTrue(resumed["valid"])
                restored = json.loads((self.root / resumed["record"]).read_text())
                for key, value in invariants.items():
                    self.assertEqual(restored[key], value)
                self.assertEqual(restored["usage"]["source"], source)
                self.assertEqual(restored["expansion_request"]["status"], "requested")
                expanded = self.run_tool("budget.py", *usage_args, "--limit", "60000")
                self.assertEqual(expanded["counters"], restored["usage"]["counters"])
                self.assertEqual(expanded["accumulated"], restored["usage"]["accumulated"])
                self.assertEqual(expanded["task_budget"], 60000)
                self.assertFalse(expanded["enforced"])
                # A budget recommendation never edits or approves the TASK.
                self.assertEqual(json.loads((self.root / "task.md").read_text()), restored)
                self.assertTrue(self.run_tool("context.py", "resume", "TASK-1")["valid"])
                restored["pending_gates"] = []
                self.write("task.md", json.dumps(restored))
                stale = self.run_tool("context.py", "resume", "TASK-1", code=1)
                self.assertEqual(stale["changed_references"], ["task.md"])
