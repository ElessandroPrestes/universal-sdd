import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
VERIFY = ROOT / "scripts/verify_evidence.py"
MATRIX = ROOT / "scripts/generate_traceability.py"
SOURCE = """| ID | {identity} |
| Status | Approved |
| Mode | {mode} |
| Objective | Corrigir a mensagem do formulário |
| Scope | Mensagem de erro na validação |
| Authorization | Política local 2 aprovada pelo responsável |

```yaml
id: AC-001
preconditions:
  - Formulário vazio
action: Submeter o formulário
expected_result: A mensagem descreve o campo obrigatório
evidence_type: automated
{item}```
"""
RESULT = """
```yaml
criterion_id: AC-001
status: passed
execution_type: automated
execution_date: 2026-12-10
verified_by: QA local
preconditions_met: true
action_taken: Submeteu formulário vazio
observable_result: O texto identificou o campo obrigatório
reproducible_evidence:
  command: python3 -m unittest
  log_or_artifact: reviews/teste.log
  details: Um caso de validação passou
```
"""


class GateThreeTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for directory in ["reviews", "tasks", "specs"]:
            (self.root / directory).mkdir()
        (self.root / "reviews/teste.log").write_text("OK\n")

    def prepare(self, mode):
        identity = "BUG-4" if mode == "FAST" else "SPEC-042"
        self.source = "ticket.md" if mode == "FAST" else "specs/SPEC-042.md"
        source = SOURCE.format(identity=identity, mode=mode,
                               item="plan_item: Plano-1\nassigned_to: Engenharia\n" if mode == "STANDARD" else "")
        self.digest = hashlib.sha256(source.encode()).hexdigest()
        (self.root / self.source).write_text(source)
        self.binding = (f"| Mode | {mode} |\n| Source-ID | {identity} |\n"
                        f"| Source | {self.source} |\n| Revision | {self.digest} |\n")
        if mode == "STANDARD":
            self.binding += "| Item | Plano-1 |\n"
        self.task_args = []
        if mode == "FULL":
            task = self.root / "tasks/TASK-042-01.md"
            task.write_text("| ID | TASK-042-01 |\n| Refs: | SPEC-042, AC-001 |\n")
            task_digest = hashlib.sha256(task.read_bytes()).hexdigest()
            self.task_args = ["--approved-task-sha256", task_digest]
            self.binding += ("| TASK | TASK-042-01 |\n| Task-File | tasks/TASK-042-01.md |\n"
                             f"| Task-Revision | {task_digest} |\n")
        self.file = self.root / "reviews/resultado.md"
        self.file.write_text(self.binding + RESULT)

    def verify(self, success, digest=None):
        proc = subprocess.run([sys.executable, str(VERIFY), "reviews/resultado.md",
                               "--approved-sha256", digest or self.digest, *self.task_args], cwd=self.root,
                              text=True, capture_output=True)
        self.assertEqual(proc.returncode, 0 if success else 1, proc.stdout + proc.stderr)
        report = json.loads(proc.stdout)
        self.assertEqual(report["gate"], "pass" if success else "block")
        return report

    def test_ticket_and_assigned_item_require_complete_evidence(self):
        for mode in ["FAST", "STANDARD", "FULL"]:
            with self.subTest(mode=mode):
                self.prepare(mode)
                self.assertEqual(self.verify(True)["criteria"], {"AC-001": "verified"})
                self.file.write_text(self.binding)
                self.assertEqual(self.verify(False)["criteria"], {"AC-001": "missing"})

    def test_changed_assignment_or_workflow_cannot_reduce_coverage(self):
        self.prepare("FULL")
        self.task_args = []
        self.verify(False)
        self.prepare("FULL")
        task = self.root / "tasks/TASK-042-01.md"
        task.write_text(task.read_text() + "Mudança sem aprovação independente.")
        self.verify(False)
        self.prepare("FULL")
        full_binding = self.binding
        task_args = self.task_args
        self.prepare("STANDARD")
        self.task_args = task_args
        self.file.write_text(full_binding.replace(full_binding.split("| Revision | ")[1].split(" |")[0],
                                                  self.digest) + RESULT)
        self.verify(False)

    def test_sensitive_data_escalation_requires_new_mode_and_full_evidence(self):
        # Synthetic authorization fixture, not a production permission grant.
        self.prepare("FAST")
        self.verify(True)
        assessment = self.root / "assessment.json"
        change = {"kinds": ["local-fix"], "axes": dict.fromkeys(
            ("impact", "complexity", "reversibility", "security", "contracts",
             "data", "dependencies", "breadth", "uncertainty"), "low")}

        def route(authorized_mode, expected_code):
            assessment.write_text(json.dumps(change))
            result = subprocess.run([sys.executable, str(ROOT / "scripts/route_change.py"),
                                     str(assessment), "--authorized-mode", authorized_mode],
                                    cwd=self.root, text=True, capture_output=True)
            self.assertEqual(result.returncode, expected_code, result.stderr)
            return json.loads(result.stdout)

        self.assertEqual(route("FAST", 0)["mode"], "FAST")
        change["kinds"].append("sensitive-data")
        change["axes"]["data"] = "high"
        blocked = route("FAST", 1)
        self.assertEqual(blocked["mode"], "FULL")
        self.assertTrue(blocked["findings"])
        # Even complete FULL evidence cannot raise an existing FAST authority.
        self.prepare("FULL")
        self.verify(True)
        self.assertEqual(route("FAST", 1)["mode"], "FULL")
        # Only an explicit new authorization removes the routing block.
        self.assertEqual(route("FULL", 0)["findings"], [])
        self.file.write_text(self.binding)
        self.assertEqual(self.verify(False)["criteria"], {"AC-001": "missing"})
        self.file.write_text(self.binding + RESULT)
        self.verify(True)

    def test_invalid_bindings_and_records_block(self):
        self.prepare("STANDARD")
        original = self.file.read_text()
        for change in [
            original.replace("Plano-1", "Plano-2"),
            original.replace("| STANDARD |", "| FAST |"),
            original.replace("criterion_id: AC-001", "criterion_id: AC-002"),
            original.replace("status: passed", "status: passed\nstatus: failed"),
            original.replace("status: passed", "status: exception"),
            original.replace("status: passed", "status: failed"),
            original.replace("preconditions_met: true", "preconditions_met: false"),
            original.replace("python3 -m unittest", "N/A"),
            original.replace("reviews/teste.log", "../fora.log"),
            original.replace("reviews/teste.log", "reviews/ausente.log"),
            original + RESULT,
        ]:
            with self.subTest(change=change):
                self.file.write_text(change)
                self.verify(False)
        self.file.write_text(original)
        self.verify(False, "0" * 64)
        with (self.root / self.source).open("a") as source:
            source.write("Mudança de requisito\n")
        self.verify(False)

    def replace_full_task_refs(self, refs):
        task = self.root / "tasks/TASK-042-01.md"
        previous = self.task_args[-1]
        task.write_text("| ID | TASK-042-01 |\n| Refs: | " + refs + " |\n")
        digest = hashlib.sha256(task.read_bytes()).hexdigest()
        self.task_args[-1] = digest
        self.file.write_text(self.file.read_text().replace(previous, digest))

    def test_full_rejects_malformed_reference_tokens(self):
        for refs in ("SPEC-0420, AC-001", "SPEC-042, AC-0010",
                     "SPEC-042suffix, AC-001", "SPEC-042, AC-001suffix",
                     "XSPEC-042, AC-001", "SPEC-042, XAC-001",
                     "SPEC-042, AC-001, AC-0010", "SPEC-042, AC-001-extra",
                     "SPEC-042, AC-001_extra", "specs/SPEC-042.md, AC-001",
                     "SPEC-042, AC-001.json"):
            with self.subTest(refs=refs):
                self.prepare("FULL")
                # Rebind the synthetic approval to isolate exact ID resolution.
                self.replace_full_task_refs(refs)
                self.verify(False)

    def test_full_preserves_exact_refs_and_amended_spec(self):
        for refs in ("SPEC-042, AC-001, ADR-001", "SPEC: SPEC-042; AC: AC-001",
                     "`SPEC-042`, `AC-001`"):
            with self.subTest(refs=refs):
                self.prepare("FULL")
                self.replace_full_task_refs(refs)
                self.verify(True)
        self.prepare("FULL")
        source = self.root / self.source
        source.write_text(source.read_text().replace("| ID | SPEC-042 |", "| ID | SPEC-042-v2 |"))
        previous = self.digest
        self.digest = hashlib.sha256(source.read_bytes()).hexdigest()
        self.file.write_text(self.file.read_text().replace(previous, self.digest).replace(
            "| Source-ID | SPEC-042 |", "| Source-ID | SPEC-042-v2 |"))
        self.replace_full_task_refs("SPEC-042-v2, AC-001, ADR-001")
        self.verify(True)
        self.replace_full_task_refs("SPEC-042-v2extra, AC-001")
        self.verify(False)

    def test_legacy_project_can_opt_in_and_return_with_history_intact(self):
        def git(*args):
            subprocess.run(["git", *args], check=True, cwd=self.root, capture_output=True)

        git("init", "-q")
        (self.root / "PROJECT.md").write_text("# Projeto monolítico\nFluxo de funcionalidade.")
        (self.root / "specs/SPEC-001.md").write_text("| ID | SPEC-001 |\n| Status | Implementada |")
        (self.root / "tasks/TASK-001-01.md").write_text("| ID | TASK-001-01 |\n| SPEC | SPEC-001 |")
        git("add", ".")
        git("-c", "user.name=QA", "-c", "user.email=qa@example.invalid", "commit", "-qm",
            "Entrega\n\nSpec-Ref: SPEC-001\nTask-Ref: TASK-001-01")

        def matrix():
            subprocess.run([sys.executable, str(MATRIX), "--repo-root", str(self.root)], check=True,
                           capture_output=True)
            return (self.root / "docs/traceability-matrix.md").read_text()

        original = matrix()
        self.assertIn("Nenhuma detectada", original)
        self.prepare("FAST")
        self.verify(True)
        fast = matrix()
        self.assertIn("BUG-4](../ticket.md)", fast)
        self.assertIn("AC-001", fast)
        self.file.write_text(self.binding)
        self.assertIn("critérios ausentes", matrix())
        self.prepare("STANDARD")
        self.verify(True)
        standard = matrix()
        self.assertIn("STANDARD Plano-1", standard)
        self.assertIn("Nenhuma detectada", standard)
        self.assertIn("TASK-001-01", standard)
        self.file.unlink()
        (self.root / self.source).unlink()
        self.assertEqual(matrix(), original)
        git("diff", "--exit-code", "HEAD", "--", "PROJECT.md", "specs/SPEC-001.md", "tasks/TASK-001-01.md")
