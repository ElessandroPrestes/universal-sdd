# Universal SDD v0.1.0-alpha.1 — experimental

Primeira pré-release experimental do Universal SDD. O núcleo continua em Markdown, com ferramentas opcionais em Python e Git e adoção optativa dos modos adaptativos. Esta versão é destinada à avaliação do protocolo e das ferramentas; a fundação estável 1.0 continua futura.

## O que está disponível

- **Adaptive Agentic Engineering:** contratos de responsabilidade, classificação de risco e autoridade explícita conduzem o trabalho da demanda à evidência. Classificar risco não concede permissão nem substitui aprovação.
- **Workflows FAST, STANDARD e FULL:** FAST usa ticket autorizado; STANDARD consolida SPEC e plano atribuído; FULL preserva Discovery/design, SPEC aprovada, TASKs, QA e revisão independente. A Universal SDD Skill organiza seleção de modo e carregamento seletivo. O fluxo legado continua disponível.
- **Context Engineering:** níveis L0–L5 e pacotes por fase orientam contexto progressivo. O índice local compara Git e metadados, recalcula conteúdo impactado e identifica módulos afetados de forma conservadora.
- **Token Governance e Resource-Aware Execution:** o avaliador local distingue uso medido, estimado e indisponível, recebe contadores operacionais e franquia informados e recomenda checkpoint próximo dos limites. Sem franquia observável, o protocolo limita a execução a uma unidade verificável. Modelo e raciocínio proporcionais são política do executor.
- **Single-Agent First e Multi-Agent on Demand:** agente único por padrão; delegação exige necessidade técnica, limites e orçamento conjunto. Compartilhamento seletivo reduz duplicação de contexto; revisão independente obrigatória permanece preservada.
- **Automação determinística:** scripts de classificação/escopo, índice e retomada, orçamento, verificação estruturada de evidências, métricas, links e padrões comuns de credenciais; matriz de rastreabilidade, hook opcional de trailers e workflow de qualidade no GitHub Actions.
- **Continuidade incremental e checkpoints:** registros sanitizados vinculam objetivo, atribuição, critérios e evidências à fotografia do Git. A retomada detecta divergências antes de reutilizar conclusões; o protocolo conserva gates e decisões pendentes.
- **Correção de rastreabilidade:** o verificador FULL agora rejeita referências SPEC/AC malformadas sem truncar IDs ou inferir vínculos de nomes de arquivos, preservando referências canônicas e SPECs emendadas.

## Qualidade e compatibilidade

A entrega tem dez critérios cobertos nas quatro atribuições, revisão independente de consistência e Code Review aprovado. A suíte integral local tem 36 testes aprovados; os nove testes impactados pela correção também foram executados independentemente. O CI do SHA final deve concluir com sucesso antes da distribuição; a publicação referencia o SHA e a execução correspondentes.

As fixtures validam migração optativa e retorno ao fluxo legado, sem conversão obrigatória dos registros históricos. Os contratos textuais e adaptadores podem ser utilizados por diferentes provedores; integrações automáticas dependem do cliente.

## Limitações conhecidas da alpha

- Orçamentos e calibração de risco são experimentais. Não há métrica demonstrada de economia de tokens, custo ou eficácia em adoções representativas.
- O avaliador retorna `enforced: false`: não coleta automaticamente franquia, não seleciona modelos por API, não compacta contexto do provedor e não intercepta nem interrompe processos. Esses controles efetivos pertencem ao executor.
- A classificação depende das dimensões declaradas. A verificação de evidências confere estrutura, vínculos e presença de artefatos, sem executar ou provar o comportamento apresentado; QA e revisão humana/independente continuam necessários.
- O índice é derivado de fontes elegíveis do Git; caminhos ocultos, dados sensíveis, binários e fontes externas têm exclusões ou verificação própria. Não há análise semântica completa de dependências para todas as linguagens.
- O checker detecta links locais e padrões comuns de credenciais; não certifica ausência universal de segredos nem substitui auditoria de segurança.
- Observabilidade pós-release é contrato operacional com simulação reproduzível. Coleta contínua, incidentes externos, deployment e rollback automáticos dependem do adotante e de autorização própria.
- As validações existentes cobrem os ambientes locais/CI registrados; não constituem matriz completa de sistemas operacionais, versões de Python, clientes ou stacks. Perfis por stack, bootstrap, RAG e integração de faturamento não são entregues como automação.

As fontes normativas e o changelog acompanham esta tag. Relatos de adoção e regressões devem preservar evidências sanitizadas e informar a versão experimental utilizada.
