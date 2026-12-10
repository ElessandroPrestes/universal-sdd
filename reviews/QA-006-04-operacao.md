# Evidência de QA — TASK-006-04

| Campo | Valor |
|---|---|
| ID | QA-EVIDENCE-006-04 |
| Status | Complete (evidência por atribuição; aceitação global pendente) |
| Mode | FULL |
| Source-ID | SPEC-006 |
| Source | specs/SPEC-006-evolucao-adaptativa.md |
| Revision | ed5a5f9d565f9729e29abbc4c2e3e6f931f82013f10e8f1393dfe5df1501e429 |
| TASK | TASK-006-04 |
| Task-File | tasks/TASK-006-04-operacao.md |
| Task-Revision | 4097dcb73027a42bfcf19f05d4681805b9a135f3765458b7ae51b116150ca04e |
| Build / Commit | 6d01d74 e alterações locais documentadas na develop |
| Data de Execução | 2026-12-10 |
| Responsável | Executor documental; revisão QA independente em andamento |

Digests locais identificam as revisões examinadas, sem conferir autoridade por si próprios. Fontes de runtime e testes usadas pelo log de 11 testes da TASK-006-03 permanecem inalteradas. Nenhuma operação de produção ou notificação externa executada. A revisão independente está restrita a QA/consistência e não concede aprovação global de Code Review.

## AC-009

```yaml
criterion_id: AC-009
status: passed
execution_type: manual
execution_date: '2026-12-10'
verified_by: Agente revisor dedicado e independente, sem subdelegação; REVIEW-006
preconditions_met: true
action_taken: Revisar diff e contratos delimitados; conferir claims, gates, migração,
  métricas e observação; executar 18 testes focados, checker e matriz temporária.
observable_result: QA independente de consistência aprovado com ressalvas para AC-009.
  Dezoito testes passaram, checker sem achados e diff/matriz conferidos. Implementações,
  experimentos e integrações não demonstradas estão distinguidos. Cobertura global
  da SPEC e Code Review continuam pendentes.
reproducible_evidence:
  command: Comandos e fontes efetivamente examinados constam no relatório independente
    REVIEW-006.
  log_or_artifact: reviews/REVIEW-006-adaptativa.md
  details: Parecer independente Approved with remarks restrito a AC-009, com REV-01
    global aberto, REV-02 tratado pela consolidação local e REV-03 registrado como
    ressalva temporal dos logs. Não é aprovação de release, Code Review ou autoridade
    de hashes.
exception_ref: N/A
```

## AC-010

```yaml
criterion_id: AC-010
status: passed
execution_type: automated
execution_date: '2026-12-10'
verified_by: Executor em autoverificação local; log de teste reproduzível
preconditions_met: true
action_taken: Reutilizar test_legacy_project_can_opt_in_and_return_with_history_intact
  da execução válida dos 11 testes da TASK-006-03.
observable_result: Fixture conserva PROJECT monolítico e referências SPEC/TASK históricas,
  adota FAST/STANDARD e retorna à matriz original sem conversão obrigatória nem perda
  de evidências.
reproducible_evidence:
  command: python3 -B -m unittest discover -s tests -p 'test_verify_evidence.py' -v
  log_or_artifact: reviews/QA-006-03-quality.txt
  details: Log combinado de 11 testes OK, incluindo migração e métricas; fontes e
    dependências locais relevantes não mudaram. Logs e dados sintéticos não medem
    economia real de tokens.
exception_ref: N/A
```

## Operação reproduzida

A execução local calculou as taxas com `fractions.Fraction` e gravou os resultados em `reviews/QA-006-04-observacao.json`. Para reproduzir a conferência:

```sh
python3 -B - <<'CHECK'
import json
from pathlib import Path
from fractions import Fraction
r = json.loads(Path('reviews/QA-006-04-observacao.json').read_text())
for sample in r['observations']:
    enough = sample['requests'] >= r['min_requests']
    rate = Fraction(sample['errors'], sample['requests']) * 100
    expected = 'inconclusive' if not enough else 'regression' if rate >= r['error_threshold_percent'] else 'within_threshold'
    assert sample['observed_error_percent'] == rate
    assert sample['conclusion'] == expected
assert r['observations'][0]['incident'] == 'SIM-006-04'
assert r['observations'][1]['incident'] is None
print('Duas observações sintéticas conferidas: regressão e amostra insuficiente; nenhuma operação externa.')
CHECK
```

Esse procedimento valida a resposta documental em simulação. Coleta, abertura de incidentes e rollback automáticos continuam dependentes da integração do adotante. Não houve release para observar nesta unidade.

## Decisão local

AC-009 dispõe de parecer QA independente Approved with remarks em [REVIEW-006](REVIEW-006-adaptativa.md). A comparação estrutural da atribuição pode passar; isso não encerra a TASK nem libera Code Review global. REV-02 foi tratado nos registros QA/VR e matriz. REV-01 permanece aberto por falta de evidência da TASK-006-01; REV-03 conserva o caráter histórico dos logs anteriores. Não há exceções, aprovação de release ou autoridade de hashes concedidas pelo executor.

## Prontidão de entrega posterior

O candidato ed70f6d passou nos 36 testes locais. O [plano do Portão 4](RELEASE-006-readiness.md) registra No-go para distribuição por pendências operacionais e de autorização, sem alterar os resultados anteriores dos critérios de implementação. A observação foi apenas simulada; não houve release.

## Parecer de QA e entrega experimental consolidados

Versão proposta v0.1.0-alpha.1, GitHub Releases após gates, conforme diretrizes atuais. O [plano do Portão 4](RELEASE-006-readiness.md) consolida o parecer específico No-go para distribuição: as evidências técnicas válidas são favoráveis, mas não há CI remoto para o candidato final nem autorização de publicação. Nenhum teste válido foi repetido ou nova aprovação independente atribuída ao executor. Há comandos preparados para as autorizações, sem execução de commit/push/tag/release.

## Evidência remota posterior

O [CI remoto](https://github.com/ElessandroPrestes/universal-sdd/actions/runs/48666346433) passou no SHA final 5eee33a após push autorizado. [Metadados/jobs conferidos](QA-006-remote-ci.json) comprovam sucesso dos checks esperados; testes locais válidos não foram repetidos. O [plano atualizado](RELEASE-006-readiness.md) mantém No-go de distribuição somente até decisão Go e autorização específica do mantenedor para tag/publicação.

## Decisão de distribuição autorizada

O mantenedor autorizou explicitamente Go, commit/push necessários, tag anotada e publicação experimental, condicionados aos quality gates. O [plano vigente](RELEASE-006-readiness.md) consolida parecer QA favorável, sem novo defeito ou alteração funcional. O novo candidato documental somente será distribuído após CI aprovado no SHA exato. [Notas de versão](RELEASE-006-notes.md) registram as capacidades implementadas e as limitações alpha.
