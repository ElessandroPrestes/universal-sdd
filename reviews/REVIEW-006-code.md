# Revisão de entrega — SPEC-006

## Metadados

| Campo | Valor |
|---|---|
| ID | REVIEW-006-CODE |
| SPEC/TASK | SPEC-006 revisão 2; TASK-006-01, TASK-006-02, TASK-006-03, TASK-006-04 |
| Build/commit | develop, `bbfef0c`; diff `2255789..bbfef0c` |
| Revisor | Agente dedicado independente do executor; QA seguido de Review, sem subdelegação |
| Data | 2026-12-10 |
| Status | Code Review: Approved conforme adendo de CODE-01/02; sem aprovação de release |

## Unidade e autoridade

Unidade autorizada: decidir os controles restantes do Portão 3 e, se permitido, revisar a entrega da SPEC-006. A autorização humana transmitida nesta unidade permite a revisão dedicada e os commits já realizados; não autoriza este revisor a alterar implementação ou outros registros. Somente este arquivo pode ser escrito. Limites: até vinte chamadas de ferramentas, duas retentativas justificadas, nenhuma pesquisa externa, subdelegação, produção, commit, push, merge ou release. Modelo herdado do cliente; franquia indisponível, concluir esta unidade e devolver ao executor para checkpoint.

Reutilizados PROJECT.md, contratos QA/Review, SPEC-006 Approved revisão 2, ADR-001 Accepted revisão 2, parecer independente anterior e adendo. As autorizações registradas na SPEC e nas TASKs correspondem ao escopo local das quatro etapas e à consolidação documental. A correspondência é conferida contra esses registros e as instruções humanas recebidas; não se reivindica certificação de assinatura externa.

## Decisão QA anterior à revisão de código

**Ready for Code Review.** Esta decisão foi registrada antes de ampliar a leitura para a revisão de implementação. Árvore inicialmente limpa, HEAD `bbfef0c`; commits `5485033`, `fe3a1c3` e `bbfef0c` possuem trailers SPEC/TASK correspondentes às atribuições 01/03/04. O hash das cinco fontes registradas no parecer anterior permanece idêntico.

| Controle do Portão 3 | Evidência e decisão nesta unidade |
|---|---|
| Trabalho atribuído e autorizado, sem expansão | SPEC/ADR e quatro TASKs conferidos nas revisões anteriores; consolidação e commits preservam escopo. Nenhum runtime adicional desde a execução independente. |
| Testes automatizados | Reutilizados 18 testes focados executados independentemente, incluindo os dois incrementos posteriores ao log global, e logs anteriores identificados como históricos. Cinco hashes conferidos; sem alteração de dependência relevante demonstrada. |
| Verificações manuais e não funcionais aplicáveis | AC-009 revisado independentemente; claims, links, gates, contratos, migração, métricas e simulação pós-release conferidos. Sem GUI, design visual e testes assistivos de aplicação são inaplicáveis. Não há produção; observação real e deploy não se aplicam à implementação local autorizada. Limites experimentais de orçamento e segurança documental foram registrados. |
| Regressão | Testes de contexto, verificador, roteamento, hook, matriz, migração e qualidade aprovados na revisão anterior; orçamento coberto também por evidência existente. Logs não são apresentados como CI remoto ou nova suíte global. |
| QA-Verifier e cobertura | Nesta unidade, `verify_evidence.verify` reproduziu os quatro resultados `pass`; hashes atuais de SPEC, TASKs, evidências e parecer correspondem ao consolidado. União dos critérios igual aos dez IDs da SPEC, sem ausentes/desconhecidos. |
| Achados e riscos | REV-01/02 fechados documentalmente no adendo anterior; REV-03 preserva temporalidade dos logs. Nenhuma exceção é usada. Limites de coleta, permissões, experimentos e integrações não demonstradas permanecem explícitos. |
| Documentação e impacto | README, roadmap, changelog e contratos foram conferidos anteriormente; matriz contém as quatro evidências, mas seu retrato dos commits antecede os últimos commits e deve ser regenerado para entrega. Isso não invalida os vínculos atuais conferidos diretamente no Git nem impede a revisão. |

Os valores `global_gate_3: pending_owner_decision_on_remaining_controls` e `code_review: not_started` do consolidado descrevem o estado anterior a esta decisão. Não foram editados pelo revisor. A decisão de prontidão vale para revisão local da entrega e não para release. Havendo achado novo durante Review, a decisão final poderá rejeitar a entrega sem apagar esta sequência.

**Transição declarada: QA → Review.** O mesmo agente pode executar estes dois papéis porque permaneceu independente do produtor da implementação. A partir daqui será revisado o diff autorizado completo e seus riscos, sem correções pelo revisor.

## Escopo revisado

Revisão da entrega autorizada `2255789..bbfef0c`, reutilizando as leituras e os resultados explicitados em `reviews/REVIEW-006-adaptativa.md`, incluindo seu adendo. Revisados os contratos e utilitários das quatro etapas, não somente os três últimos commits documentais. Foco: correspondência aos dez critérios, fronteiras de autoridade, reutilização de contexto, invalidação, retomada, orçamento, evidência por atribuição, métricas, migração e cadeia de entrega.

- Implementação: `scripts/{route_change,context,budget,verify_evidence,metrics,generate_traceability,check_repository}.py`, hook opcional e configuração de CI.
- Contratos: SPEC-006/ADR-001, AGENTS, PROJECT, adaptadores, skill, workflows FAST/STANDARD/FULL/verificação/pós-release, gates, regras de IDs, contexto e métricas; README, roadmap, changelog e templates afetados.
- Evidências e atribuições: quatro TASKs e QA/VR, consolidado e parecer independente anterior; histórico Git e matriz. A matriz versionada é anterior aos commits novos, conforme achado abaixo.
- Testes relevantes: contexto, orçamento operacional, roteamento, verificador, rastreabilidade/hook e qualidade, lidos ou executados nas unidades independentes anteriores; reprodução nova dirigida ao parser FULL nesta unidade.

## Constatações de implementação

O classificador usa o maior risco declarado e rejeita modo autorizado insuficiente; o controle de caminhos inclui staged, unstaged e untracked. Ele depende de avaliação autorizada e não verifica sozinho semântica de permissões ou concessão externa.

O índice separa index Git de worktree, reutiliza fingerprints com identidade de arquivo, reconstrói diante de branch/histórico incompatível, publica estado atomicamente e invalida módulos conservadoramente para mudanças potencialmente compartilhadas. O checkpoint confronta registro, evidências e fotografia Git; exclusões e fontes fora do inventário continuam limites declarados. Não constitui índice semântico de imports nem coleta conteúdo de todos os arquivos do projeto.

O avaliador de orçamento separa origem e subconjuntos de uso, trata valores indisponíveis, aplica os limiares declarados e expõe `enforced: false`. As métricas agregam denominadores observados, preservam cobertura parcial e deduplicam PR/release conforme contrato. Não há medição automática de franquia, faturamento ou economia real demonstrada.

O verificador confere digests, modo, atribuição, critérios, tipo de execução e presença de artefato; rejeita aliases/chaves YAML duplicadas e referências a arquivos fora da raiz. Exceções exigem decisão humana e não recebem aprovação automática. Contudo, a extração dos IDs no campo `Refs:` da TASK FULL aceita prefixos de identificadores malformados, conforme CODE-01. Isso viola uma responsabilidade estrutural do próprio verificador, independentemente dos limites documentados da análise de comportamento.

A matriz usa cobertura estrutural e não equivale a decisão de QA. Skill/adaptadores preservam autorização e revisão aplicável. CI é configuração versionada com comandos locais, sem execução remota ou proteção de branch demonstrada. O contrato operacional foi exercitado em simulação, sem ação em produção. Nenhuma integração adicional foi inferida.

## Achados (Findings)

| ID | Severidade | Local | Evidência e impacto | Correção requerida | Status |
|---|---|---|---|---|---|
| CODE-01 | S2 | `scripts/verify_evidence.py:120` (extração/validação em linhas 120–126; padrões em 36–37) | `AC.findall(refs)` e `SPEC.findall(refs)` aceitam prefixos: `SPEC-0420` resolve como `SPEC-042`; `AC-0010` resolve como `AC-001`. Nos dois casos a fixture FULL retornou `gate: pass` e `AC-001: verified`. Uma referência malformada ou a outro identificador é vinculada silenciosamente ao critério/fonte existente. Contraria `docs/ids-and-traceability.md`, que exige identificador exato e resolução de referência malformada como lacuna, e o bloqueio de vínculo ambíguo da ADR-001/workflow de verificação. Afeta também o consumidor de `resolve` no gerador da matriz. | Rejeitar identificadores malformados/estendidos no campo de referências sem truncá-los para IDs válidos. Preservar referências canônicas e links suportados; cobrir estes negativos e a resolução correta de referências completas antes de nova revisão. | Open (Aberto), bloqueia aprovação |
| CODE-02 | S3 | `docs/traceability-matrix.md:12`, `:25` | A matriz não inclui os três commits novos e ainda informa ausência de commits para TASK-006-01/03, embora `5485033`/`fe3a1c3` possuam trailers correspondentes. Derivado desatualizado pode induzir conclusão errada sobre a cadeia atual. | Regenerar a matriz depois da consolidação autorizada e preservar as lacunas reais. | Open (Aberto), correção documental pendente |

CODE-01 não prova que as atribuições atuais da SPEC-006 estão erradas: elas usam referências canônicas e foram conferidas independentemente. Prova que o comportamento geral entregue para resolver o contrato aceita um caso inválido e requer correção antes da aprovação desta implementação. Os testes positivos anteriores continuam válidos e não cobriam esse caso negativo.

## Reprodução e validações

Reutilizados sem repetição: 18 testes focados aprovados independentemente em 16,029 segundos no parecer anterior; logs de contexto/orçamento e suíte global anterior permanecem históricos. Nesta unidade foram recalculados os cinco hashes de fonte e os hashes dos registros e reproduzidas as quatro verificações estruturais por atribuição. Todos os resultados atuais coincidiram com o consolidado e a união dos critérios foi 10/10. Nenhum CI remoto foi executado.

A preocupação nova de CODE-01 justificou somente esta reprodução focada, usando a fixture existente e arquivos temporários descartados, sem alterar teste/implementação no repositório:

```sh
python3 -B - <<'PY'
import hashlib, sys
sys.path[:0] = ['tests', 'scripts']
from test_verify_evidence import GateThreeTests
from verify_evidence import verify
case = GateThreeTests()
case.setUp()
try:
    for malformed in ('SPEC-0420, AC-001', 'SPEC-042, AC-0010'):
        case.prepare('FULL')
        task = case.root / 'tasks/TASK-042-01.md'
        old = hashlib.sha256(task.read_bytes()).hexdigest()
        task.write_text('| ID | TASK-042-01 |\n| Refs: | ' + malformed + ' |\n')
        new = hashlib.sha256(task.read_bytes()).hexdigest()
        case.file.write_text(case.file.read_text().replace(old, new))
        print(malformed, verify(case.root, 'reviews/resultado.md', case.digest, new))
finally:
    case.doCleanups()
PY
```

Resultado observado em ambos: `{'gate': 'pass', 'source': 'SPEC-042', ..., 'criteria': {'AC-001': 'verified'}}`. Resultado requerido: bloqueio por vínculo malformado, sem inferir/truncar o identificador. Os digests da fixture são recalculados intencionalmente para isolar a resolução de referências em uma atribuição sintética aprovada; não representam tentativa de modificar atribuição real sem aprovação.

Para reproduzir CODE-02, executar `git log --format='%h %s%n%(trailers:only)' -4` e comparar com a linha SPEC-006 e as lacunas da matriz versionada em `bbfef0c`. Não foi escrita uma nova matriz pelo revisor.

## Verificações finais

- [ ] Implementação integral atende aos contratos: CODE-01 aberto.
- [x] Arquitetura modular e limites de integração do ADR-001 preservados no escopo examinado.
- [ ] Casos negativos cobrem suficientemente os vínculos: falta rejeitar referências estendidas/malformadas em FULL.
- [x] Segurança documental, caminhos, permissões e limites operacionais examinados; sem GUI ou operação de produção nesta entrega.
- [ ] Documentação/rastreabilidade inteiramente atual: CODE-02 aberto.
- [x] Nenhuma expansão de escopo não autorizada identificada no diff revisado.

## Decisão

**Rejected (Rejeitado) para Code Review da implementação em `bbfef0c`.** CODE-01 é um defeito funcional de rastreabilidade S2 reproduzido nesta revisão. Corrigir o parser e validar o caso antes de solicitar nova decisão; atualizar também o derivado indicado em CODE-02. Não foi concedida exceção nem aceita correção futura como realizada.

A prontidão QA inicial permitiu iniciar esta revisão com as evidências então disponíveis. O achado novo bloqueia a aprovação final da entrega e deve voltar à implementação/QA; a decisão inicial permanece registrada como sequência histórica e não supera o defeito. A revisão dos registros atuais não foi invalidada: seus IDs canônicos e cobertura continuam demonstrados, mas a ferramenta tem comportamento incorreto para entradas malformadas.

O revisor escreveu somente `reviews/REVIEW-006-code.md`, sem corrigir implementação, alterar TASK/QA/VR/matriz, conceder aprovação externa de hashes ou executar commit, push, merge ou release. Sem pesquisa externa, subdelegação ou retentativas. Entregar este parecer ao executor para registrar o defeito, checkpoint e próxima unidade autorizada.

Comunicação de encerramento: após a constatação de CODE-02 sobre `bbfef0c`, o executor informou ter regenerado a matriz e eliminado as lacunas de trailers. Esse derivado posterior não foi reexaminado nesta unidade e não altera a reprodução de CODE-01 nem a decisão Rejected. Sua disposição pode ser registrada pelo executor com a evidência da regeneração, preservando o alvo original do achado.

## Adendo — revisão independente da correção de CODE-01

Data: 2026-12-10. Unidade autorizada de correção e nova revisão, conforme registro atual da TASK-006-03 e instrução humana recebida. Revisor independente, sem subdelegação, pesquisa externa ou novo escopo; limite de dez chamadas, nenhuma retentativa. O corpo Rejected acima permanece histórico. Revisão restrita ao delta de `scripts/verify_evidence.py` e `tests/test_verify_evidence.py`, à disposição de CODE-02 e aos vínculos documentais afetados. Demais leituras e testes válidos são reutilizados.

O resolver FULL agora separa referências completas e exige `fullmatch` dos tokens de SPEC/AC antes de resolver a atribuição. Prefixos, sufixos e nomes de arquivos não são truncados. A mudança está dentro da autorização de corrigir a resolução exata e não altera requisitos, arquitetura ou autoridade de aprovação. Os testes novos incluem onze variantes inválidas, referências canônicas, separadores, rótulos/backticks e SPEC emendada.

Validação independente executada:

- Reproduzidos os dois casos originais pelo mesmo helper de fixture, substituindo `Refs:` e recalculando o digest sintético para isolar o parser. **`SPEC-0420, AC-001` e `SPEC-042, AC-0010` retornaram `gate: block`, código 1**, conforme requerido.
- Variantes adicionais `SPEC-042-v2extra`, critério desconhecido AC-999, SPEC repetida e `AC-001/extra` também bloquearam, código 1. Referências com ponto e vírgula, ADR, rótulos e backticks passaram, código 0.
- Reexecutados somente os testes impactados: `test_verify_evidence.py` e `test_generate_traceability.py`, **9 testes aprovados em 6,574 segundos**, incluindo migração/hook e SPEC emendada válida, com rejeição de emenda malformada. Comando: `python3 -B -c 'import unittest; l=unittest.TestLoader(); s=unittest.TestSuite(l.discover("tests",pattern=p) for p in ("test_verify_evidence.py","test_generate_traceability.py")); r=unittest.TextTestRunner(verbosity=1).run(s); raise SystemExit(not r.wasSuccessful())'`. Log do executor `reviews/QA-006-03-exact-refs.txt` também registra nove testes OK; não é apresentado como execução independente.
- Recalculados os digests dos registros e reproduzidas as quatro chamadas de `verify_evidence.verify`: resultados coincidem com o consolidado, todos `pass`, cobertura conjunta **10/10 IDs**. Chamado o consumidor `generate_traceability.render_matrix` em memória: resolve as quatro evidências e não apresenta lacunas. Matriz atual contém `5485033`, `fe3a1c3`, `bbfef0c` e nenhuma lacuna detectada.
- `git diff --check` passou; consulta dirigida aos caminhos de runtime/testes/contratos mostrou somente os dois arquivos previstos. Não foram repetidas as suítes estáveis de contexto, orçamento, classificação ou métricas.

Fotografia do delta efetivamente revisado, SHA-256:

```text
589ce0261f8b58a55b6809e109405e3bdb0941dc164bab919f93889fc95880fb  scripts/verify_evidence.py
f4632c325de6f18ca4c596807731a1ec82747566e4573371561a93b6a034a59b  tests/test_verify_evidence.py
```

Compatibilidade delimitada: mantidos os formatos canônicos exercitados, separadores e SPEC emendada; nomes de arquivos contendo IDs não são usados para inferir vínculos. Não foi reivindicado suporte irrestrito a qualquer representação Markdown ou formato externo de tracker. O gerador usa o mesmo resolver e suas regressões passaram. Nenhuma regressão relevante identificada no delta.

| Achado | Disposição atual independente |
|---|---|
| CODE-01, S2 | **Fechado.** Casos originais e variantes bloqueiam; referências válidas e emendadas passam; regressões impactadas aprovadas. |
| CODE-02, S3 | **Fechado.** Regeneração agora conferida independentemente, com trailers atuais e ausência de lacunas no derivado e no resultado em memória. |

**Nova decisão de Code Review: Approved (Aprovado) para a entrega previamente revisada incorporando o delta identificado pelos hashes acima.** Esta decisão substitui a rejeição anterior quanto aos dois achados, após a validação efetiva da correção; não condiciona aprovação a trabalho futuro nem concede exceção. Não houve nova auditoria global: foi reavaliado o delta dos achados da revisão completa anterior.

Autoridade conferida por coerência com SPEC-006 Approved revisão 2, ADR-001 aceita, atribuição e autorização atual da TASK-006-03. Os hashes identificam os arquivos examinados e os vínculos atuais; não certificam assinatura ou aprovação externa. Permanecem os limites documentados de integração, execução remota e observação sintética. A decisão permite o próximo encaminhamento de entrega aplicável, sem conceder release, produção, push ou merge. Atualizar derivados/checkpoint após incorporar este adendo compete ao executor. O revisor escreveu somente este adendo, sem implementar ou alterar TASK, QA, VR, matriz ou commits.
