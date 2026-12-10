# QA-Verifier workflow

## Purpose

QA-Verifier is the mandatory comparison step between QA and Code Review. It
tests traceability, not product behavior: it compares the authorized structured
acceptance-criterion contract to the structured QA-evidence contract. It never
marks an inferred or prose-only result as passing.

## Inputs

- the authorized source and its assigned work: a versioned ticket for FAST, an
  approved SPEC with an assigned plan item for consolidated STANDARD, or an
  approved SPEC and assigned TASK for FULL and the legacy feature workflow;
- the source criteria in YAML with `id`, `preconditions`, `action`,
  `expected_result`, and `evidence_type`;
- structured QA evidence with one result for each criterion ID, as defined by
  the QA-evidence contract;
- authorized exceptions, if any.

Structured QA evidence must follow `templates/QA_EVIDENCE_TEMPLATE.md`.
QA-Verifier produces its verification report using `templates/VERIFICATION_REPORT_TEMPLATE.md`.
With this contract in place, QA-Verifier is operational and issues passing results
when all applicable criteria are verified without open findings.

## Comparison

For every applicable source criterion, QA-Verifier verifies that:

1. the criterion ID appears exactly once in QA evidence;
2. the evidence result is passing or has an authorized exception;
3. the evidence identifies how the preconditions, action, and expected result
   were verified; and
4. no QA-evidence criterion refers to an unknown or superseded source criterion.

## Output

Produce a reproducible verification report based on
`templates/VERIFICATION_REPORT_TEMPLATE.md` containing the source revision and
assignment references for the selected workflow, evidence locations, execution context, timestamp, and one entry per
criterion. Classify every unresolved item as one of:

- **missing:** no QA evidence exists for an applicable criterion;
- **unmapped:** evidence cannot be linked exactly to one criterion ID;
- **failed:** linked evidence records a failed result;
- **ambiguous:** the criterion or evidence lacks enough structured detail to
  establish the required verification.

## Gate and handoff

QA-Verifier runs after QA evidence is collected and before Code Review. Any
missing, unmapped, failed, or ambiguous item is a blocking Gate 3 finding. The
QA Agent returns those findings to implementation, QA, or the SPEC-amendment
protocol as appropriate. Only a report with no applicable open finding, or an
authorized exception recorded under `standards/quality-gates.md`, permits Code
Review to begin.

## Execução por atribuição

No FULL e no fluxo anterior, use a SPEC aprovada e a TASK atribuída. No FAST, o ticket autorizado contém a especificação mínima. No STANDARD consolidado, cada critério identifica o item do plano e o executor na própria SPEC. Use a origem vigente e a política de risco antes da implementação. Um vínculo válido demonstra rastreabilidade e continua sujeito aos demais controles do [Portão 3](../standards/quality-gates.md).

A verificação local usa Python 3.9+ e PyYAML 6.x. Na raiz do projeto, forneça o caminho da evidência e o SHA-256 da fonte que o responsável identificou no registro de aprovação. Obtenha o digest desse registro independentemente da evidência apresentada pelo executor.

```sh
python3 scripts/verify_evidence.py reviews/resultado.md --approved-sha256 "$DIGEST_APROVADO"
```

1. Registre na tabela de metadados da origem `ID` e `Status` com valor `Approved`. No ticket FAST inclua `Mode` com valor `FAST`, `Objective`, `Scope` e `Authorization` com a referência da política ou decisão humana. No STANDARD use `Mode` com valor `STANDARD`. Na SPEC ou ticket, use os critérios do [template canônico](../templates/SPEC_TEMPLATE.md). No STANDARD acrescente `plan_item` e `assigned_to` a cada critério YAML.
2. Na evidência, registre `Mode`, `Source-ID`, `Source` (arquivo relativo à raiz) e `Revision` (SHA-256 da origem). Em STANDARD, inclua a linha `Item` com o valor de `plan_item` atribuído. Em FULL, inclua `TASK` com o ID, `Task-File` com o caminho da TASK e `Task-Revision` com seu SHA-256. Passe também `--approved-task-sha256 "$DIGEST_DA_ATRIBUICAO"` com a revisão fornecida pela autoridade de atribuição. Uma mudança posterior na TASK requer nova conferência do vínculo. Seus metadados `Refs:` devem conter exatamente a SPEC e todos os critérios atribuídos. Uma cópia local identificada de um ticket permite a mesma verificação offline.
3. Preencha cada bloco de `templates/QA_EVIDENCE_TEMPLATE.md`. Use `execution_type` compatível com o tipo de evidência do critério, data ISO, resultado observado e arquivo local de evidência não vazio. Um teste automatizado também exige seu comando de reprodução. Conserve apenas artefatos sanitizados. A ferramenta lê blocos YAML simples e rejeita chaves duplicadas, aliases e vínculos fora da raiz.
4. Confira o relatório JSON. Código 0 indica registros completos e vinculados para a atribuição consultada. Código 1 bloqueia a verificação. Sem evidência independente de comportamento, QA não pode aceitar a entrega. A CLI confere estrutura, vínculo e presença do artefato. O revisor compara resultados reais, adequação do teste e autorização. Exceções e registros históricos com formatos anteriores recebem verificação humana explícita conforme `templates/VERIFICATION_REPORT_TEMPLATE.md`.

Vários itens de um plano ou TASKs exigem cobertura conjunta de todos os critérios para aceitar a entrega inteira. Conserve cada decisão junto da evidência e da atribuição correspondente.
