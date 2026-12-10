# Revisão (Review): consistência adaptativa — QA independente de AC-009

## Metadados

| Campo | Valor |
|---|---|
| ID | REVIEW-006 |
| Status | QA independente de AC-009 concluído; Code Review global não iniciado |
| SPEC/TASK | SPEC-006 revisão 2; TASK-006-03; TASK-006-04 |
| Build/commit | develop, HEAD `6d01d74fe5baf0f6bb6c5e269ca4da1469ea3c16`, com alterações locais examinadas |
| Base do diff | `2255789ebfd92f0f69ff5819822536cb046ba045` |
| Revisor | Agente dedicado em papel de QA independente, distinto do executor dos artefatos; sem subdelegação |
| Data | 2026-12-10 |

## Escopo revisado

Revisão independente delimitada de QA e consistência prevista no AC-009, autorizada na unidade da TASK-006-04. Não constitui o Code Review da entrega, não aceita integralmente a SPEC-006 e não libera o Portão 3 global. Nenhuma implementação, TASK, SPEC, matriz ou evidência do executor foi alterada por este revisor.

- Critério: AC-009 — links, contratos, exemplos, matriz, casos negativos e gates nos três modos; distinção entre implementações, experimentos e integrações não demonstradas.
- Normas e decisão: PROJECT.md, agents/qa.md, agents/review.md, docs/context-budget.md, docs/workflows.md, docs/governance.md, docs/ids-and-traceability.md, standards/quality-gates.md, ADR-001 revisão 2 e template de review.
- Caminhos de implementação examinados: `scripts/context.py`, `scripts/budget.py`, `scripts/route_change.py`, `scripts/verify_evidence.py`, `scripts/check_repository.py`, `scripts/generate_traceability.py`, `scripts/metrics.py`, `templates/hooks/commit-msg`, `.github/workflows/quality.yml`.
- Contratos e apresentação: `AGENTS.md`, `UNIVERSAL_SDD_FRAMEWORK.md`, `README.md`, `ROADMAP.md`, `CHANGELOG.md`, `CLAUDE.md`, `GEMINI.md`, `COPILOT.md`, `skills/universal-sdd/SKILL.md`, `workflows/{fast,standard,full,verification,post-release}.md`, `docs/{getting-started,architecture,metrics,traceability-matrix}.md`, `agents/{implementation,spec,task}.md`, `templates/release-plan.md` e `knowledge/modules/delivery-and-quality.md`.
- Testes lidos: `tests/test_context_runtime.py`, `tests/test_verify_evidence.py`, `tests/test_route_change.py`, `tests/test_repository_quality.py` e `tests/test_budget_execution.py`; testes existentes do gerador/hook também executados.
- Evidências examinadas: `reviews/QA-006-02-contexto.md`, `QA-006-02-continuity.txt`, `QA-006-02-efficiency.txt`, `QA-006-03-qualidade.md`, `QA-006-03-quality.txt`, `VR-006-03-qualidade.json`, `QA-006-04-operacao.md`, `QA-006-04-observacao.json` e o log histórico `QA-006-unittest.log`. O log global fornecido pelo executor em `/tmp/universal-sdd-precommit-tests.txt` foi lido como evidência suplementar temporária, sem atribuir execução independente.

Expansão seletiva L4/L5: leitura de código, testes e logs necessária para conferir claims e validade da evidência. Sem Research externo, auditoria global ou execução de serviços. Os testes e scripts da árvore examinada permaneceram estáveis durante esta revisão, conforme compromisso do executor.

## Resultado da comparação

| Categoria | Constatação e limite reproduzível |
|---|---|
| Implementado localmente | Roteamento por dimensões declaradas e escopo Git; índice e checkpoint; avaliador de orçamento; verificação estrutural por atribuição; matriz; checker documental; agregador de métricas; testes e hook opcional presentes. Código e casos negativos sustentam essas capacidades locais. |
| Protocolo documental | FAST usa ticket autorizado, STANDARD usa item atribuído, FULL preserva SPEC/TASK. Os três workflows apontam para QA-Verifier e gates. Skill, adaptadores e núcleo encaminham aos mesmos registros e limites de autoridade. Classificar risco não concede permissão. |
| Experimental | Calibração de orçamento, classificação sobre declarações do operador e comparação de eficiência por entrega aceita. Nenhum resultado de economia real ou eficácia em projetos representativos foi demonstrado. README, roadmap e docs/metrics.md conservam essa distinção. |
| Dependente de integração | Adaptadores são texto; descoberta da skill, escolha de modelo, compactação efetiva, coleta de uso/franquia, cache, PR remoto e monitoramento contínuo dependem do cliente/adotante. `budget.py` retorna `enforced: false`; os testes de continuidade simulam executor e compactação do registro. |
| CI | Há configuração versionada para testes, checker e geração da matriz. Execução remota, proteção de branch e obrigatoriedade do check não foram demonstradas. O workflow não concede aprovação humana nem verifica sozinho todos os gates de uma entrega adotante. |
| Segurança e links | Checker detecta padrões comuns de credenciais, caminhos sensíveis selecionados, destinos locais e metadados da skill. Não prova ausência universal de segredos, validade de URLs externas ou existência de âncoras; não substitui revisão de segurança. Nenhuma integração adicional é atribuída a ele neste parecer. |
| Observação | Fixture da TASK-006-04 registra baseline 4/1000 = 0,4%, janela de 30 minutos, mínimo de 1000 e limiar de 1%. 20/1000 = 2% implica regressão; 10 requisições são inconclusivas. Incidente e escalonamento são simulados e não demonstram coleta ou ação em produção. |
| Matriz | Geração independente em `/tmp/REVIEW-006-traceability.md` reproduziu vínculos das evidências 02/03 e lacunas de commits das TASKs 01/03. A matriz exibe cobertura estrutural; não equivale a aprovação de comportamento. A evidência 04 foi disponibilizada posteriormente e requer nova geração pelo executor. |

## Achados (Findings)

| ID | Severidade | Local | Evidência e impacto | Correção requerida | Status |
|---|---|---|---|---|---|
| REV-01 | S2, bloqueador da aceitação global | TASK-006-01; cobertura conjunta SPEC-006 | Evidência estruturada da atribuição 01 não foi disponibilizada nesta unidade. Os logs de roteamento não substituem o registro de QA por atribuição e conferência de autoridade. Não há base para aceitar integralmente a SPEC ou iniciar Code Review global. | Consolidar evidência da TASK-006-01, cobertura conjunta e decisão do QA-Verifier, com autoridade dos vínculos conferida. | Open (Aberto), fora do fechamento desta unidade |
| REV-02 | S3, consolidação documental | `reviews/QA-006-03-qualidade.md`, `reviews/VR-006-03-qualidade.json`, `reviews/QA-006-04-operacao.md`, `docs/traceability-matrix.md` | No momento da leitura, AC-009 está `failed` porque aguardava este relatório; VR03 bloqueia e a matriz ainda não contém este parecer/registro 04. O estado anterior é correto historicamente, mas não expressa o resultado atual da revisão independente. | Referenciar este parecer nos registros de AC-009 e atualizar verificação/matriz após consolidar as revisões locais. Preservar histórico, limites e demais bloqueios. | Open (Aberto), consolidação pelo executor pendente |
| REV-03 | S4, limite de evidência | `reviews/QA-006-unittest.log`; `/tmp/universal-sdd-precommit-tests.txt` | Log versionado histórico tem 26 testes; log temporário global tem 32 e precede os dois testes incrementais de continuidade/escalonamento. Apresentá-los isoladamente como suíte atual integral seria incorreto. Ambos os incrementos foram cobertos pela execução independente focada abaixo. | Manter identificação temporal dos logs. Preservar evidência atual durável dos resultados utilizados; não atribuir execução global independente ou CI remoto. | Registrado como ressalva; delta validado nesta revisão |

Nenhum defeito bloqueador adicional foi identificado na consistência coberta por AC-009. Os achados globais acima não foram aceitos como exceções nem convertidos em aprovação.

## Validações e evidência reproduzível

Executado pelo revisor em 2026-12-10, Python 3 e Git locais:

```sh
python3 -B -c 'import unittest; loader = unittest.TestLoader(); suite = unittest.TestSuite(loader.discover("tests", pattern=pattern) for pattern in ("test_context_runtime.py", "test_verify_evidence.py", "test_route_change.py", "test_generate_traceability.py", "test_repository_quality.py")); result = unittest.TextTestRunner(verbosity=2).run(suite); raise SystemExit(not result.wasSuccessful())'
python3 -B scripts/check_repository.py
git diff --check
python3 -B scripts/generate_traceability.py --output /tmp/REVIEW-006-traceability.md
```

Resultado independente: **18 testes passaram em 16,029 s** (7 contexto + 11 qualidade), código 0; checker **0 achados**, código 0; diff sem problemas de whitespace, código 0; matriz temporária gerada, código 0. Mensagens de rejeição do hook no teste são casos negativos esperados. A execução cobriu rejeição de evidência ausente/ambígua, revisões divergentes, alteração da atribuição, critério desconhecido, escape de caminho, risco acima da autorização, escopo extra, trailers parciais e link/credencial sintéticos. A migração conserva artefatos históricos e volta à matriz original na fixture.

Reutilizados, sem alegar autoria independente: log de 13 testes de contexto/orçamento em `QA-006-02-efficiency.txt` e log global temporário de 32 testes, ambos OK. `QA-006-02-continuity.txt` e `QA-006-03-quality.txt` têm resultados coerentes com a reexecução independente. Não houve execução da suíte global nesta revisão; os comandos focados validam os deltas dos logs anteriores.

Impressões digitais de parte das fontes efetivamente executadas, medidas pelo revisor para identificar esta fotografia (não são prova da autoridade de aprovação da SPEC/TASK):

```text
30f99317f9c069369fd8b9069e5ee7343f649a40c4e7332cdd5554bdab9bb528  scripts/context.py
c981a5933d4db9feef90e544c038bdfe9545fb3c35d22333538775ad03184079  scripts/budget.py
8369bc69208c94ba6149e4014f10ded31f5ed3169b373104b257a60ceca70477  scripts/verify_evidence.py
5c5780dae300e13c331ab95c65a791a3d4741c7c732a679afbafbcfdf6652723  tests/test_context_runtime.py
f54eceaa8b7be59024f825aee28eda9271561b40510d3a23ab7f253885fa9391  tests/test_verify_evidence.py
```

## Verificações

- [x] Escopo e resultado de consistência de AC-009 conferidos; aceitação integral da SPEC não avaliada/concedida.
- [x] Arquitetura e limites do ADR-001 preservados nos caminhos examinados.
- [x] Testes focados cobrem comportamentos e casos negativos relevantes ao parecer.
- [x] Segurança documental e limites operacionais avaliados; sem interface gráfica nova, teste de acessibilidade de aplicação inaplicável nesta unidade.
- [x] Documentação, migração optativa e retorno ao legado coerentes com as fixtures; consolidação documental identificada em REV-02.
- [x] Nenhuma expansão de escopo não aprovada identificada no escopo examinado.
- [ ] Cobertura conjunta, autoridade independente dos digests e todos os gates da SPEC-006 concluídos.

## Decisão

**Approved with remarks (Aprovado com ressalvas), exclusivamente para o resultado de QA independente de consistência do AC-009.** Há evidência suficiente para registrar esse resultado manual e vincular este relatório às atribuições 03/04. A distinção entre implementado, experimental e dependente de integração foi conferida; testes focados passaram e os casos negativos relevantes bloqueiam nas fixtures.

O executor deve consolidar os registros conforme REV-02; a existência deste parecer não altera automaticamente evidência nem decisão do QA-Verifier. **No-go para aceitação integral da SPEC-006 e início do Code Review global**, enquanto cobertura conjunta e demais pendências do Portão 3 não forem resolvidas. Este agente não concedeu aprovação de Code Review, release, merge, push, produção, exceção ou autoridade de hashes.

Riscos residuais: ferramentas conferem declarações e vínculos locais; CI remoto, integrações de provedores, redução real de custo e operação de produção não demonstrados. Mudança posterior em runtime, testes ou contratos relevantes exige avaliar o delta antes de reutilizar este parecer. Consolidação de metadados/evidências não demonstra por si só mudança nesses comportamentos.

Revisor: agente dedicado de QA independente, 2026-12-10T15:13:14-03:00. Artefato produzido sem commit ou push; orçamento de até 20 chamadas, sem retentativas, pesquisa externa ou subdelegação.

## Adendo — revisão independente do delta da fundação e cobertura conjunta

Data: 2026-12-10. Nova unidade autorizada para completar evidência da TASK-006-01 e conferir cobertura conjunta. Mesmo revisor independente, sem subdelegação; limite de oito chamadas, nenhuma pesquisa externa ou repetição de testes estáveis. Este adendo preserva o corpo anterior como fotografia histórica e atualiza somente as constatações identificadas abaixo.

### Delta e validação

Examinados integralmente `reviews/QA-006-01-fundacao.md`, `reviews/VR-006-01-fundacao.json`, `reviews/VR-006-consolidado.json` e a TASK-006-01 atual. Conferidas as consolidações de AC-009 nas evidências 03/04, os respectivos relatórios VR03/VR04, as atribuições e autorizações registradas nas TASKs 01/03/04 e os vínculos da matriz atual. Conferidos novamente o contrato FULL, os testes de roteamento e os trechos de aprovação e AC-003 da SPEC-006 revisão 2 e ADR-001 aceita revisão 2. Nenhum artefato não examinado recebe aprovação por este adendo.

Os cinco SHA-256 publicados no corpo original continuam idênticos. A consulta dirigida ao diff de `scripts/`, `tests/`, `workflows/`, `skills/` e `standards/` contra HEAD mostrou somente `tests/test_verify_evidence.py`, cujo hash coincide com a fotografia já executada pelo revisor. Não apareceu delta novo nesses caminhos. Os dezoito testes da primeira revisão permanecem reutilizáveis para esta unidade documental; nenhum teste foi reexecutado.

O revisor recalculou os hashes atuais da fonte, das quatro TASKs e das quatro evidências, comparou-os com o consolidado e chamou diretamente `verify_evidence.verify` para cada atribuição, usando esses valores. Os quatro resultados corresponderam exatamente aos relatórios registrados e retornaram `pass`. A união foi comparada aos IDs lidos da SPEC e às chaves da cobertura consolidada: **10/10 critérios, nenhum ausente ou desconhecido**. Essa operação foi de conferência estrutural local, não execução de comportamento nem coleta de aprovação humana.

| Atribuição | Critérios conferidos | Resultado estrutural reproduzido |
|---|---|---|
| TASK-006-01 | AC-001, AC-002, AC-003, AC-008 | pass |
| TASK-006-02 | AC-004, AC-005, AC-006, AC-007 | pass |
| TASK-006-03 | AC-001, AC-002, AC-008, AC-009, AC-010 | pass |
| TASK-006-04 | AC-009, AC-010 | pass |

Reprodução: calcular SHA-256 da SPEC e de cada TASK atual e executar o comando de `workflows/verification.md` para a evidência correspondente, passando os dois digests; comparar os mapas `criteria` com os quatro objetos `report` de `VR-006-consolidado.json`. A união deve coincidir com os blocos YAML de critérios da SPEC. Para conferir integridade da fotografia, recalcular também os hashes das evidências e comparar aos campos `evidence_sha256` do consolidado. Digests calculados assim reproduzem a checagem estrutural, mas não demonstram por si a origem autorizada desses valores.

### AC-003: comportamento exercitado e obrigação documental

A nova evidência aponta para testes efetivamente executados na revisão anterior. `test_examples_and_escalation` verifica FULL para autorização, arquitetura, pagamentos, dados sensíveis, operação destrutiva e incerteza desconhecida; `test_scope_and_mode_are_blocking` verifica código 1 quando uma avaliação crítica é submetida com autorização FAST. A fixture de dados sensíveis de `test_verify_evidence.py` demonstra adicionalmente que evidência FULL completa não amplia autorização FAST. Essas são verificações automatizadas reais em fixtures, com autorizações sintéticas.

Discovery, design técnico, aprovação humana, análise especializada aplicável, QA e decisão de release são obrigações do protocolo FULL e dos gates, não operações implementadas ou concedidas pelo classificador. O contrato FULL exige aprovação humana e responsáveis pelas verificações especializadas aplicáveis; o encaminhamento ao workflow de funcionalidade e aos gates mantém o restante do percurso. Os testes não executam Discovery nem obtêm aprovação humana ou decisão de release. A evidência nova explicita corretamente essa fronteira. Para um framework documental com utilitários locais, a combinação de teste de roteamento/bloqueio e conferência do contrato sustenta o AC-003 dentro desse alcance; não demonstra uma integração operacional que imponha automaticamente todo o ciclo.

### Autoridade e atualização dos achados

A SPEC atual continua `Approved`, revisão 2, e registra a resposta “aprovo” do mantenedor para implementação local das quatro etapas; a ADR-001 aceita revisão 2 remete ao mesmo registro. As referências e o escopo das quatro TASKs correspondem a esse plano, e o incremento documental da TASK-006-01 registra a autorização atual de completar a evidência e a cobertura conjunta. Não foi encontrada ampliação normativa ou comportamental no delta examinado. Assim, os vínculos atuais são compatíveis com a autorização registrada no repositório e com a tarefa humana transmitida a este revisor.

Essa conferência independente compara os documentos às autorizações registradas: **não certifica origem externa dos hashes, assinatura do mantenedor ou cópia imutável fornecida por outra autoridade**. O revisor não recebeu um registro externo de aprovação que fixe previamente os SHA-256 atuais das TASKs. Se a política do projeto exigir tal prova externa para decidir o Portão 3, o responsável deve fornecer o registro de atribuição/aprovação correspondente; ele não pode ser deduzido dos relatórios `pass`. Nenhuma fonte externa foi necessária para conferir a consistência documental autorizada nesta unidade.

| Achado original | Constatação atual | Disposição nesta revisão |
|---|---|---|
| REV-01 | Evidência da TASK-006-01 existe, foi examinada independentemente, corresponde aos testes/contratos e resolve a ausência estrutural; união dos quatro registros cobre todos os dez IDs. | **Fechado quanto à ausência documental e cobertura conjunta.** O fechamento não concede aceitação integral nem certificação externa dos digests. |
| REV-02 | QA03/QA04 passaram a vincular AC-009 ao parecer independente com seus limites; VR03/VR04 passaram e a matriz contém evidências 01–04 e este parecer. | **Fechado documentalmente.** Afirmações de pendência de REV-01 nos checkpoints anteriores permanecem históricas; este adendo registra o estado novo. |
| REV-03 | Logs anteriores continuam identificados como históricos e os deltas já foram executados independentemente. | Ressalva temporal preservada; nenhuma alegação nova de suíte global ou CI remoto. |

A matriz ainda registra ausência de commits com trailers de determinadas TASKs; esta unidade não criou commits e não fecha essas lacunas de entrega. O consolidado lido mantém `independent_delta_review: pending` e `global_gate_3: pending`, corretamente anteriores a este adendo; a atualização posterior desses derivados cabe ao executor e não foi presumida como realizada.

### Decisão do adendo

**A evidência nova e a cobertura conjunta estão suficientemente revisadas para encaminhamento à decisão dos demais controles do Portão 3.** A causa documental de No-go identificada em REV-01 foi resolvida; REV-02 também foi resolvido no alcance acima. Não há novo achado bloqueador no delta examinado. O parecer não inicia nem aprova Code Review global: o responsável pelo gate ainda precisa registrar sua decisão sobre os controles aplicáveis e a autoridade exigida para os vínculos. Continuam sem autorização release, merge, push ou produção.

Somente este adendo foi escrito pelo revisor nesta unidade; nenhum runtime, teste, QA, TASK, VR ou matriz foi editado. Sem retentativas, pesquisa externa ou subdelegação. Concluir checkpoint e encerrar esta unidade compete ao executor principal.
