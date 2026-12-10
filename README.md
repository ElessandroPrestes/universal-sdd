# Universal SDD

Universal SDD é um framework universal open source de engenharia de software orientada por especificações e agentes de IA, com workflows adaptativos, governança, gerenciamento inteligente de contexto, eficiência no consumo de tokens, execução autônoma controlada e qualidade verificável.

Spec-Driven, Agentic-First, Context-Aware, Token-Efficient, Resource-Aware e Quality-Gated: Adaptive Agentic Engineering com rigor proporcional ao risco e uso de recursos explícito.

**Pré-1.0 · desenvolvimento ativo · licença MIT.** O protocolo funciona em Markdown e pode ser adotado em qualquer linguagem, arquitetura ou ferramenta de IA.

Pré-release experimental **v0.1.0-alpha.1** · [GitHub Releases](https://github.com/ElessandroPrestes/universal-sdd/releases) · distribuição condicionada aos quality gates aprovados. [Prontidão e decisão de distribuição](reviews/RELEASE-006-readiness.md).

## Da demanda à entrega

Na assistência de IA, o desenvolvedor costuma escolher o contexto e conduzir cada operação. No Universal SDD, o agente recebe um resultado verificável, limites e autoridade para executar um plano. O desenvolvedor decide mudanças de escopo, riscos e aprovações. Um bug localizado pode caber em um ticket. Repetir a mesma informação em SPEC, TASK e conversas consome contexto e torna divergências mais difíceis de perceber.

```mermaid
flowchart LR
    T[Ticket / Research] --> R[Classificação de risco] --> C[Contexto seletivo]
    C --> P[Plan] --> B[Build] --> V[Verify] --> Q[Review]
    Q --> L[Release autorizado] --> O[Observe] --> I[Atualização incremental]
    I -.-> C
```

Context Engineering e Token Governance se aplicam ao longo do fluxo. A especificação autoriza o comportamento, PROJECT.md registra o estado conhecido e a evidência demonstra a entrega. O risco define a autonomia. O projeto mantém seus gates de qualidade, segurança, privacidade e acessibilidade.

| Quando usar | Exemplo | O que autoriza a implementação |
|---|---|---|
| FAST | Corrigir ordenação em uma lista | Ticket revisado com limites, critérios, plano e autorização aplicável |
| STANDARD | Acrescentar endpoint com contrato compatível | SPEC aprovada com itens de plano atribuídos e verificação independente |
| FULL | Migrar dados sensíveis ou mudar autorização | Research, Discovery, Design Doc, SPEC com aprovação humana, TASKs, QA e revisão independente |

Uma mudança de risco durante a execução pode suspender a operação e exigir nova autorização. [Seleção de workflow](docs/workflows.md) · [Governança](docs/governance.md)

## Primeiros passos

1. Registre módulos, comandos e responsáveis em [PROJECT.md](PROJECT.md). Adotantes existentes podem manter o fluxo e os artefatos antigos. [Guia de adoção e migração](docs/getting-started.md)
2. Peça ao agente, por exemplo, “classifique este bug, confira a autorização do ticket e prepare o teste que reproduz a falha”. A [Universal SDD Skill](skills/universal-sdd/SKILL.md) usa progressive disclosure para abrir apenas a referência da decisão atual. [Contrato comum](AGENTS.md)
3. Execute os testes e confira o vínculo entre cada critério e sua evidência. O hook opcional valida trailers de commit. As verificações de CI e a revisão sustentam a decisão do PR. [Quality gates](standards/quality-gates.md) · [QA-Verifier](workflows/verification.md)

## Contexto, custo e operação

Eficiência computacional é requisito não funcional: agente único por padrão, delegação por necessidade técnica demonstrada e modelo/raciocínio proporcionais à complexidade. O registro de trabalho existente reúne limites de pesquisa, ferramentas, retentativas e expansão. Sem acesso programático à franquia, cada execução conclui somente uma unidade verificável e salva checkpoint para controle manual do consumo. A revisão independente continua obrigatória quando exigida pelo modo.

- **Contexto incremental.** O índice Git auxilia a localizar alterações. Um checkpoint vincula o progresso ao estado dos arquivos e permite retomada entre sessões. Confira código e testes antes de reutilizar uma conclusão afetada. [Orçamento e ferramentas de contexto](docs/context-budget.md)
- **Tokens.** Os orçamentos experimentais distinguem consumo observado, estimativa e dado indisponível. O executor avalia o restante e preserva progresso ao chegar a 80%. A coleta e a imposição de limites dependem das capacidades do executor. [Métricas e avaliação](docs/metrics.md)
- **Recursos.** `scripts/budget.py` avalia contadores operacionais e saldo de franquia fornecidos pelo executor, além de tokens. Recomenda checkpoint perto dos limites e uma unidade quando a franquia é desconhecida. A seleção de modelo, a delegação, a coleta e a interrupção efetiva são responsabilidades do executor; não há integração automática com franquias de provedores.
- **Pós-release.** O plano prevê janela, baseline, regressões e escalonamento. A coleta contínua e as permissões de produção pertencem à integração do adotante. [Contrato operacional](workflows/post-release.md)

## Estrutura e maturidade

| Estado | Onde encontrar |
|---|---|
| Implementado no repositório | Contrato em AGENTS.md, skill em skills/, workflows e papéis em workflows/ e agents/, padrões em standards/, índices e guias em knowledge/ e docs/, utilitários em scripts/ e testes em tests/ |
| Registros e adoção | specs/, tasks/, reviews/ e adr/ preservam a cadeia de decisão. templates/ e profiles/ apoiam a adaptação |
| Experimental | Calibração dos orçamentos, classificação por dimensões declaradas e avaliação comparativa por entrega aceita |
| Planejado ou dependente do adotante | Perfis por stack, integrações com provedores, PR automático e telemetria contínua |

Codex, Claude, Gemini e Copilot podem receber o mesmo contrato como texto. Os adaptadores são referências documentais. Descoberta automática da skill, cache, medição de tokens e execução remota dependem do cliente. [Arquitetura](docs/architecture.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md)

## Projeto

Criado por **Elessandro Prestes Macedo**, Software Engineer. [Contribuição](CONTRIBUTING.md) · [Licença MIT](LICENSE)
