# Evidência de QA — TASK-006-01

| Campo | Valor |
|---|---|
| ID | QA-EVIDENCE-006-01 |
| Status | Complete (evidência local por atribuição; aceitação global pendente) |
| Mode | FULL |
| Source-ID | SPEC-006 |
| Source | specs/SPEC-006-evolucao-adaptativa.md |
| Revision | ed5a5f9d565f9729e29abbc4c2e3e6f931f82013f10e8f1393dfe5df1501e429 |
| TASK | TASK-006-01 |
| Task-File | tasks/TASK-006-01-fundacao.md |
| Task-Revision | 172df0c8d44475913ddd9930ce3aab1fc38a1bd445b89595ab6be5f0311c3640 |
| Build / Commit | 6d01d74 e incremento documental local na develop |
| Data de Execução | 2026-12-10 |
| Responsável | Executor documental; delta conferido por revisor QA independente em REVIEW-006 |

Ambiente: Python 3, Git e PyYAML, fixtures locais temporárias. Log reutilizado: onze testes em QA-006-03-quality.txt; o revisor independente reexecutou dezoito testes focados conforme REVIEW-006. Cinco hashes das fontes executadas foram conferidos nesta unidade e continuam iguais. Nenhum teste novo ou modificação de runtime requer nova suíte. Os relatórios não atestam autorização humana apenas pelo digest; o corpo original do parecer não avaliou esta evidência; o adendo posterior a examinou independentemente.

## AC-001

```yaml
criterion_id: AC-001
status: passed
execution_type: automated
execution_date: '2026-12-10'
verified_by: Executor documental; execução independente dos testes descrita em REVIEW-006
preconditions_met: true
action_taken: Conferir test_examples_and_escalation, test_ticket_and_assigned_item_require_complete_evidence
  e casos negativos de vínculos.
observable_result: Correção local classifica FAST. Evidência completa de ticket passa
  sem SPEC separada, critério ausente bloqueia; vínculo inválido também bloqueia.
reproducible_evidence:
  command: python3 -B -m unittest discover -s tests -p 'test_route_change.py' -v &&
    python3 -B -m unittest discover -s tests -p 'test_verify_evidence.py' -v
  log_or_artifact: reviews/QA-006-03-quality.txt
  details: 'Fixture de ticket FAST com intenção, autorização, limite, critério e artefato
    local. Log combinado: 11 testes OK. Parecer independente documenta 18 testes focados
    e os limites dos controles. Autorizações dos testes são sintéticas; não concedem
    acesso real.'
exception_ref: N/A
```

## AC-002

```yaml
criterion_id: AC-002
status: passed
execution_type: automated
execution_date: '2026-12-10'
verified_by: Executor documental; execução independente dos testes descrita em REVIEW-006
preconditions_met: true
action_taken: Conferir test_examples_and_escalation e test_ticket_and_assigned_item_require_complete_evidence,
  com casos negativos de item e evidência.
observable_result: Endpoint classifica STANDARD. Item atribuído resolve e vincula
  evidência, ausência de critério e item divergente bloqueiam. Dependências, revisão
  e contexto seletivo permanecem no contrato documental.
reproducible_evidence:
  command: python3 -B -m unittest discover -s tests -p 'test_route_change.py' -v &&
    python3 -B -m unittest discover -s tests -p 'test_verify_evidence.py' -v
  log_or_artifact: reviews/QA-006-03-quality.txt
  details: 'Fixture de endpoint com dependência moderada e SPEC STANDARD com item
    atribuído. Log combinado: 11 testes OK. Parecer independente documenta 18 testes
    focados e os limites dos controles. Autorizações dos testes são sintéticas; não
    concedem acesso real.'
exception_ref: N/A
```

## AC-003

```yaml
criterion_id: AC-003
status: passed
execution_type: automated
execution_date: '2026-12-10'
verified_by: Executor documental; execução independente dos testes descrita em REVIEW-006
preconditions_met: true
action_taken: Conferir test_examples_and_escalation e test_scope_and_mode_are_blocking,
  além do contrato workflows/full.md e seleção docs/workflows.md.
observable_result: Tipos críticos e incerteza desconhecida classificam FULL. A autorização
  FAST insuficiente retorna bloqueio. FULL exige Discovery/design, SPEC e aprovação
  humana, TASK, QA, revisão e decisão de release nos contratos. A ferramenta não concede
  nem coleta essas aprovações.
reproducible_evidence:
  command: python3 -B -m unittest discover -s tests -p 'test_route_change.py' -v &&
    python3 -B -m unittest discover -s tests -p 'test_verify_evidence.py' -v
  log_or_artifact: reviews/QA-006-03-quality.txt
  details: 'Fixture de alteração crítica incluindo autorização, arquitetura e operação
    destrutiva, inclusive partindo de classificação local. Log combinado: 11 testes
    OK. Parecer independente documenta 18 testes focados e os limites dos controles.
    Autorizações dos testes são sintéticas; não concedem acesso real.'
exception_ref: N/A
```

## AC-008

```yaml
criterion_id: AC-008
status: passed
execution_type: automated
execution_date: '2026-12-10'
verified_by: Executor documental; execução independente dos testes descrita em REVIEW-006
preconditions_met: true
action_taken: Conferir test_sensitive_data_escalation_requires_new_mode_and_full_evidence
  e test_scope_and_mode_are_blocking.
observable_result: Descoberta força FULL e bloqueia FAST mesmo com evidência FULL
  completa. Nova autorização FULL explícita na fixture remove o bloqueio de classificação,
  mas evidência ausente mantém o gate bloqueado; escopo extra também bloqueia.
reproducible_evidence:
  command: python3 -B -m unittest discover -s tests -p 'test_route_change.py' -v &&
    python3 -B -m unittest discover -s tests -p 'test_verify_evidence.py' -v
  log_or_artifact: reviews/QA-006-03-quality.txt
  details: 'Fixture inicialmente FAST com autorização válida que passa a envolver
    dados sensíveis ou caminhos adicionais. Log combinado: 11 testes OK. Parecer independente
    documenta 18 testes focados e os limites dos controles. Autorizações dos testes
    são sintéticas; não concedem acesso real.'
exception_ref: N/A
```

## Decisão local

O adendo de [REVIEW-006](REVIEW-006-adaptativa.md) examinou independentemente este registro e reproduziu os quatro resultados estruturais: cobertura conjunta de 10/10 critérios, sem IDs ausentes ou desconhecidos. REV-01 e REV-02 foram fechados documentalmente. A atualização final de metadados e consolidação conserva a evidência e não altera runtime, testes ou contratos examinados.

A comparação estrutural passa; isso não concede aceitação integral ou Code Review global. O responsável ainda deve decidir os demais controles do Portão 3 e a autoridade exigida para os vínculos. Não há certificação externa dos digests nem autorização de release ou produção.
