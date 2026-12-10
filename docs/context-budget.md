# Contexto e governança de tokens

Comece em L0 (AGENTS, escopo e segurança) e L1 (PROJECT e índice da Knowledge Base). Expanda para L2 (módulo e dependências), L3 (critérios, decisões e standards), L4 (trechos de código e testes) e L5 (histórico, logs ou fonte externa) conforme a decisão exigir. Prefira busca por símbolo, referência ou caminho. Registre o motivo de uma expansão por risco. Reutilize trechos ainda válidos no contexto ativo. Preserve na compactação os critérios, restrições, decisões e gates pendentes.

| Fase | Deve carregar | Pode carregar por referência | Evitar |
|---|---|---|---|
| Discovery | Demanda, AGENTS, PROJECT, metadados de knowledge/INDEX.md | Módulo citado pelo registro ativo ou por risco documentado, pesquisa existente | Carregar toda a base ou tarefas futuras |
| Architecture | Limites, contratos afetados e ADR aplicável | Dependências indiretas, dados e segurança relacionados | Abrir todo o código para desenhar uma mudança local |
| Design e especificação | Intenção e critérios, design aplicável e registro do modo | Pesquisa de UX e padrões específicos da interação | Requerer design visual para demanda sem interface |
| Implementation | Registro autorizado do modo, item atribuído e limites de segurança | Função, chamadores, testes e padrões afetados | Ler novamente contexto válido ou todos os standards |
| QA | Critérios, resultado, evidências, Portão 3 e diff | Logs sanitizados e regressões da área | Inferir resultado apenas por resumo |
| Review | Autorização, diff, conclusão do verificador e riscos | Histórico do trecho e evidência adicional | Transferir conversas completas |

Use a [Knowledge Base](knowledge-base.md) e o mapa editorial do PROJECT para interpretar os módulos. O índice derivado abaixo serve para navegar e detectar mudança. Para confirmar comportamento, examine o código e os testes correspondentes.

## Índice incremental

Na árvore de trabalho do projeto, execute `python3 scripts/context.py index`. Na primeira execução ele grava `.sdd-local/index.json`. Nas seguintes compara o inventário Git e os metadados locais de arquivos regulares. Lê e calcula SHA-256 somente para entradas novas, modificadas ou cuja identidade deixou de ser confiável. A saída indica leituras de arquivos pelo indexador, reusos, caminhos alterados e módulos afetados. Com um manifesto válido, use por exemplo `index --module docs` para receber somente os caminhos desse módulo. Cada entrada registra a versão staged (modo e blob) e a versão na árvore (hash e permissão executável). Exclusões e untracked elegíveis entram na comparação. O primeiro componente do caminho identifica o módulo; arquivos de raiz pertencem a `.`.

A identidade de reúso combina dispositivo, inode, tamanho, modo, mtime e ctime em nanossegundos. Branch diferente, histórico incompatível e cache ilegível provocam reconstrução. Use `index --rebuild` também em volumes com timestamps pouco confiáveis ou após transportar arquivos entre máquinas. O indexador rejeita conflitos no index Git. A publicação do JSON é atômica. Execute com a árvore estável para garantir uma fotografia reproduzível.

A ferramenta registra caminhos e hashes de fontes textuais em extensões conhecidas. Ignora links simbólicos, repositórios aninhados/submódulos, arquivos ignorados não rastreados, nomes sensíveis conhecidos, caminhos ocultos e conteúdo com byte nulo. Revise nomes antes de compartilhar derivados, que podem conter metadados privados. Não fornece análise de imports de todas as linguagens. Ao mudar manifesto ou código potencialmente compartilhado, sinaliza todos os módulos para reavaliação conservadora. A atualização de hashes continua incremental. Dados fora do inventário, serviços, fontes externas e configurações ignoradas exigem verificação separada.

## Checkpoint e retomada

Registre no próprio ticket, item de plano ou TASK o identificador, objetivo, modo, estado, limites autorizados, alterações e decisões, critérios, evidências, bloqueios e próxima ação. Mantenha o texto sanitizado e referências reproduzíveis. Conteúdo de conversas, raciocínio privado, tokens de acesso e dados sensíveis ficam fora do registro. O utilitário grava apenas referências e impressões digitais associadas a esse relato. Exemplo para esta evolução:

```sh
python3 scripts/context.py checkpoint TASK-006-02 --record tasks/TASK-006-02-contexto.md --evidence tests/test_context_runtime.py --watch docs/context-budget.md
python3 scripts/context.py resume TASK-006-02
```

Repita `--watch` e `--evidence` para incluir outras entradas. A retomada compara branch, HEAD, index, árvore elegível, registro e evidências. Saída 0 permite reutilizar o estado confirmado; saída 1 identifica divergência e exige rever o delta antes de repetir o checkpoint; saída 2 indica entrada ou estado inválido. Confira resultados externos e repita gates dependentes do ambiente. Entre provedores, transfira apenas o registro sanitizado e a evidência autorizada. Se o checkpoint local faltar na nova máquina, confira as referências e restabeleça a base antes de confiar nela.

## Orçamento experimental

Eficiência computacional é requisito não funcional transversal aos três modos. Use agente único por padrão (Single-Agent First). Multi-Agent on Demand exige necessidade técnica demonstrada, fronteiras independentes e orçamento agregado; transfira somente pergunta, referências e delta relevante. Não inicie delegação recursiva por padrão. Preserve as revisões independentes obrigatórias. Escolha modelo e nível de raciocínio proporcionais à complexidade entre opções disponíveis; registre escolha, limitação do cliente ou motivo da escalada no registro ativo. O framework não seleciona modelos por API.

Antes da unidade, registre objetivo, limites de pesquisa, chamadas de ferramentas, retentativas e expansão no ticket, plano ou TASK existente. Orçamento não autoriza ampliar escopo. Execute operações mecânicas com scripts e atualize somente conhecimento impactado. Reutilize testes cuja evidência e dependências permaneçam válidas; repita os impactados. Uma retentativa precisa de causa e mudança de abordagem. Sem evidência nova, interrompa o ciclo e registre o bloqueio.

Se houver acesso programático à franquia, registre fonte, horário, unidade e saldo observado no registro ativo, sem consultar repetidamente o provedor. Sem acesso, conclua somente uma unidade delimitada por execução: implementar, validar, atualizar checkpoint e encerrar para controle manual. Não deduza franquia a partir do tamanho da janela de contexto nem de contadores de tokens da tarefa. Antes de iniciar outra unidade com franquia conhecida, confira trabalho restante e gates; saldo observado não garante capacidade futura.

| Modo | Contexto inicial | Acumulado por tarefa |
|---|---:|---:|
| FAST | 4.000 | 30.000 |
| STANDARD | 12.000 | 100.000 |
| FULL | 25.000 | 300.000 |

O executor ou operador coleta contadores acumulados de **todas** as sessões, ferramentas que usam modelo e agentes da tarefa. Registre a origem e a semântica do provedor. Para o avaliador, normalize entrada com cache incluído e saída com raciocínio incluído, quando observáveis. Informe os subconjuntos em separado. Mantenha contadores desconhecidos ausentes. Avalie consumos medidos e estimados separadamente, identificando cobertura parcial. Nunca use uma estimativa como faturamento.

```sh
python3 scripts/budget.py FAST --source estimated --context 3500 --input 20000 --output 4000
python3 scripts/budget.py STANDARD --source measured --input 9000 --output 2200 --cache 2600 --reasoning 400
python3 scripts/budget.py FULL --source unavailable
python3 scripts/budget.py FULL --source unavailable --tool-calls 8 --tool-calls-limit 10 --retries 0 --retries-limit 2
python3 scripts/budget.py FULL --source unavailable --quota-remaining 20 --quota-limit 100
```

Os dois últimos exemplos também são fixtures. Pares opcionais `--researches/--researches-limit`, `--tool-calls/--tool-calls-limit`, `--retries/--retries-limit` e `--scope-expansions/--scope-expansions-limit` recebem contadores acumulados e limites positivos. Em 80% de qualquer limite, o avaliador recomenda `checkpoint_and_review`. `--quota-remaining/--quota-limit` recebem saldo e capacidade na mesma unidade observada; em 20% ou menos de saldo, recomendam revisão. Sem esse par, `execution.max_units` vale 1; com ele, null indica que este fallback não se aplica, sem conceder autorização ilimitada. Contadores operacionais e franquia são independentes da origem dos tokens. Campos omitidos permanecem desconhecidos. O JSON continua com `enforced: false`: o utilitário avalia dados fornecidos, sem coletar franquia, interceptar chamadas, trocar modelo ou interromper processos. Esses controles efetivos dependem do executor.

Os números dos exemplos são fixtures. Use `--limit` e `--initial-limit` para valores experimentais locais. O utilitário informa se o contexto inicial excedeu o alvo e recomenda `checkpoint_and_review` a partir de 80% do acumulado. O executor avalia o trabalho restante e as releituras, persiste progresso, compacta preservando segurança e gates e registra motivo e novo limite de expansão. Em nova tentativa registre a falha e a mudança de abordagem. Suspenda ciclos que repetem a mesma operação sem evidência nova. Preserve um prefixo estável para caching quando disponível e agrupe dados dinâmicos ao final. O avaliador local calcula a recomendação a partir dos dados recebidos. Cobrança, coleta automática, compactação efetiva e imposição de teto dependem do executor.
