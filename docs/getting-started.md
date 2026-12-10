# Primeiros passos e migração

1. Consulte [AGENTS.md](../AGENTS.md). Em projeto novo, comece pelo problema, Research, Discovery e Design Doc. Em projeto existente, use o [bootstrap](bootstrapping.md) e registre fatos, módulos, comandos, riscos e autoridades no PROJECT.md.
2. Preserve as regras locais e registre a escolha entre o workflow vigente e a [seleção adaptativa](workflows.md). Defina quem aprova cada operação e os limites da [política de autonomia](governance.md). A primeira mudança já precisa de critérios e autorização.
3. Abra a [skill](../skills/universal-sdd/SKILL.md) ou siga suas referências manualmente. Pratique com uma correção reversível. Registre a revisão do ticket, o plano, os caminhos e o teste de regressão.
4. Execute as ferramentas da stack e confira o [Portão 3](../workflows/verification.md). Registre evidência, revisão e autorização própria de distribuição.

## Adoção em projeto existente

Mantenha PROJECT.md monolítico e os caminhos, SPECs, TASKs, reviews e trailers anteriores. Registre o commit de referência e valide a matriz com `python3 scripts/generate_traceability.py`. Termine trabalhos em curso sob a autorização original. Pilote os modos em demandas novas e compare evidências, revisões e gates antes de ampliar a política. Para voltar, retire a adesão adaptativa no projeto, use o workflow de funcionalidade para novas demandas e preserve tickets, critérios e entregas já registrados.

## Ferramentas locais

O protocolo pode ser seguido em Markdown. Para as automações deste repositório use Python 3.10 ou superior, Git e PyYAML para os contratos YAML. A partir da raiz, rode `python3 -m unittest discover -s tests` e `python3 scripts/check_repository.py`. A configuração de CI executa esses comandos em pull requests. A proteção de branch e a exigência do check são configuradas pelo mantenedor no serviço Git.
