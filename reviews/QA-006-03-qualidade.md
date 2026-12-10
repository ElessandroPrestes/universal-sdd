# Evidência de QA — TASK-006-03

| Campo | Valor |
|---|---|
| ID | QA-EVIDENCE-006-03 |
| Status | Complete (evidência por atribuição; aceitação global pendente) |
| Mode | FULL |
| Source-ID | SPEC-006 |
| Source | specs/SPEC-006-evolucao-adaptativa.md |
| Revision | ed5a5f9d565f9729e29abbc4c2e3e6f931f82013f10e8f1393dfe5df1501e429 |
| TASK | TASK-006-03 |
| Task-File | tasks/TASK-006-03-qualidade.md |
| Task-Revision | 5448731cdd2208dd3d623c97421538cc0c6275e6f7322b5aabc3f5050462861f |
| Build / Commit | 6d01d74; incremento local de teste e evidência na develop |
| Data de Execução | 2026-12-10 |
| Responsável | Agente executor em autoverificação QA; revisão independente pendente |

Ambiente: Git, Python 3 e PyYAML; fixtures temporárias locais. Digests calculados do checkout para comparação estrutural, sujeitos à conferência independente de autoridade. Nenhuma integração de CI remota ou operação em produção demonstrada. Onze testes de qualidade executados com sucesso nesta unidade.

## AC-001

```yaml
criterion_id: AC-001
status: passed
execution_type: automated
execution_date: '2026-12-10'
verified_by: Agente executor em QA local; revisão independente pendente
preconditions_met: true
action_taken: Executar test_ticket_and_assigned_item_require_complete_evidence e test_invalid_bindings_and_records_block.
observable_result: Evidência FAST completa passa na verificação estrutural; critério
  ausente e vínculos inválidos bloqueiam. Testes de roteamento classificam correção
  local como FAST.
reproducible_evidence:
  command: python3 -B -c 'import unittest; loader = unittest.TestLoader(); suite =
    unittest.TestSuite(loader.discover("tests", pattern=pattern) for pattern in ("test_verify_evidence.py",
    "test_route_change.py", "test_generate_traceability.py", "test_repository_quality.py"));
    result = unittest.TextTestRunner(verbosity=2).run(suite); raise SystemExit(not
    result.wasSuccessful())'
  log_or_artifact: reviews/QA-006-03-quality.txt
  details: Ticket FAST autorizado na fixture com critério e artefato local. Autorizações
    da fixture são sintéticas; saída de ferramentas não concede aprovação humana.
exception_ref: N/A
```

## AC-002

```yaml
criterion_id: AC-002
status: passed
execution_type: automated
execution_date: '2026-12-10'
verified_by: Agente executor em QA local; revisão independente pendente
preconditions_met: true
action_taken: Executar test_ticket_and_assigned_item_require_complete_evidence e test_invalid_bindings_and_records_block,
  além de test_examples_and_escalation.
observable_result: Endpoint com dependência moderada classifica como STANDARD; evidência
  completa passa; item divergente ou critério ausente bloqueiam. Revisão independente
  permanece requisito documental, sem alegação de aprovação.
reproducible_evidence:
  command: python3 -B -c 'import unittest; loader = unittest.TestLoader(); suite =
    unittest.TestSuite(loader.discover("tests", pattern=pattern) for pattern in ("test_verify_evidence.py",
    "test_route_change.py", "test_generate_traceability.py", "test_repository_quality.py"));
    result = unittest.TextTestRunner(verbosity=2).run(suite); raise SystemExit(not
    result.wasSuccessful())'
  log_or_artifact: reviews/QA-006-03-quality.txt
  details: SPEC STANDARD da fixture com item de plano e executor atribuídos. Autorizações
    da fixture são sintéticas; saída de ferramentas não concede aprovação humana.
exception_ref: N/A
```

## AC-008

```yaml
criterion_id: AC-008
status: passed
execution_type: automated
execution_date: '2026-12-10'
verified_by: Agente executor em QA local; revisão independente pendente
preconditions_met: true
action_taken: Executar test_sensitive_data_escalation_requires_new_mode_and_full_evidence
  e test_scope_and_mode_are_blocking.
observable_result: Descoberta força FULL e código 1 sob autorização FAST, mesmo com
  evidência FULL completa. Nova autorização FULL simulada remove o bloqueio de classificação,
  mas ausência de evidência mantém o gate bloqueado. Caminhos extras staged e untracked
  também bloqueiam.
reproducible_evidence:
  command: python3 -B -c 'import unittest; loader = unittest.TestLoader(); suite =
    unittest.TestSuite(loader.discover("tests", pattern=pattern) for pattern in ("test_verify_evidence.py",
    "test_route_change.py", "test_generate_traceability.py", "test_repository_quality.py"));
    result = unittest.TextTestRunner(verbosity=2).run(suite); raise SystemExit(not
    result.wasSuccessful())'
  log_or_artifact: reviews/QA-006-03-quality.txt
  details: Ticket FAST da fixture inicialmente válido e posterior descoberta de dados
    sensíveis. Autorizações da fixture são sintéticas; saída de ferramentas não concede
    aprovação humana.
exception_ref: N/A
```

## AC-009

```yaml
criterion_id: AC-009
status: passed
execution_type: manual
execution_date: '2026-12-10'
verified_by: Agente revisor dedicado e independente, sem subdelegação; REVIEW-006
preconditions_met: true
action_taken: Revisar diff e contratos delimitados; conferir claims, gates, migração,
  métricas e observação; executar 18 testes focados, checker e matriz temporária.
observable_result: QA independente de consistência aprovado com ressalvas para AC-009.
  Dezoito testes passaram, checker sem achados e diff/matriz conferidos. Implementações,
  experimentos e integrações não demonstradas estão distinguidos. Cobertura global
  da SPEC e Code Review continuam pendentes.
reproducible_evidence:
  command: Comandos e fontes efetivamente examinados constam no relatório independente
    REVIEW-006.
  log_or_artifact: reviews/REVIEW-006-adaptativa.md
  details: Parecer independente Approved with remarks restrito a AC-009, com REV-01
    global aberto, REV-02 tratado pela consolidação local e REV-03 registrado como
    ressalva temporal dos logs. Não é aprovação de release, Code Review ou autoridade
    de hashes.
exception_ref: N/A
```

## AC-010

```yaml
criterion_id: AC-010
status: passed
execution_type: automated
execution_date: '2026-12-10'
verified_by: Agente executor em QA local; revisão independente pendente
preconditions_met: true
action_taken: Executar test_legacy_project_can_opt_in_and_return_with_history_intact.
observable_result: Migração optativa para FAST e STANDARD conserva referências históricas;
  retorno ao legado produz a matriz original e mantém PROJECT, SPEC e TASK sem diferenças.
reproducible_evidence:
  command: python3 -B -c 'import unittest; loader = unittest.TestLoader(); suite =
    unittest.TestSuite(loader.discover("tests", pattern=pattern) for pattern in ("test_verify_evidence.py",
    "test_route_change.py", "test_generate_traceability.py", "test_repository_quality.py"));
    result = unittest.TextTestRunner(verbosity=2).run(suite); raise SystemExit(not
    result.wasSuccessful())'
  log_or_artifact: reviews/QA-006-03-quality.txt
  details: Projeto monolítico legado em fixture com SPEC, TASK e commit com trailers
    históricos. Autorizações da fixture são sintéticas; saída de ferramentas não concede
    aprovação humana.
exception_ref: N/A
```

## Decisão local

AC-009 dispõe de parecer QA independente Approved with remarks em [REVIEW-006](REVIEW-006-adaptativa.md). A comparação estrutural da atribuição pode passar; isso não encerra a TASK nem libera Code Review global. REV-02 foi tratado nos registros QA/VR e matriz. REV-01 permanece aberto por falta de evidência da TASK-006-01; REV-03 conserva o caráter histórico dos logs anteriores. Não há exceções, aprovação de release ou autoridade de hashes concedidas pelo executor.

## Estado posterior ao Code Review

CODE-01 S2 foi reproduzido em REVIEW-006-code.md: referências FULL malformadas são aceitas por prefixo. Os resultados acima são históricos dos casos exercitados e não cobrem esse caso. A entrega está bloqueada, sem exceção, até correção e nova revisão. O ajuste do digest acompanha somente esta atualização documental da TASK; não altera a atribuição ou os critérios.

## Correção posterior de CODE-01

A resolução passou a comparar tokens completos de SPEC/AC. O log [QA-006-03-exact-refs.txt](QA-006-03-exact-refs.txt) registra nove testes aprovados após a correção, incluindo onze variantes malformadas, SPEC emendada e referências canônicas. O teste negativo esperado anterior apresentou doze falhas de subtestes; o log diagnóstico temporário não é utilizado como evidência de aprovação. Esta atualização não apaga a rejeição histórica nem concede nova aprovação independente.

## Resultado da reavaliação independente

O adendo de [REVIEW-006-code](REVIEW-006-code.md) substitui a rejeição histórica por Code Review Approved para o delta revisado. CODE-01 e CODE-02 fechados; nove testes impactados executados independentemente, referências malformadas bloqueadas e cobertura conjunta 10/10 confirmada. Os dois hashes do delta foram conferidos pelo executor. Não houve aprovação de release, push, merge ou produção.
