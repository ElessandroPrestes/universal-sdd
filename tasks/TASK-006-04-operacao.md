# TASK-006-04 — Operacao

| Campo | Valor |
|---|---|
| ID | TASK-006-04 |
| Status | In review |
| Responsável | Implementação local |
| Refs: | SPEC-006, AC-009, AC-010, ADR-001 |

## Escopo atribuído

Apresentação pública, migração, métricas e observação. Aprovação e limites conforme revisão 2 da SPEC.

## Verificação e checkpoint

Conferir links, exemplos, consistência e revisar diff independentemente. Base Git 2255789. Registrar resultado e próxima ação ao concluir a etapa.

README, guias, roadmap, changelog, contrato de observação e avaliação por coorte preparados. Reproduzir a migração em tests/test_verify_evidence.py e a avaliação em tests/test_repository_quality.py. Próxima ação: revisar evidências, limitações operacionais e preparar avaliação humana.

## Unidade incremental — operação e revisão independente (2026-12-10)

Autorização humana atual: próxima ação aprovada e delegação expressa a um agente revisor dedicado, sem subdelegação. Modo FULL; branch develop; base `6d01d74` com unidade local da TASK-006-03 preservada. Unidade delimitada: consolidar evidência de operação e executar a revisão QA independente exigida por AC-009. Franquia indisponível; encerrar após esta unidade. Limites: nenhuma pesquisa externa, até 15 chamadas de ferramentas do executor e 20 do revisor, até duas retentativas justificadas, nenhuma expansão de escopo ou produção. Modelo herdado do cliente; sem seleção programática. Necessidade da delegação: o produtor não pode conceder revisão independente ao próprio artefato. Pacote do revisor limitado à SPEC, contratos, diff e evidências; sem subdelegação ou conversa completa.

O executor atua em implementação documental/autoverificação; o agente dedicado atua somente em QA independente, sem alterar implementação. Não é aprovação de Code Review global enquanto o Portão 3 estiver bloqueado. O contrato pós-release foi exercitado em fixture local: baseline de 4/1000, limiar de 1%, mínimo de 1000 requisições e janela de 30 minutos. A amostra de 20/1000 produz 2%, registra regressão e encaminhamento simulado ao plantão fictício; amostra de 10 requisições permanece inconclusiva. Artefato: `reviews/QA-006-04-observacao.json`. Nenhum incidente foi enviado a sistemas externos, nenhum deploy ou rollback foi executado.

Reutilizar o log de 11 testes `reviews/QA-006-03-quality.txt` para migração e métricas, cujas fontes permanecem inalteradas. Fontes, claims e links de README/roadmap/métricas/observação foram lidos seletivamente. A evidência distingue contrato documental de coleta automática e fixtures de resultados reais de economia.

Próxima ação: incorporar o relatório QA independente aos critérios e registrar achados sem conceder aprovação antecipada; finalizar evidência, atualizar matriz e checkpoint. A TASK permanece In review até resolver os gates aplicáveis. Nenhum commit, push, merge ou release foi solicitado para esta unidade.


### Consolidação após parecer independente

O revisor dedicado concluiu `reviews/REVIEW-006-adaptativa.md`: Approved with remarks exclusivamente para QA independente de consistência do AC-009. Executou 18 testes focados com sucesso em 16,029 segundos, checker com zero achados e conferência do diff/matriz. Os logs anteriores de 26/32 testes continuam históricos; não representam nova suíte global nem CI remoto. Nenhum runtime, teste ou contrato relevante mudou durante a revisão; esta consolidação altera somente registros e derivados.

AC-009 passa a referenciar o relatório independente. A ressalva REV-02 é tratada na consolidação das evidências, relatórios e matriz; o relatório do revisor é preservado sem edição. REV-01 permanece: falta a evidência estruturada da TASK-006-01 para cobertura conjunta. Nenhuma exceção ou aceitação global concedida. A TASK permanece In review; Code Review global e release não foram liberados.

Na unidade de operação, o limite do executor foi revisto de 15 para 25 chamadas para aguardar o parecer e consolidar os vínculos, sem ampliar escopo, pesquisa ou retentativas. O revisor permaneceu no limite próprio de 20 chamadas. Próxima ação: completar a evidência atribuída da TASK-006-01, conferir cobertura conjunta e autoridade das revisões e só então avaliar os demais controles do Portão 3.
