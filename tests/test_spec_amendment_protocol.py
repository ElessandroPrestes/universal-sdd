import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
IDS_GUIDE = ROOT / "docs" / "ids-and-traceability.md"
QUALITY_GATES = ROOT / "standards" / "quality-gates.md"
CHANGE_REQUEST_TEMPLATE = ROOT / "templates" / "CHANGE_REQUEST_TEMPLATE.md"


class SpecAmendmentProtocolTests(unittest.TestCase):
    def test_ids_guide_preserves_versioned_predecessors_and_approvals(self):
        content = IDS_GUIDE.read_text(encoding="utf-8")
        self.assertIn("## Ciclo de vida da alteração de SPEC", content)
        self.assertIn("`SPEC-NNN-vN`", content)
        self.assertIn("nunca sobrescreve o predecessor aprovado", content)
        self.assertIn("novo ciclo de aprovação humana aplicável", content)

    def test_change_request_template_contains_both_explicit_paths(self):
        content = CHANGE_REQUEST_TEMPLATE.read_text(encoding="utf-8")
        self.assertIn("## Caminho de esclarecimento leve", content)
        self.assertIn("## Caminho de mudança de escopo", content)
        self.assertIn("Selecione exatamente um caminho", content)
        self.assertIn("Referência durável de aprovação", content)
        self.assertIn("Novo ID de SPEC alterada: SPEC-NNN-vN", content)

    def test_quality_gate_blocks_ambiguous_or_material_changes(self):
        content = QUALITY_GATES.read_text(encoding="utf-8")
        self.assertIn("## Classificação de alteração da SPEC", content)
        self.assertIn("falsa ou desconhecida", content)
        self.assertIn("é um portão de bloqueio", content)
        self.assertIn("Nenhum agente pode classificar a incerteza como um esclarecimento", content)


if __name__ == "__main__":
    unittest.main()
