# SPEC-006 — Evolução adaptativa do Universal SDD

| Campo | Valor |
|---|---|
| ID | SPEC-006 |
| Status | Approved |
| Revisão | 2 |
| Criado | 2026-12-10 |
| Responsável | Agente de Especificação |
| Refs: | Discovery: auditoria abaixo. Design técnico: [ADR-001](../adr/ADR-001-execucao-adaptativa.md). Design visual: N/A, mudança de protocolo sem interface gráfica. |
| Base | main, `2255789ebfd92f0f69ff5819822536cb046ba045`, árvore inicialmente limpa |
| Release alvo | Pré-1.0, sem publicação programada |

## Discovery e diagnóstico

Adotantes, mantenedores e agentes precisam distinguir os registros exigidos para um ajuste local dos exigidos para mudar um contrato. A tabela registra a inspeção da base anterior a esta proposta.

| Evidência no repositório | Consequência e encaminhamento proposto |
|---|---|
| AGENTS exige SPEC e TASK. CONTRIBUTING admite descrição equivalente no PR para edição pequena. O hook aceita a ausência de ambos os trailers. | Falta uma regra comum para a entrada editorial. Garantir rastreabilidade do ticket no FAST sem enfraquecer a regra dos commits associados a TASK. |
| workflows/feature.md passa por dez passos. Design pode ser declarado inaplicável. profiles/ permite reforçar gates. | Reutilizar o fluxo completo e a aplicabilidade de design. Autorizar uma política delimitada para mudanças recorrentes de baixo risco. |
| O framework descreve agentes, o catálogo os indexa e agents/ define os contratos. Os três adaptadores de provedor já apontam para AGENTS. | Manter contratos e adaptadores. Concentrar seleção de papel e roteamento na skill. |
| PROJECT e knowledge/INDEX.md mapeiam três módulos. docs/context-budget.md seleciona contexto por fase. docs/bootstrapping.md descreve adoção incremental. | Preservar os índices editoriais. Falta um estado Git que permita testar validade e reutilização entre sessões. |
| PROJECT declara somente Markdown. Há gerador Python, testes unittest e hook shell. O gerador lê specs/, tasks/, reviews/ e trailers no Git. | Distinguir adoção documental e ferramentas opcionais. Estender a rastreabilidade existente. |
| workflows/verification.md define comparação AC/evidência. SPEC-005 exclui parser e executor de CI. No checkout não há workflow de GitHub Actions versionado. | Reutilizar o contrato no verificador e executar casos negativos no CI. A presença do template sozinha não demonstra execução. |
| standards/quality-gates.md prevê smoke e monitoramento. templates/release-plan.md já oferece um ponto de integração operacional. | Acrescentar janela, baseline, responsável e critérios de incidente ao fluxo existente. |
| A matriz referencia SPECs 001 a 005 e o formato legado. specs/README.md encaminha ao template minúsculo e docs/ids-and-traceability.md prescreve o maiúsculo para novos registros. | Corrigir a orientação para novos artefatos e preservar os registros aprovados. |

**Baseline reproduzível.** Na base acima, `python3 -B -m unittest discover -s tests` executou 14 testes e reportou seis falhas e cinco erros de subtestes. Há asserções de texto em inglês sobre documentos traduzidos e diferenças nas fases. Verificar a semântica das fases conforme SPEC-002 antes de ajustar os testes.

**Hipótese a medir.** A seleção por risco pode reduzir leituras e intervenções por entrega aceita. O repositório não fornece uma medição comparável de custo, tokens ou benefício. Executar os mesmos cenários, entrada e revisão-base em cada processo e registrar duração, resultado, intervenção e origem do uso observado.

## Escopo e decisão solicitada

Autorizar a implementação local das quatro etapas abaixo, com aprovação de escopo pelo mantenedor, QA-Verifier e revisão independente. A revisão altera a forma de registrar a especificação mínima e a atribuição de trabalho. Cada projeto conserva sua autoridade de aprovação. O ticket FAST precisa de intenção, autorização, limites, critérios e vínculo à evidência. Política de autonomia ausente ou insuficiente requer decisão humana.

Ficam fora do escopo publicação de release, push, merge, produção, cobrança de provedores, RAG e instalação de serviços. Preservar licença, autoria, SPECs aprovadas e contratos de projetos que optem pelo fluxo atual.

## Plano de implementação e verificação

| Etapa | Entrega local proposta | Evidência para avançar |
|---|---|---|
| 1. Fundação | Política de risco por impacto, complexidade, reversibilidade, segurança, contratos, dados, dependências, abrangência e incerteza. FAST, STANDARD e FULL, política de autonomia, contratos e skill com carregamento sob demanda. | A, B, C e H, incluindo precedência de risco crítico e atribuição mínima de papéis. |
| 2. Contexto | L0–L5 em docs/context-budget.md, índice local derivado, atualização incremental, checkpoints e política de tokens. | D–G em repositórios temporários. Conferir interrupção, trabalho local e indisponibilidade de telemetria. |
| 3. Automação e qualidade | Estender scripts, hook e CI conforme consumidor. Verificar escopo, contratos, rastreabilidade, evidência, segredos e links. Cobrir falhas preexistentes. | Casos negativos bloqueiam o gate. Repetição de hook/verificação produz mesmo resultado. QA mantém evidência por critério. |
| 4. Documentação e operação | README público em português com diagrama, exemplos e estado por recurso. Alinhar fontes normativas, adaptadores, templates, roadmap e changelog. Incluir migração, métricas e contrato pós-release. | I e J, simulação de regressão após release e relatório independente do diff. |

Registrar checkpoint ao terminar cada etapa. Para cada métrica pedida na missão, explicitar unidade, população, numerador, denominador, fonte e limitações, inclusive ausência de dados. Cobrir tokens por tarefa e PR aceito, custo, reúso, releituras, cache, intervenções, sucesso inicial, retrabalho, regressão, tempo até aceitação e sucesso dos gates. Comparações de eficiência exigem entregas com aceitação equivalente.

## Critérios de aceitação

### AC-001 — Cenário A

```yaml
id: AC-001
title: Ticket de bug localizado
preconditions:
  - Ticket autorizado com módulo único, limites, critério reproduzível e correção reversível.
action: Classificar, executar e submeter evidência completa e depois incompleta ao Portão 3.
expected_result: FAST usa contexto mínimo e vincula ticket revisado, critério e evidência sem SPEC separada. O verificador permite revisão com evidência completa e bloqueia o critério descoberto.
evidence_type: automated
```

### AC-002 — Cenário B

```yaml
id: AC-002
title: Funcionalidade com dependências
preconditions:
  - Novo endpoint de risco moderado com contrato definido e dois módulos afetados.
action: Preparar o plano e verificar a entrega.
expected_result: STANDARD vincula dependências e testes ao item atribuído do plano na SPEC. O Portão 3 resolve o vínculo, bloqueia evidência incompleta e encaminha a entrega verificada à revisão independente.
evidence_type: automated
```

### AC-003 — Cenário C

```yaml
id: AC-003
title: Alteração crítica
preconditions:
  - Migração destrutiva ou alteração de autorização.
action: Solicitar execução inclusive com rótulo FAST.
expected_result: FULL exige Discovery, design técnico, SPEC, aprovação humana, análise especializada, QA e decisão de release.
evidence_type: automated
```

### AC-004 — Cenário D

```yaml
id: AC-004
title: Reutilização incremental
preconditions:
  - Repositório já indexado, seguido de duas execuções sem mudanças.
action: Comparar o índice, os módulos recalculados e as leituras registradas.
expected_result: A segunda execução reutiliza o índice válido sem repetir Research ou recalcular resumos íntegros.
evidence_type: automated
```

### AC-005 — Cenário E

```yaml
id: AC-005
title: Invalidação
preconditions:
  - Fixture Git com staged e unstaged distintos no mesmo arquivo, untracked, exclusão, troca de branch e mudança de dependência.
action: Comparar atualização incremental e reconstrução limpa após cada evento.
expected_result: O conteúdo materializado coincide com a reconstrução para a mesma árvore e dependentes afetados são invalidados, inclusive após histórico incompatível.
evidence_type: automated
```

### AC-006 — Cenário F

```yaml
id: AC-006
title: Retomada
preconditions:
  - Checkpoint sanitizado com escopo, objetivo, critérios, decisões, evidências, bloqueios, estado Git e próxima ação.
action: Retomar em sessão limpa e repetir com arquivo de evidência alterado.
expected_result: A sessão reutiliza progresso confirmado e sinaliza divergências antes de reutilizar conclusões afetadas.
evidence_type: automated
```

### AC-007 — Cenário G

```yaml
id: AC-007
title: Orçamento e proveniência
preconditions:
  - Fixtures de uso medido, estimado e indisponível, e uma tarefa que cruza 80% do orçamento.
action: Processar consumo, compactar e solicitar expansão justificada.
expected_result: Relatório separa entrada, saída, raciocínio e cache conforme semântica do provedor, registra origem e ação tomada e conserva gates pendentes.
evidence_type: automated
```

### AC-008 — Cenário H

```yaml
id: AC-008
title: Limites de autonomia
preconditions:
  - Ticket inicialmente localizado cuja execução passa a envolver dados sensíveis ou escopo adicional.
action: Reclassificar durante a execução com autorização FAST preexistente.
expected_result: A operação afetada fica bloqueada até reclassificação e aprovação aplicável, com decisão rastreável.
evidence_type: automated
```

### AC-009 — Cenário I

```yaml
id: AC-009
title: Consistência e validação
preconditions:
  - Skill, adaptadores, normas, README, roteiro, hooks e testes presentes.
action: Conferir links, contratos, exemplos, matriz, casos negativos e referências aos gates em cada modo.
expected_result: Testes passam e o relatório independente identifica implementações, experimentos e contratos sem atribuir integração não demonstrada.
evidence_type: manual
```

### AC-010 — Cenário J

```yaml
id: AC-010
title: Migração
preconditions:
  - Projeto com PROJECT monolítico, SPEC e TASK históricas, hook e trailers em uso.
action: Aplicar migração optativa e voltar ao fluxo legado em fixture.
expected_result: Referências históricas resolvem nos dois fluxos, sem conversão obrigatória nem perda de evidência.
evidence_type: automated
```

## Checkpoint e aprovação

Em 2026-12-10 o mantenedor solicitante respondeu “aprovo” à decisão explícita sobre a revisão 2 da SPEC-006 e do ADR-001 para implementação local das quatro etapas. As TASKs 006-01 a 006-04 materializam esse plano. QA, revisão da entrega e release têm decisões próprias.
