# Universal SDD Framework (USF)

Rascunho de desenvolvimento pré-1.0. O Universal SDD permite que pessoas e agentes executem mudanças em qualquer stack sob uma especificação verificável e uma autoridade identificável.

## Fontes de verdade

A especificação aprovada define o comportamento autorizado. No FAST, ela pode estar no próprio ticket. PROJECT.md descreve o estado conhecido e aponta módulos, contratos, stack, padrões e estratégia de testes. O código e as evidências reproduzíveis demonstram o comportamento entregue. Resolva divergências como defeito, mudança de escopo ou dívida documental. Registre decisões arquiteturais em ADRs e preserve as revisões aprovadas.

## Execução e autoridade

[AGENTS.md](AGENTS.md) contém o contrato universal. Os adaptadores e a [skill](skills/universal-sdd/SKILL.md) encaminham o executor ao mesmo contrato. A autoridade humana define escopo, política de autonomia e permissões no projeto. O [workflow selecionado pelo risco](docs/workflows.md) determina o registro mínimo e as aprovações. Os [contratos de papéis](docs/agents.md) definem responsabilidades, limites e independência.

Humanos aprovam decisões de negócio e experiência do usuário. Mudanças de interface exigem design e evidências de acessibilidade conforme impacto. Alterações de superfície de ataque exigem revisão de segurança. Mantenha exceções com responsável, mitigação e expiração conforme a [governança](docs/governance.md).

## Contexto e continuidade

Use o [bootstrap](docs/bootstrapping.md) para identificar arquitetura, dependências, operação, restrições e responsáveis. Consulte o [índice de conhecimento](knowledge/INDEX.md) por domínio e preserve os limites do [pacote de contexto](docs/context-budget.md). Um checkpoint vincula o progresso à revisão e às evidências verificáveis. O estado derivado pode ser reconstruído. Cada perfil pode reforçar controles e definir comandos da stack adotada.

## Entrega verificável

O plano vincula cada critério à atribuição e à evidência segundo o [contrato de rastreabilidade](docs/ids-and-traceability.md). Adotantes podem mapear os templates para seu tracker mantendo os campos e vínculos exigidos. Verifique os [quality gates](standards/quality-gates.md) e encaminhe o resultado para revisão com independência adequada. Registre a decisão de release, acompanhe os sinais definidos no [plano de observação](workflows/post-release.md) e atualize o estado do projeto após a aceitação.
