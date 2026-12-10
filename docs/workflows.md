# Seleção do workflow

A adesão ao modo adaptativo é registrada em PROJECT.md. Sem essa escolha, conserve o workflow ativo do projeto. Para cada demanda, registre tipos de mudança e a maior exposição em cada dimensão. A classificação pode elevar o rigor durante a execução.

| Dimensão | Baixo | Moderado | Alto |
|---|---|---|---|
| Impacto | Local | Regra de negócio | Serviço crítico ou novo produto |
| Complexidade | Mudança isolada | Vários componentes conhecidos | Migração complexa ou arquitetura nova |
| Reversibilidade | Revertida pelo diff | Recuperação coordenada | Destrutiva ou irreversível |
| Segurança | Controles preservados | Superfície de integração | Autenticação ou autorização |
| Contratos | Inalterados | Novo endpoint compatível | Quebra pública |
| Dados | Sem mudança sensível | Formato compatível | Dados sensíveis ou pagamentos |
| Dependências | Inalteradas | Nova dependência conhecida | Dependência crítica |
| Abrangência | Um módulo | Múltiplos módulos | Infraestrutura crítica |
| Incerteza | Requisitos definidos | Detalhe reversível pendente | Dúvida material ou exposição desconhecida |

Prevalece o maior risco entre dimensões e tipos de mudança. Funcionalidade, endpoint, integração e regra de negócio começam em STANDARD. Produto novo, arquitetura, migração complexa, autenticação/autorização, pagamentos, dados sensíveis, infraestrutura crítica e operações destrutivas exigem FULL. Uma etiqueta no ticket não substitui a avaliação.

| Modo | Registro autorizado e percurso |
|---|---|
| [FAST](../workflows/fast.md) | Ticket verificável, plano curto, execução e evidência |
| [STANDARD](../workflows/standard.md) | Research, SPEC com plano atribuído, execução e verificação independente |
| [FULL](../workflows/full.md) | Discovery e design técnico, aprovação humana, SPEC/TASK, QA, revisão, release e observação |

## Verificação local

O classificador recebe um arquivo JSON com tipos e nove dimensões explícitas. Exemplo de correção localizada:

```json
{"kinds":["local-fix"],"axes":{"impact":"low","complexity":"low","reversibility":"low","security":"low","contracts":"low","data":"low","dependencies":"low","breadth":"low","uncertainty":"low"},"paths":["src/ordenacao.py"]}
```

Use `python3 scripts/route_change.py avaliacao.json` para calcular o modo. Níveis aceitos são low, moderate, high e unknown. Os tipos enumerados ficam em KINDS no script. Para verificar um diff a partir do commit aprovado, execute na raiz Git:

```sh
python3 scripts/route_change.py avaliacao.json --scope-base "$BASE_APROVADA" --authorized-mode FAST
```

Fixe a avaliação e a base em uma revisão autorizada fora do controle do executor. O comando compara caminhos exatos com arquivos commitados desde a base, staged, unstaged e untracked não ignorados. Achados produzem saída diferente de zero. Para permissões, operações externas e mudanças semânticas dentro de um caminho permitido, a autoridade do projeto confere o conteúdo e aplica os controles do executor. Registre a reclassificação e encaminhe expansão de escopo ao aprovador.
