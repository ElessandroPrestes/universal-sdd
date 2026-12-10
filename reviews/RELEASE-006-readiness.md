# Preparação de entrega — SPEC-006

| Campo | Valor |
|---|---|
| ID | RELEASE-006 |
| Status | Go autorizado e condicionado ao CI aprovado no commit final de distribuição |
| Refs: | SPEC-006, TASK-006-04 |
| Candidato | Commit documental desta preparação, a fixar pelo SHA/tag após commit; base de código aprovada ed70f6d e CI anterior aprovado em 5eee33a |
| Data | 2026-12-10 |
| Tipo e versão proposta | Pré-release experimental `v0.1.0-alpha.1` |
| Canal e janela | GitHub Releases, após aprovação dos quality gates |
| Papel do executor | Release Agent, preparação local |
| Autoridade de publicação | Mantenedor solicitante autorizou explicitamente Go, commits necessários, push da develop, tag anotada e pré-release; execução condicionada aos gates |
| Plano base | [Template de release](../templates/release-plan.md) |

## Escopo e metadados

Preparar entrega do Universal SDD pré-1.0 já implementado e revisado: workflows FAST/STANDARD/FULL, skill, contexto incremental, orçamento, automações e governança. Não é publicação de pacote, site ou serviço. Diretrizes humanas atuais: pré-release experimental, canal GitHub Releases, janela após aprovação dos quality gates. Versão recomendada: v0.1.0-alpha.1, sem promoção para 1.0. A confirmação da versão, do operador e da publicação permanece com o mantenedor; as autorizações posteriores de commit e push e seus limites estão registradas abaixo; publicação permanece pendente. Ambiente desta unidade: checkout local; nenhuma implantação, produção, push, merge ou tag.

Uma unidade por franquia indisponível, até vinte chamadas do executor e duas retentativas de consulta justificadas, sem Research, expansão funcional ou subagentes. Duas consultas falharam por conexão no ambiente restrito e foram repetidas com acesso de rede para leitura, com sucesso. Modelo herdado do cliente. A revisão independente e as evidências válidas foram reutilizadas. A suíte integral foi executada na unidade anterior após a correção. Nesta unidade, seus 36 testes válidos e o Code Review foram reutilizados após conferir os hashes do log e das fontes aprovadas; nenhum teste foi reexecutado.

## Pré-requisitos e decisão do Portão 4

| Controle | Evidência examinada e estado |
|---|---|
| Critérios com evidência | Cobertura 10/10 e quatro resultados estruturais pass em [VR consolidado](VR-006-consolidado.json). Estrutura não substitui comportamento ou autoridade. |
| Build e checks locais | Núcleo Markdown sem compilação obrigatória. Suíte integral: 36 testes OK em 16,889 s em [log do candidato](QA-006-release-candidate.txt). Checker: zero achados; matriz gerada e diff sem problemas. |
| CI exigido | **Condição final pendente antes da publicação.** CI anterior success em 5eee33a; este commit integra somente registros/notas e exige novo run success no SHA exato a ser tagueado. Não publicar enquanto esse run estiver pendente ou falho. |
| Defeitos S1/S2 | Nenhum aberto identificado nas revisões: CODE-01 S2 fechado independentemente após correção. Isso não é prova de ausência universal de defeitos. |
| Disposição S3/S4 | CODE-02 e REV-01/02 fechados nos pareceres. REV-03 permanece ressalva sobre logs históricos; evidência atual integral durável obtida nesta unidade. Limites de integração e medição permanecem explícitos, sem exceção aprovada. |
| Code Review | **Approved**, para a entrega e o delta corrigido, em [REVIEW-006-code](REVIEW-006-code.md). Digests do delta coincidem com o candidato commitado; parecer não concede release. |
| Design e acessibilidade | Mudança documental/CLI sem GUI: design visual e aprovação de interface são inaplicáveis conforme o workflow. Não se reivindica certificação de acessibilidade de aplicações adotantes. |
| Produto/UAT | **Aceitação experimental concedida pelo mantenedor na instrução atual**, condicionada aos quality gates. A validação do protocolo/CLI e migração está nos testes e pareceres existentes; nenhum teste comercial de aplicação foi inventado. Não há aplicação com GUI ou operação de produção nesta distribuição. |
| Segurança, dados e performance | Casos negativos de vínculos, escopo e credenciais sintéticas exercitados; checker local sem achados. Nenhum dado de produção ou serviço implantado; SLA, carga de serviço e migração de produção são inaplicáveis nesta preparação. Não foi medido ganho real de tokens ou custo. |
| Deployment e recuperação | **Aplicável à distribuição versionada e adoção optativa.** Fontes identificadas por commit/tag, migração e retorno ao legado validados em fixture, procedimentos de retirada/substituição preservando histórico registrados. Rollback de infraestrutura/dados de produção é inaplicável ao framework sem serviço implantado. Confirmar a publicação e o material distribuído antes do checkpoint; observação de adoções reais permanece posterior. |
| Recomendação QA para release | **Favorável para a pré-release experimental, condicionada ao CI do SHA final.** Consolidação de evidências técnicas e pareceres independentes já aprovados, sem nova revisão independente pelo executor. Nenhum S1/S2 conhecido permanece aberto; limites alpha nas notas. Não publicar com gate obrigatório pendente. |
| Versão, release notes e comunicação | **v0.1.0-alpha.1 confirmada pelo mantenedor**, GitHub Releases como pre-release, sem latest/stable; janela após gates aprovados. Notas em RELEASE-006-notes.md, derivadas do changelog e evidências. Operação e conferência de publicação atribuídas ao executor pela autorização atual; decisão da entrega pelo mantenedor solicitante. |
| Autoridade e proveniência | **Autorização humana explícita atual para concluir Portão 4 e distribuir**, incluindo commits estritamente necessários, push na develop, tag anotada e pre-release, condicionados aos gates. SPEC-006/ADR-001 e atribuições coerentes; digests identificam a fotografia, sem alegar assinatura externa. Proibidos merge na main e sobrescrita de tag. |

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

Resultados anteriores ao push: nenhuma tag; nenhuma release retornada; heads main/develop em `2b4b69819f0f66f9df0b3e04e5ac5015c97e29b9`; workflow ativo; lista de runs do candidato `[]`. Na unidade anterior, as consultas à API de releases e workflow exigiram repetição em rede de leitura após falha de conexão; não houve escrita nessas consultas. Os resultados de heads e ausência de run abaixo são históricos, anteriores ao push agora autorizado. Não foi executado fetch que alterasse referências locais. O blob do YAML no commit remoto confere com o local; por isso a configuração remota foi confirmada sem nova leitura integral.

O workflow é de validação, com `permissions: contents: read`, checkout sem credenciais persistidas, runner ubuntu-latest, Python 3.11, PyYAML 6.0.2 e os três comandos de testes/checker/matriz. Não publica Releases. A ausência de workflow_dispatch impede usar `gh workflow run` com essa configuração. Push de branch e pull_request disparam o workflow; não há filtro de branches. Políticas de proteção e permissões de escrita/publicação não foram presumidas. O operador precisa de credencial com escrita na branch para push, permissão de criar/enviar tags e permissão contents: write para publicar via GitHub CLI. A permissão contents: read do workflow não concede publicação. Se houver proteção que impeça push direto, parar e definir o caminho autorizado; não executar merge ou contornar proteção nesta unidade.

## Parecer específico consolidado de QA

**No-go para distribuição neste estado.** Fundamentação técnica favorável: 36 testes locais aprovados, cobertura de 10/10 critérios, quatro verificações estruturais pass, Code Review Approved com CODE-01/CODE-02 fechados e migração/retorno ao legado exercitados. Os hashes das duas fontes do delta aprovado e do log integral foram reconferidos. README, PROJECT, ROADMAP e CHANGELOG estão alinhados exclusivamente quanto à entrega proposta, e a versão 1.0 continua futura.

Limites: a suíte local usa Python 3.12.3/PyYAML 6.0.1, e o CI remoto configurado foi posteriormente executado com sucesso no SHA final, conforme a atualização abaixo. Não há aprovação final de publicação, monitoramento real ou ensaio no canal final. A simulação operacional não é evidência de observação pós-release. Este parecer consolida os registros independentes válidos; não atribui ao executor uma revisão independente do próprio trabalho. O CI bem-sucedido no SHA final já foi confirmado. Um eventual Go de distribuição depende agora da decisão do mantenedor, com aceitação dos riscos experimentais aplicáveis, sem inventar exceção.

## Comandos e autorizações — execução histórica e atos pendentes

Os registros de prontidão e a atualização editorial foram commitados em 5eee33a, enviado à develop mediante autorização e aprovado pelo CI remoto no SHA exato. Esse é o candidato final proposto à tag. Os registros do resultado de CI gerados após a execução são locais e não alteram o código desse candidato; nenhum novo commit/push é autorizado automaticamente por essa atualização.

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

**Autorização A — commit dos registros e envio da develop para executar CI.** Commit e push foram autorizados separadamente e executados. O bloco abaixo preserva a sequência de referência da fase já concluída; não deve ser repetido sem nova necessidade/autorização. A mensagem deve usar Spec-Ref: SPEC-006 e Task-Ref: TASK-006-04. Após confirmar os caminhos com git status, gravar a mensagem em arquivo e validar com o hook, revisar o staged diff antes do commit. Exemplo de operações a autorizar:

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

## Decisão anterior e histórico de autorizações

**Portão 4: No-go para distribuição.** Versão recomendada, tipo, canal, janela e parecer de QA estão consolidados. Bloqueio atual: decisão Go de distribuição e autorização final de tag/publicação pelo mantenedor. O candidato final foi enviado e seu CI remoto passou; as pendências anteriores de commit/push/CI estão resolvidas. Aceitação da entrega e responsabilidades operacionais devem ser confirmadas nessa decisão; não foram convertidas automaticamente em aprovação.

Ação necessária após o CI aprovado: decisão Go do mantenedor e autorização explícita para tag/publicação da pré-release v0.1.0-alpha.1 no SHA final 5eee33ac5196b6237eac1f9d6f3100d9bbfba36c. Isso não autoriza tag, release, merge ou produção. Publicação e tag dependem de autorização separada após os gates. A consolidação documental anterior não executou mutações Git/GitHub; o push posteriormente autorizado e seu resultado são registrados abaixo. Portão 5 permanece não iniciado; este registro encerra somente a preparação documental solicitada.

## Atualização da autorização de prontidão

Após a preparação acima, o mantenedor respondeu “commit aprovado”: autorizou o commit local dos registros, sem autorizar o push. A autorização A está concedida somente quanto ao commit; as orientações anteriores sobre ausência de autorização registram o estado anterior a esta resposta. O SHA final do candidato documental deve ser identificado pelo novo HEAD e usado na consulta do CI após futuro envio autorizado. A linha candidata ed70f6d preserva a base de código dos 36 testes reutilizados. O Portão 4 continua No-go até CI do SHA final e decisão de publicação; tag, push, merge e release não foram autorizados.

## Push autorizado e CI remoto concluído

A instrução humana “autorizo”, em resposta ao pedido específico de push para CI, permitiu enviar a develop. Push concluído: origin/develop avançou de 2b4b698 para 5eee33a; nenhuma outra branch ou tag foi enviada. [Run 48666346433](https://github.com/ElessandroPrestes/universal-sdd/actions/runs/48666346433) terminou success. Os metadados e jobs foram obtidos da API; SHA, workflow, branch, evento e steps esperados foram conferidos antes desta atualização. O log completo não foi exposto nem os testes locais repetidos.

Parecer técnico consolidado: evidências favoráveis e pendência de CI resolvida. **No-go para distribuição enquanto não houver decisão Go e autorização específica de tag/publicação.** A autorização de push não concede esses atos. O candidato proposto permanece o commit 5eee33ac5196b6237eac1f9d6f3100d9bbfba36c; GitHub Releases experimental v0.1.0-alpha.1, sem promoção automática a 1.0. Evidência durável local: QA-006-remote-ci.json. Registros anteriores de ausência de CI e autorizações são históricos. Nenhum merge, tag ou release foi executado.

## Decisão vigente — autorização explícita de distribuição

A instrução humana atual autoriza concluir o Portão 4 e distribuir experimentalmente v0.1.0-alpha.1. Estão expressamente autorizados os commits estritamente necessários aos registros, o push na develop, a tag anotada e a publicação como pre-release, condicionados a todos os quality gates. Merge na main, sobrescrita de tag, novos subagentes, Research ou expansão continuam proibidos. As seções anteriores de No-go são o histórico das autorizações e evidências; esta decisão é a vigente.

**Go do Portão 4, com eficácia condicionada ao sucesso do CI no SHA final que será tagueado.** A autorização humana resolve a pendência de aceitação e decisão de distribuição experimental. Não há defeito S1/S2 aberto nos pareceres atuais; CODE-01/CODE-02 estão fechados. QA consolidado é favorável com base nos 36 testes locais válidos, nove regressões aprovadas independentemente, cobertura 10/10, Code Review Approved e CI anterior success. Nenhuma aprovação independente adicional é atribuída ao executor. Limitações alpha conhecidas constam nas notas, sem exceção a gate obrigatório.

Os registros locais de prontidão e as notas devem integrar a entrega; portanto, haverá um novo commit documental. Código, testes e workflow não mudaram. A execução local de testes não será repetida, mas o CI remoto deverá passar para o novo SHA. Se falhar ou houver outro gate pendente, não criar/publicar a tag nem publicar a release. Após sucesso, fixar esse mesmo SHA, revalidar ausência da tag/release, criar tag anotada sem força e publicar com --verify-tag --prerelease --latest=false. Se o push da tag disparar outro run obrigatório, aguardar seu resultado antes da publicação.

Notas de versão canônicas: [RELEASE-006-notes.md](RELEASE-006-notes.md), derivadas do changelog e das evidências implementadas. Elas destacam Adaptive Agentic Engineering, workflows, Context Engineering, Token Governance/Resource-Aware Execution, agente único/delegação sob demanda, automação e checkpoints, com as limitações da alpha. O arquivo temporário da publicação será derivado dessas notas e acrescido apenas do SHA e URL do CI validado. A geração antiga a partir de Não lançado fica substituída, pois o conteúdo desta entrega passa a estar na seção 0.1.0-alpha.1 do changelog.

O mantenedor solicitante concede a decisão e a execução limitada da distribuição; o executor assume a operação e conferência dos registros nesta unidade. Sem serviço de produção ou rollout de dados, a distribuição é o material versionado no GitHub Releases. Migração/retorno ao legado foi exercitado em fixture; retirada/substituição de uma distribuição deve preservar evidências, histórico e correção de referências malformadas. Observação da adoção real permanece posterior à publicação, sem alegar telemetria automática ou declarar todos os projetos adotantes observados.

Uma unidade de distribuição por franquia indisponível, agente único, até cinquenta chamadas para gates/commit/CI/tag/release/checkpoint e até duas retentativas justificadas por operação; nenhuma pesquisa ou retentativa de publicação sem conferir o estado. O workflow existente pode disparar CI em branch e tag; não alterar o workflow para contornar gates. O registro final externo do CI e a confirmação de publicação completarão esta decisão sem exigir alterar o SHA imutável da tag.
