# TASK-006-02 — Contexto

| Campo | Valor |
|---|---|
| ID | TASK-006-02 |
| Status | In review |
| Responsável | Implementação local |
| Refs: | SPEC-006, AC-004, AC-005, AC-006, AC-007, ADR-001 |

## Escopo atribuído

Índice local, continuidade e orçamento. Aprovação e limites conforme revisão 2 da SPEC.

## Verificação e checkpoint

Modo FULL. Base `2255789`. O índice deriva caminhos e fingerprints do Git e da árvore local. A retomada confere o registro e as evidências antes de reutilizar progresso. O avaliador local emite uma ação a partir de contadores com origem explícita.

Em 2026-12-10, `python3 -B -m unittest discover -s tests -p 'test_context*.py'` executou nove testes com sucesso. Em uma fixture de quatro arquivos, a segunda indexação reaproveitou as quatro entradas com zero leitura de conteúdo pelo indexador. AC-004 e AC-005 comparam atualização e reconstrução após mudanças locais, reescrita de histórico, branch, dependência e corrupção de manifesto. AC-006 detecta alteração de evidência na retomada. AC-007 verifica 23.999 e 24.000 tokens acumulados no FAST, fontes medidas, estimadas e ausentes e limites configuráveis. Valores da fixture servem apenas ao teste.

Próxima ação: revisão independente na etapa de QA. Fontes externas e exclusões do inventário exigem verificação própria. A execução das políticas de compactação e expansão pertence ao executor. Exemplos de checkpoint e retomada constam em [governança de contexto](../docs/context-budget.md).

## Unidade incremental — eficiência computacional (2026-12-10)

Autorização: instrução humana atual de continuidade com eficiência, preservando SPEC-006 e suas quatro etapas. Modo FULL; papel Implementation, com autoverificação local, mantendo QA-Verifier e revisão independente pendentes. Nenhum subagente iniciado. Modelo e raciocínio herdados do cliente, sem controle programático de seleção nesta sessão. Franquia e tokens consumidos indisponíveis; executar somente esta unidade.

Objetivo delimitado: estender o avaliador existente para contadores operacionais e franquia informados; alinhar skill, README e norma de contexto. Sem integração com provedores ou imposição automática de teto. Limites desta unidade: zero pesquisa externa, até 20 chamadas de ferramentas, até duas retentativas justificadas de validação e zero expansões de escopo. Operações mecânicas ficam nos scripts existentes. Preservar evidências anteriores sem repetir testes alheios ao delta.

Retomada: checkpoint local anterior sinalizou árvore divergente, com branch, HEAD e referências acompanhadas preservados (`changed_references: []`). A leitura dirigida dos registros e do delta de contexto delimitou esta unidade; não foi reiniciado Research. A suíte anterior de 26 testes permanece como evidência histórica, sem alegação de nova execução integral.

Implementação: `scripts/budget.py` mantém opções e ações anteriores e acrescenta pares opcionais de consumo/limite, revisão em 80% e franquia em 20% ou menos. Sem franquia informada, limita a recomendação a uma unidade; `enforced: false` explicita os limites do utilitário. Testes novos verificam fronteiras, dados ausentes e rejeição de entradas inválidas. A política da skill cobre agente único, delegação justificada, modelo proporcional, atualização incremental e retomada; seu cumprimento depende do executor.

Validação: 13 testes impactados passaram em 6,955 segundos, sem retentativas; log em [QA-006-02-efficiency.txt](../reviews/QA-006-02-efficiency.txt). Reprodução: `python3 -B -m unittest discover -s tests -p 'test_context*.py'` (nove testes) e `python3 -B -m unittest discover -s tests -p 'test_budget_execution.py'` (quatro). A execução registrada combinou os dois conjuntos com `unittest.TestLoader` e `TestSuite`. `python3 -B scripts/check_repository.py` reportou zero achados; `git diff --check` passou. O contrato comum AGENTS também passa a apontar para os limites transversais. Não há métricas reais de economia de tokens ou integração de quota demonstradas.

Próxima ação: retomar via `python3 -B scripts/context.py resume TASK-006-02` e tratar apenas o delta sinalizado. A próxima unidade deve completar a evidência estruturada por critério da SPEC-006 para o QA-Verifier, reutilizando os testes válidos; revisão independente da entrega arquitetural continua pendente. A primeira gravação recusou o log `.log`, extensão fora do inventário; a evidência foi renomeada para `.txt`, sem mudar o indexador, antes da nova tentativa. O checkpoint local inclui TASK, testes, log e documentos alterados por esta unidade. Nenhuma publicação, push, merge ou release foi executada. Encerrar após esta unidade por franquia indisponível.


## Unidade incremental — evidência estruturada na develop (2026-12-10)

Autorização atual do mantenedor: commit e push na main, atualização da develop e continuidade nela. Base desta unidade: `2b4b698`, branch develop. O commit acumulado foi validado por 32 testes aprovados, verificador documental sem achados e `git diff --check`. A atualização das branches ocorreu por fast-forward. O checkpoint anterior deve ser renovado por mudança esperada de branch e HEAD.

Modo FULL; transição de Implementation para QA local documental, sem atribuir independência à autoverificação. Uma unidade delimitada por franquia indisponível: registrar os quatro critérios atribuídos, executar o verificador estrutural e preservar os gaps de cobertura. Limites: nenhuma pesquisa externa, nenhum subagente, até 20 chamadas de ferramentas nesta unidade, até duas retentativas justificadas e nenhuma expansão de escopo. Reutilizar o log dos 13 testes de contexto/orçamento, cujas fontes não mudaram; nenhuma alteração de runtime nesta unidade.

Evidência: `reviews/QA-006-02-contexto.md`; resultado local: `reviews/VR-006-02-contexto.json`. AC-004 a AC-006 têm cobertura automatizada registrada. AC-007 tem cobertura parcial de contadores, limiares e fontes; não foi demonstrada a sequência automatizada de compactação e pedido de expansão preservando gates. A evidência registra falha de cobertura desse critério, sem afirmar defeito nas verificações aprovadas. O Portão 3 permanece bloqueado. Digests locais descrevem a revisão examinada; não substituem a validação independente da autoridade.

Próxima ação: implementar uma fixture de continuidade que exercite a sequência restante de AC-007 no registro/checkpoint existente, sem inventar integração de compactação do provedor; executar os testes impactados, atualizar esta evidência e solicitar a revisão independente aplicável. As TASKs 006-01, 006-03 e 006-04 mantêm suas próprias pendências. Atualizar checkpoint e encerrar esta unidade.


## Unidade incremental — continuidade do AC-007 (2026-12-10)

Autorização humana atual: “continue, aprovado”. Mantidos FULL, branch develop e escopo da TASK-006-02. Unidade: completar a fixture de continuidade e atualizar evidência, sem mudar runtime. Franquia indisponível; agente único, modelo herdado do cliente, zero pesquisa externa ou expansão de escopo, limite de 15 chamadas de ferramentas e duas retentativas justificadas. Papel Implementation seguido de autoverificação QA; nenhuma aprovação independente produzida pelo executor.

`test_budget_checkpoint_compacted_record_and_expansion_preserve_gates` simula o executor compactando o contexto no registro TASK existente, salva checkpoint, descarta o estado transitório e retoma em outro processo. Exercita fontes medidas, estimadas e indisponíveis, pedido de expansão com justificativa, preservação de contadores inclusivos, restrições, critérios, evidências e gates. Alterar o limite do avaliador não altera nem aprova o registro. Remover gates após o checkpoint invalida a retomada. A fixture não implementa compactação via API de provedor nem concede autorização de expansão.

Validação: `python3 -B -m unittest discover -s tests -p 'test_context_runtime.py' -v` passou sete testes em 7,070 segundos, sem retentativas. Log: `reviews/QA-006-02-continuity.txt`. Testes de outros módulos permanecem na evidência anterior; o runtime não mudou. Evidência e relatório estrutural da atribuição foram atualizados para os quatro critérios. O resultado da CLI é comparação estrutural local, sem certificação independente de digests ou liberação dos demais controles do Portão 3.

Próxima ação: revisão independente da cobertura e dos digests da TASK-006-02, e preparação da evidência das demais atribuições da SPEC-006. Atualizar checkpoint com teste, registro e evidência atuais e encerrar após esta unidade. Nenhum push, merge ou release nesta unidade.
