# ADR-001 — Execução adaptativa sobre o núcleo do Universal SDD

| Campo | Valor |
|---|---|
| Status | Accepted |
| Revisão e data | 2, 2026-12-10 |
| Responsável pelo desenho | Arquitetura |
| Refs: | [SPEC-006](../specs/SPEC-006-evolucao-adaptativa.md) |

## Contexto e alternativas

O fluxo existente atende mudanças com várias aprovações. Aplicar o mesmo conjunto de arquivos a correções locais exige reconstruir vínculos mesmo quando o ticket já define a mudança. Criar um orquestrador com banco e serviços próprios aumentaria custo de adoção e introduziria uma segunda autoridade sobre o estado do projeto. A alternativa proposta acrescenta roteamento e ferramentas locais ao protocolo atual, com adoção gradual.

## Decisão

- AGENTS mantém as regras comuns. A skill seleciona workflow, contexto, papel e evidência mínima. Usar diretório universal-sdd, SKILL.md com name e description e referências condicionais segundo a [especificação Agent Skills](https://agentskills.io/specification). Comprovar cada integração anunciada.
- FAST liga ticket autorizado, plano, código, testes e PR. STANDARD consolida plano na SPEC e verifica a entrega de forma independente. FULL preserva Discovery, Design Doc, ADR aplicável, SPEC e TASK, QA e decisão humana. Reclassificar antes da próxima operação afetada quando o risco subir. Na dúvida material, usar o modo mais rigoroso aplicável.
- Separar autorização da ação e classificação de risco. Autonomia prévia delimita operações, escopo e critérios no projeto. Uma classificação produzida pelo agente jamais concede acesso a dados, deploy ou alteração de escopo.
- No FAST, a evidência e a revisão referenciam o identificador estável do ticket autorizado, sua revisão e o ID do critério. No STANDARD consolidado, referenciam a revisão da SPEC, o item de plano atribuído e o critério. A matriz resolve esses vínculos explícitos no registro local ou em uma cópia local identificada do ticket. O QA-Verifier bloqueia o Portão 3 se a origem estiver indisponível, se o vínculo for ambíguo ou se faltar evidência. Manter o contrato SPEC/TASK para trabalhos com TASK separada.
- Usar Git e utilitários locais portáveis para um índice derivado por módulo. Registrar revisão, branch, estado do index e da árvore e identificadores de conteúdo. Alterar apenas entradas impactadas e dependentes conhecidos. Em caso de histórico incompatível, dependências desconhecidas ou manifesto inválido, reconstruir a parte cujo resultado não seja confiável. Publicar o manifesto completo de forma atômica.
- Preservar limites de segurança durante indexação e retomada. Ignorar arquivos sensíveis, binários e caminhos fora do projeto. Guardar referências e resultados sanitizados. Conferir o checkpoint contra arquivos e Git antes da reutilização. Consultar código e testes quando o comportamento estiver em questão.
- Aplicar orçamentos experimentais de contexto inicial/total de 4.000/30.000 em FAST, 12.000/100.000 em STANDARD e 25.000/300.000 em FULL. A 80%, avaliar saldo de trabalho, reduzir releituras e tentativas repetidas, salvar checkpoint, compactar e justificar expansão. Medir por provedor quando disponível. Registrar estimativas e dados ausentes separadamente. Prefixos estáveis podem aproveitar caching em executores compatíveis.
- O contrato de observação registra janela, baseline, sinais (erros, latência, disponibilidade, regressões e domínio), origem, limiares e responsável por incidente e escalonamento. A coleta depende de integração do adotante. Ação em produção requer autorização própria.

## Consequências e migração

O uso documental continua disponível. Manter caminhos e trailers preexistentes e usar a matriz para conferir vínculos. Introduzir os modos por adesão do projeto. Revisar gastos por entrega aceita e regressões antes de ampliar autonomia. Em caso de classificação indevida, suspender a política afetada, preservar o histórico e voltar ao workflow de funcionalidade. Índices derivados admitem reconstrução local. A reversão de uma entrega em produção continua sob o processo do adotante.

## Validação

A SPEC reúne os testes de aceitação e os quatro incrementos. Revisão 2 aceita pelo mantenedor solicitante em 2026-12-10, conforme registro na SPEC-006.
