# TASK-006-01 — Fundacao

| Campo | Valor |
|---|---|
| ID | TASK-006-01 |
| Status | In review |
| Responsável | Implementação local |
| Refs: | SPEC-006, AC-001, AC-002, AC-003, AC-008, ADR-001 |

## Escopo atribuído

Classificação, autonomia, modos, skill e núcleo normativo. Aprovação e limites conforme revisão 2 da SPEC.

## Verificação e checkpoint

Testar seleção dos três modos e elevação obrigatória. Base Git 2255789. Registrar resultado e próxima ação ao concluir a etapa.

Classificador, workflows e skill entregues. A suíte test_route_change verifica os modos, o bloqueio por risco e os caminhos staged/unstaged/untracked. A evidência do ticket e do plano é exercitada em test_verify_evidence. Próxima ação: verificar os vínculos no Portão 3.


## Unidade incremental — evidência da fundação e cobertura conjunta (2026-12-10)

Autorização humana atual: seguir a próxima ação, completar a evidência da TASK-006-01 e conferir cobertura conjunta da SPEC-006. Modo FULL; branch develop, base `6d01d74`, preservadas todas as alterações locais anteriores. Nenhum runtime ou teste modificado nesta unidade. Papel de implementação documental/autoverificação QA; não confundir com aprovação independente. Franquia indisponível: uma unidade, até 15 chamadas de ferramentas do executor, até duas retentativas justificadas, nenhuma pesquisa externa ou expansão de escopo. Modelo herdado do cliente. A autorização anterior permite um revisor dedicado, sem subdelegação, se necessária a revisão do delta.

O log `reviews/QA-006-03-quality.txt` comprova 11 testes aprovados, incluindo roteamento FAST/STANDARD/FULL, elevação obrigatória, bloqueio por autorização/escopo e vínculos de evidência. O relatório independente `reviews/REVIEW-006-adaptativa.md` registra reexecução focada de 18 testes. Antes de reutilizar os resultados, esta unidade comparou as cinco fontes com hashes medidos pelo revisor: correspondência integral. Sem alteração dessas fontes ou dependências locais relevantes, não repetir a suíte.

Evidência por atribuição: `reviews/QA-006-01-fundacao.md`. Relatório estrutural local: `reviews/VR-006-01-fundacao.json`. A classificação determina o rigor e bloqueia a autorização insuficiente; não coleta aprovação humana nem substitui controles do executor. O contrato FULL mantém Discovery, design, aprovação, QA e decisão de release. Não atribuir integração ou permissão não demonstrada.

A cobertura conjunta será verificada pela união dos critérios dos quatro registros, conferindo novamente cada vínculo com o verificador existente. Digests calculados localmente identificam a fotografia examinada; a autoridade e os demais controles do Portão 3 não são concedidos pela CLI. O parecer independente original é preservado como histórico, com REV-01 pendente até revisão do novo registro. Próxima ação após a unidade: conferir o delta e as autoridades para decidir a passagem ao Code Review global, sem release, merge ou push.


### Resultado da unidade

O adendo independente em `reviews/REVIEW-006-adaptativa.md` examinou a nova evidência, reproduziu os quatro resultados estruturais e confirmou cobertura de 10/10 critérios. REV-01 e REV-02 foram fechados documentalmente; REV-03 permanece como ressalva temporal dos logs. Os cinco hashes continuaram iguais e os testes não foram repetidos nesta unidade documental. O verificador documental encontrou zero achados e `git diff --check` passou. A matriz foi regenerada.

O consolidado `reviews/VR-006-consolidado.json` registra a revisão independente concluída para este delta. A autoridade foi confrontada com as aprovações da SPEC-006 revisão 2 e ADR-001 e atribuições locais; não existe certificação externa dos digests. Os demais controles do Portão 3 ainda dependem de decisão do responsável. As TASKs permanecem In review, sem Code Review global, aceitação integral ou release concedidos. Lacunas de commits/trailers exibidas na matriz permanecem reais. Próxima ação: decidir os controles restantes do Portão 3 e encaminhar ao Code Review global quando permitido; preparar os commits por atribuição em ação própria. Nenhum commit, push ou merge nesta unidade. Checkpoints renovados para a fotografia documental atual.
