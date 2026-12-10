# Preparação de entrega — SPEC-006

| Campo | Valor |
|---|---|
| ID | RELEASE-006 |
| Status | No-go para distribuição; candidato validado localmente |
| Refs: | SPEC-006, TASK-006-04 |
| Candidato | `ed70f6d7247f5da534280fc75414c507be082507` na develop; código validado, com registros locais posteriores ainda sem commit |
| Data | 2026-12-10 |
| Tipo e versão proposta | Pré-release experimental `v0.1.0-alpha.1` |
| Canal e janela | GitHub Releases, após aprovação dos quality gates |
| Papel do executor | Release Agent, preparação local |
| Autoridade de publicação | Mantenedor; decisão de release não concedida |
| Plano base | [Template de release](../templates/release-plan.md) |

## Escopo e metadados

Preparar entrega do Universal SDD pré-1.0 já implementado e revisado: workflows FAST/STANDARD/FULL, skill, contexto incremental, orçamento, automações e governança. Não é publicação de pacote, site ou serviço. Diretrizes humanas atuais: pré-release experimental, canal GitHub Releases, janela após aprovação dos quality gates. Versão recomendada: v0.1.0-alpha.1, sem promoção para 1.0. A confirmação da versão, do operador e da publicação permanece com o mantenedor; não foi emitida autorização para atos Git ou GitHub de escrita. Ambiente desta unidade: checkout local; nenhuma implantação, produção, push, merge ou tag.

Uma unidade por franquia indisponível, até vinte chamadas do executor e duas retentativas de consulta justificadas, sem Research, expansão funcional ou subagentes. Duas consultas falharam por conexão no ambiente restrito e foram repetidas com acesso de rede para leitura, com sucesso. Modelo herdado do cliente. A revisão independente e as evidências válidas foram reutilizadas. A suíte integral foi executada na unidade anterior após a correção. Nesta unidade, seus 36 testes válidos e o Code Review foram reutilizados após conferir os hashes do log e das fontes aprovadas; nenhum teste foi reexecutado.

## Pré-requisitos e decisão do Portão 4

| Controle | Evidência examinada e estado |
|---|---|
| Critérios com evidência | Cobertura 10/10 e quatro resultados estruturais pass em [VR consolidado](VR-006-consolidado.json). Estrutura não substitui comportamento ou autoridade. |
| Build e checks locais | Núcleo Markdown sem compilação obrigatória. Suíte integral: 36 testes OK em 16,889 s em [log do candidato](QA-006-release-candidate.txt). Checker: zero achados; matriz gerada e diff sem problemas. |
| CI exigido | **Bloqueador confirmado.** Workflow remoto ativo (ID 448703695), sem run para o SHA candidato. Remotos develop/main estão em 2b4b698; o candidato local está cinco commits à frente. O YAML remoto e o local possuem blob 21ce27becfd76da062b9698aef3051aee9cde64c. Gatilhos push/pull_request; sem workflow_dispatch. A execução requer envio autorizado do candidato ao remoto. A CI versionada configura Python 3.11 e PyYAML 6.0.2; localmente foram observados Python 3.12.3, PyYAML 6.0.1 e Git 2.43.0. Comandos locais não comprovam igualdade do ambiente ou sucesso remoto. |
| Defeitos S1/S2 | Nenhum aberto identificado nas revisões: CODE-01 S2 fechado independentemente após correção. Isso não é prova de ausência universal de defeitos. |
| Disposição S3/S4 | CODE-02 e REV-01/02 fechados nos pareceres. REV-03 permanece ressalva sobre logs históricos; evidência atual integral durável obtida nesta unidade. Limites de integração e medição permanecem explícitos, sem exceção aprovada. |
| Code Review | **Approved**, para a entrega e o delta corrigido, em [REVIEW-006-code](REVIEW-006-code.md). Digests do delta coincidem com o candidato commitado; parecer não concede release. |
| Design e acessibilidade | Mudança documental/CLI sem GUI: design visual e aprovação de interface são inaplicáveis conforme o workflow. Não se reivindica certificação de acessibilidade de aplicações adotantes. |
| Produto/UAT | **Decisão final do mantenedor pendente.** As diretrizes de entrega experimental foram definidas; não constituem aceitação final/publicação. A validação técnica de SPEC/CLI e as fixtures foram demonstradas; nenhuma sessão de UAT adicional foi inventada ou marcada aprovada. |
| Segurança, dados e performance | Casos negativos de vínculos, escopo e credenciais sintéticas exercitados; checker local sem achados. Nenhum dado de produção ou serviço implantado; SLA, carga de serviço e migração de produção são inaplicáveis nesta preparação. Não foi medido ganho real de tokens ou custo. |
| Deployment e recuperação | Procedimentos propostos abaixo; nenhuma execução de implantação/rollback ou ensaio no canal final demonstrado. Confirmar aplicabilidade, responsáveis e canal antes do Go. Migração optativa e retorno ao legado passam em fixture. |
| Recomendação QA para release | **Parecer específico consolidado: No-go para distribuição.** As evidências locais e revisões independentes sustentam o candidato experimental; faltam CI remoto no SHA final e decisão/autorização final de entrega. Esta é consolidação documental dos pareceres existentes pelo executor, sem nova aprovação independente nem exceção. |
| Versão, release notes e comunicação | Proposta v0.1.0-alpha.1 registrada de forma consistente em README/PROJECT/ROADMAP/CHANGELOG. GitHub Releases e janela após gates definidos pelo usuário. CHANGELOG permanece em Não lançado; notas experimentais preparadas em /tmp/universal-sdd-v0.1.0-alpha.1-notes.md a partir dele. Confirmar versão/operador e autorizar tag/publicação; nenhum marco 1.0 foi antecipado. |
| Autoridade e proveniência | SPEC-006 revisão 2, ADR-001 aceita e autorizações locais examinadas. Fontes/digests conferidos contra registros e commits; não há certificação externa de assinatura. Nenhum release autorizado. |

## Estratégia proposta para decisão

1. Mantenedor confirma a proposta v0.1.0-alpha.1 e o operador, aceita a entrega experimental e autoriza separadamente os atos necessários abaixo. Canal GitHub Releases e janela após gates já estão definidos.
2. Mediante autorização própria, obter CI remoto no commit candidato, no ambiente configurado, e registrar a referência estável do resultado. Se o código mudar, revalidar o delta, candidato e gates correspondentes.
3. Obter recomendação específica de QA para release e decisão final do mantenedor. Fixar artefato/digest, notas e aprovação antes de qualquer publicação.
4. Após autorização de publicação, realizar smoke no material distribuído: integridade, links, comandos documentados e retomada dos registros. Adotantes mantêm migração optativa; nenhum arquivo histórico é convertido obrigatoriamente.

Não há feature flag de runtime ou dependência de serviço provisionado neste candidato. A política de modos é ativada por adesão explícita no PROJECT do adotante. Falha de check, divergência de digest, falta de aprovação ou perda de vínculo interrompe a preparação/distribuição afetada.

## Monitoramento e sucesso

Aplicar o [contrato pós-release](../workflows/post-release.md) após distribuição autorizada. Antes do Go, o mantenedor deve fixar janela real, responsável e canal de incidente; esses valores não são inferidos nesta unidade.

| Sinal | Fonte/unidade e baseline | Amostra/janela | Responsável e ação em desvio |
|---|---|---|---|
| Integridade do framework | Git/digests, logs de testes e checker; baseline local deste candidato: 36 testes aprovados, zero achados e quatro atribuições válidas | Reproduzir checks e hashes do material efetivamente distribuído; janela real ainda pendente | Responsável de release a definir; pausar distribuição e registrar divergência |
| Rastreabilidade e domínio | IDs completos e evidência por atribuição; baseline local 10/10 critérios, sem IDs desconhecidos | Quatro atribuições e referências históricas; smoke após distribuição e janela a definir | Mantenedor/QA a confirmar; bloquear entrega com vínculo divergente |
| Regressão na adoção | Fixtures de migração/retorno ao legado e relatos sanitizados; ainda sem coorte real pós-release | Volume mínimo e janela da adoção a definir | Responsável de suporte a definir; abrir incidente no canal autorizado |
| Erros, latência e disponibilidade de serviço | Inaplicáveis ao framework sem serviço implantado; cada adotante define fontes, unidades, baseline e limites do próprio serviço | Não há tráfego de produção para observar nesta unidade | Operador do adotante, mediante autoridade própria |

A [simulação operacional](QA-006-04-observacao.json) confirma somente o procedimento: 20 erros/1000 requisições = 2%, contra limiar fictício de 1%, e dez requisições insuficientes. Não representa monitoramento real do framework. Novos sinais devem distinguir amostra insuficiente de ausência de regressão.

## Rollback e recuperação propostos

- Gatilhos: falha de integridade/check, perda de referência, regressão confirmada ou autorização insuficiente.
- No adotante: suspender a operação/autonomia afetada, preservar evidências e voltar ao fluxo legado documentado, sem apagar SPECs/TASKs ou converter histórico. A compatibilidade foi exercitada em fixture.
- No repositório/distribuição: mediante decisão própria, preparar reversão revisada em branch dedicada ou correção subsequente, preservando histórico, evidências e rejeição de referências malformadas. Não executar reset destrutivo ou presumir controle sobre artefatos já consumidos.
- Dados: nenhuma migração de produção foi executada. Impacto nos adotantes, retirada/substituição de artefatos, prazo e responsável dependem do canal a definir. Procedimento não foi ensaiado no canal final e não conta como rollback executado.

## Validações reproduzíveis desta unidade

```sh
python3 -B -m unittest discover -s tests -v
python3 -B scripts/check_repository.py
python3 -B scripts/generate_traceability.py --output /tmp/universal-sdd-release-traceability.md
git diff --check
```

A suíte anterior foi registrada em QA-006-release-candidate.txt e reutilizada nesta unidade, sem nova execução. Os outros comandos retornaram código 0. A matriz derivada versionada foi regenerada após o commit. Documentação de prontidão criada depois do candidato está local e ainda não integra o commit acima; isso não altera o código/testes validados.

## Versão e consultas remotas desta unidade

Versão proposta: **v0.1.0-alpha.1**. Não há tags locais ou remotas nem releases no repositório consultado; os quatro documentos de apresentação registravam somente desenvolvimento pré-1.0 e semântica de versionamento futura. Portanto, esta é uma primeira versão numerada proposta para avaliação experimental, sem afirmar existência de uma versão estável anterior. Revalidar colisão da tag imediatamente antes de uma futura criação autorizada.

Consultas somente de leitura executadas em 2026-12-10:

```sh
git tag --list
git ls-remote --heads --tags origin
gh api repos/ElessandroPrestes/universal-sdd/releases --paginate --jq '.[] | {tag_name, draft, prerelease, target_commitish}'
gh api repos/ElessandroPrestes/universal-sdd/actions/workflows/quality.yml --jq '{id,path,state}'
gh run list --repo ElessandroPrestes/universal-sdd --workflow quality.yml --commit ed70f6d7247f5da534280fc75414c507be082507 --json databaseId,headSha,status,conclusion,url --limit 5
```

Resultados: nenhuma tag; nenhuma release retornada; heads main/develop em `2b4b69819f0f66f9df0b3e04e5ac5015c97e29b9`; workflow ativo; lista de runs do candidato `[]`. As consultas à API de releases e workflow exigiram repetição em rede de leitura após falha de conexão; não houve escrita no GitHub. Não foi executado fetch que alterasse referências locais. O blob do YAML no commit remoto confere com o local; por isso a configuração remota foi confirmada sem nova leitura integral.

O workflow é de validação, com `permissions: contents: read`, checkout sem credenciais persistidas, runner ubuntu-latest, Python 3.11, PyYAML 6.0.2 e os três comandos de testes/checker/matriz. Não publica Releases. A ausência de workflow_dispatch impede usar `gh workflow run` com essa configuração. Push de branch e pull_request disparam o workflow; não há filtro de branches. Políticas de proteção e permissões de escrita/publicação não foram presumidas. O operador precisa de credencial com escrita na branch para push, permissão de criar/enviar tags e permissão contents: write para publicar via GitHub CLI. A permissão contents: read do workflow não concede publicação. Se houver proteção que impeça push direto, parar e definir o caminho autorizado; não executar merge ou contornar proteção nesta unidade.

## Parecer específico consolidado de QA

**No-go para distribuição neste estado.** Fundamentação técnica favorável: 36 testes locais aprovados, cobertura de 10/10 critérios, quatro verificações estruturais pass, Code Review Approved com CODE-01/CODE-02 fechados e migração/retorno ao legado exercitados. Os hashes das duas fontes do delta aprovado e do log integral foram reconferidos. README, PROJECT, ROADMAP e CHANGELOG estão alinhados exclusivamente quanto à entrega proposta, e a versão 1.0 continua futura.

Limites: a suíte local usa Python 3.12.3/PyYAML 6.0.1, enquanto o ambiente remoto configurado ainda não foi executado para o candidato. Não há aprovação final de publicação, monitoramento real ou ensaio no canal final. A simulação operacional não é evidência de observação pós-release. Este parecer consolida os registros independentes válidos; não atribui ao executor uma revisão independente do próprio trabalho. Um eventual Go depende de CI bem-sucedido no SHA final e decisão do mantenedor, com aceitação dos riscos experimentais aplicáveis, sem inventar exceção.

## Comandos preparados — não executados

Os registros locais de prontidão e a atualização editorial ainda precisam integrar um commit autorizado. Se forem incluídos, o SHA final será diferente de ed70f6d; a evidência de testes do código continua válida se somente esses documentos mudarem, mas o CI remoto deve avaliar exatamente o SHA final destinado à tag.

Para regenerar os arquivos temporários antes de uma futura ação autorizada:

```sh
python3 -B - <<'PREPARE'
from pathlib import Path
import re
body = Path('CHANGELOG.md').read_text().split('## [Não lançado]', 1)[1].split('\n## ', 1)[0]
body = re.sub(r'^\s*Conteúdo em preparação[^\n]*\n', '', body)
Path('/tmp/universal-sdd-v0.1.0-alpha.1-notes.md').write_text('# Universal SDD v0.1.0-alpha.1\n\nPré-release experimental para avaliação; contratos e orçamentos permanecem em evolução.\n\n' + body.strip() + '\n')
Path('/tmp/universal-sdd-release-commit.txt').write_text('docs(release): prepara pré-release experimental v0.1.0-alpha.1\n\nConsolida evidências válidas, parecer QA e requisitos do CI remoto. Mantém No-go até CI e decisão final, sem publicar artefatos.\n\nSpec-Ref: SPEC-006\nTask-Ref: TASK-006-04\n')
PREPARE
```

**Autorização A — commit dos registros e envio da develop para executar CI.** Nenhuma dessas mutações está autorizada pela instrução atual. A mensagem deve usar Spec-Ref: SPEC-006 e Task-Ref: TASK-006-04. Após confirmar os caminhos com git status, gravar a mensagem em arquivo e validar com o hook, revisar o staged diff antes do commit. Exemplo de operações a autorizar:

```sh
git add README.md PROJECT.md ROADMAP.md CHANGELOG.md docs/traceability-matrix.md tasks/TASK-006-04-operacao.md reviews/QA-006-04-operacao.md reviews/VR-006-04-operacao.json reviews/VR-006-consolidado.json reviews/QA-006-release-candidate.txt reviews/RELEASE-006-readiness.md
sh templates/hooks/commit-msg /tmp/universal-sdd-release-commit.txt
git diff --cached --check
git diff --cached --stat
git commit -F /tmp/universal-sdd-release-commit.txt
RELEASE_CANDIDATE_SHA="$(git rev-parse HEAD)"
git push origin HEAD:refs/heads/develop
```

A mensagem temporária foi preparada nesta unidade; regenerá-la se o arquivo desaparecer. Não usar git add indiscriminado, force-push ou merge automático. Enviar somente a develop é suficiente para disparar o CI configurado; promoção à main não é pré-requisito criado por este plano.

**Consultas de CI após o envio autorizado:**

```sh
gh run list --repo ElessandroPrestes/universal-sdd --workflow quality.yml --commit "$RELEASE_CANDIDATE_SHA" --json databaseId,headSha,status,conclusion,url --limit 5
# Preencher com o ID do run do SHA exato retornado acima:
RELEASE_RUN_ID="<ID_DO_RUN_DO_SHA_VALIDADO>"
gh run watch "$RELEASE_RUN_ID" --exit-status --repo ElessandroPrestes/universal-sdd
gh run view "$RELEASE_RUN_ID" --repo ElessandroPrestes/universal-sdd --json headSha,status,conclusion,url
```

Registrar URL, SHA e conclusão; o run deve concluir success para o SHA que será tagueado. Falha de CI exige correção e validação do delta antes de nova decisão. Não chamar workflow_dispatch nem alterar o YAML para contornar a dependência de push.

**Autorização B — Go do Portão 4, criação/envio da tag e publicação experimental no GitHub Releases.** É separada da autorização de CI. Apenas após gates aprovados e decisão do mantenedor, revalidar ausência da tag, revisar as notas e executar os atos explicitamente autorizados:

```sh
git ls-remote --tags origin refs/tags/v0.1.0-alpha.1
git tag -a v0.1.0-alpha.1 "$RELEASE_CANDIDATE_SHA" -m "Universal SDD v0.1.0-alpha.1 experimental"
git push origin refs/tags/v0.1.0-alpha.1
gh release create v0.1.0-alpha.1 --repo ElessandroPrestes/universal-sdd --verify-tag --prerelease --latest=false --title "Universal SDD v0.1.0-alpha.1 (experimental)" --notes-file /tmp/universal-sdd-v0.1.0-alpha.1-notes.md
```

`--verify-tag` impede criação implícita da tag pelo gh; `--prerelease` e `--latest=false` mantêm a entrega experimental. Os flags foram conferidos no help instalado. Se a tag existir, interromper e reavaliar a versão; não sobrescrevê-la. As notas temporárias derivam da seção Não lançado do CHANGELOG, com título experimental; devem ser regeneradas da fonte e revistas no momento autorizado. Um resultado de CI associado apenas ao commit anterior não aprova um SHA final diferente.

## Decisão e resultado atualizados

**Portão 4: No-go para distribuição.** Versão recomendada, tipo, canal, janela e parecer de QA estão consolidados. Bloqueios concretos: candidato final/registros ainda locais, CI remoto ausente para o SHA a distribuir e decisão/autorização final do mantenedor. Aceitação da entrega e responsabilidades operacionais devem ser confirmadas nessa decisão; não foram convertidas automaticamente em aprovação.

Ação imediata necessária: autorizar explicitamente o commit dos registros e o push da develop para disparar o CI. Isso não autoriza tag, release, merge ou produção. Publicação e tag dependem de autorização separada após os gates. Nenhuma mutação Git/GitHub foi executada nesta unidade. Portão 5 permanece não iniciado; este registro encerra somente a preparação documental solicitada.

## Atualização da autorização de prontidão

Após a preparação acima, o mantenedor respondeu “commit aprovado”: autorizou o commit local dos registros, sem autorizar o push. A autorização A está concedida somente quanto ao commit; as orientações anteriores sobre ausência de autorização registram o estado anterior a esta resposta. O SHA final do candidato documental deve ser identificado pelo novo HEAD e usado na consulta do CI após futuro envio autorizado. A linha candidata ed70f6d preserva a base de código dos 36 testes reutilizados. O Portão 4 continua No-go até CI do SHA final e decisão de publicação; tag, push, merge e release não foram autorizados.
