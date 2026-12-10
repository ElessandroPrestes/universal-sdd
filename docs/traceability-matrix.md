# Matriz de rastreabilidade (Traceability matrix)

Gerado por `scripts/generate_traceability.py`. Não edite manualmente; execute novamente o gerador após artefatos de origem ou alterações no histórico do Git.

| SPEC | Status | Tarefas (Tasks) | Commits | QA/revisão |
|---|---|---|---|---|
| [SPEC-001](../specs/SPEC-001-mechanized-traceability.md) | Implementada | [TASK-001-01](../tasks/TASK-001-01-mechanized-traceability.md) (Done) | `378134ca` feat(rastreabilidade): mecaniza cadeia de entrega | [REVIEW-001-mechanized-traceability.md](../reviews/REVIEW-001-mechanized-traceability.md) (Approved) |
| [SPEC-002](../specs/SPEC-002-context-budget.md) | Implementada | [TASK-002-01](../tasks/TASK-002-01-context-budget.md) (Done) | `3d723c8c` docs(contexto): registra aprovação da melhoria<br>`63d62440` docs(rastreabilidade): atualiza matriz de contexto<br>`69b61437` feat(contexto): define orçamento por fase | [REVIEW-002-context-budget.md](../reviews/REVIEW-002-context-budget.md) (Approved) |
| [SPEC-003](../specs/SPEC-003-spec-amendment-protocol.md) | Implementada | [TASK-003-01](../tasks/TASK-003-01-spec-amendment-protocol.md) (Done) | `c1019d70` docs(spec): registra aprovação do protocolo<br>`6c8272c2` docs(rastreabilidade): atualiza matriz de emendas<br>`28291570` feat(spec): adiciona protocolo de emendas | [REVIEW-003-spec-amendment-protocol.md](../reviews/REVIEW-003-spec-amendment-protocol.md) (Approved) |
| [SPEC-004](../specs/SPEC-004-structured-acceptance-verification.md) | Implementada | [TASK-004-01](../tasks/TASK-004-01-structured-acceptance-verification.md) (Done) | `c60ce0fd` docs(rastreabilidade): sincroniza matriz com aprovação da SPEC-004<br>`8f7f52e1` docs(qa): registra aprovação da verificação de critérios<br>`b7c623f9` docs(rastreabilidade): atualiza matriz de critérios<br>`3559da52` feat(qa): adiciona verificador de critérios | [REVIEW-004-structured-acceptance-verification.md](../reviews/REVIEW-004-structured-acceptance-verification.md) (Approved) |
| [SPEC-005](../specs/SPEC-005-structured-qa-evidence.md) | Implementada | [TASK-005-01](../tasks/TASK-005-01-structured-qa-evidence.md) (Done) | `8590c403` docs(rastreabilidade): sincroniza matriz com aprovação da SPEC-005<br>`6f764f49` docs(qa): registra aprovação da evidência estruturada<br>`aa7df07a` docs(rastreabilidade): atualiza matriz de evidência<br>`ba1bb92b` feat(qa): adiciona contrato de evidência estruturada | [REVIEW-005-structured-qa-evidence.md](../reviews/REVIEW-005-structured-qa-evidence.md) (Approved) |
| [SPEC-006](../specs/SPEC-006-evolucao-adaptativa.md) | Approved | [TASK-006-01](../tasks/TASK-006-01-fundacao.md) (In review)<br>[TASK-006-02](../tasks/TASK-006-02-contexto.md) (In review)<br>[TASK-006-03](../tasks/TASK-006-03-qualidade.md) (In review)<br>[TASK-006-04](../tasks/TASK-006-04-operacao.md) (In review) | `5eee33ac` docs(release): prepara pré-release experimental v0.1.0-alpha.1<br>`ed70f6d7` fix(qa): rejeita referências malformadas sem truncar IDs<br>`bbfef0c8` docs(operacao): consolida QA independente e observação<br>`fe3a1c3a` test(qualidade): valida escalada de risco e evidências<br>`54850332` docs(fundacao): registra evidência e cobertura da SPEC-006<br>`6d01d74f` test(context): cobre continuidade e expansão de orçamento<br>`2b4b6981` feat: evolui Universal SDD para execução adaptativa e eficiente | [RELEASE-006-readiness.md](../reviews/RELEASE-006-readiness.md) (Go autorizado e condicionado ao CI aprovado no commit final de distribuição)<br>[REVIEW-006-adaptativa.md](../reviews/REVIEW-006-adaptativa.md) (QA independente de AC-009 concluído; Code Review global não iniciado)<br>[REVIEW-006-code.md](../reviews/REVIEW-006-code.md) (Code Review: Approved conforme adendo de CODE-01/02; sem aprovação de release) |

## Vínculos de evidência por atribuição

| Origem | Atribuição | Critérios vinculados | Evidência |
|---|---|---|---|
| [SPEC-006](../specs/SPEC-006-evolucao-adaptativa.md) | FULL TASK-006-01 | AC-001, AC-002, AC-003, AC-008 | [QA-006-01-fundacao.md](../reviews/QA-006-01-fundacao.md) |
| [SPEC-006](../specs/SPEC-006-evolucao-adaptativa.md) | FULL TASK-006-02 | AC-004, AC-005, AC-006, AC-007 | [QA-006-02-contexto.md](../reviews/QA-006-02-contexto.md) |
| [SPEC-006](../specs/SPEC-006-evolucao-adaptativa.md) | FULL TASK-006-03 | AC-001, AC-002, AC-008, AC-009, AC-010 | [QA-006-03-qualidade.md](../reviews/QA-006-03-qualidade.md) |
| [SPEC-006](../specs/SPEC-006-evolucao-adaptativa.md) | FULL TASK-006-04 | AC-009, AC-010 | [QA-006-04-operacao.md](../reviews/QA-006-04-operacao.md) |

## Lacunas de rastreabilidade (Traceability gaps)

- `reviews/RELEASE-006-notes.md` não possui referência de SPEC ou TASK.
