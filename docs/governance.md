# Governança

## Linguagem normativa

- **DEVE / NÃO DEVE:** requisito obrigatório.
- **DEVERIA / NÃO DEVERIA:** padrão esperado, com justificativa para desvio.
- **PODE:** opção permitida.

## Autoridade e aprovação

Cada projeto adotante define em `PROJECT.md` quem pode aprovar produto,
arquitetura, segurança, design, QA e release. Uma aprovação registra identidade,
decisão, revisão do artefato e data.

Silêncio, ausência de comentário e saída gerada por IA não equivalem a aprovação
humana.

## Autonomia delegada

Uma política aprovada identifica responsável e autoridade, revisão, operações permitidas, módulos ou caminhos, classes de risco, critérios, gates, vigência e condições de interrupção. Na ausência dessa autorização, obtenha decisão específica antes de executar. Proteja a política, o registro autorizado e as verificações em branch protegida ou controle equivalente do adotante. Valide o diff contra a revisão aprovada. O executor não pode ampliar a própria permissão.

Descoberta de escopo adicional suspende a operação afetada. Registre o impacto e siga a mudança de escopo. No FAST, versione o ticket e obtenha autorização aplicável. Se o risco subir, migre para o registro do novo modo antes de continuar. Exceções, publicação, produção e rollback dependem das autoridades correspondentes.

## Mudanças no framework

Mudanças normativas devem incluir:

1. problema e usuários afetados;
2. proposta, alternativas e impacto de migração;
3. critérios de aceitação;
4. aprovação dos mantenedores;
5. atualização coordenada de documentos e changelog.

Mudanças arquiteturais usam ADR. Breaking changes exigem destaque e orientação
de migração. Antes da v1.0, a API documental pode evoluir, mas mudanças não devem
ser silenciosas.

## Exceções

Uma exceção identifica regra, motivo, impacto, mitigação, responsável, aprovador
e expiração. Ela não reescreve o resultado de um gate. Exceções expiradas devem
ser resolvidas ou renovadas explicitamente.

## Auditoria e retenção

Specs, tarefas, ADRs e reviews são versionados. Artefatos superseded permanecem
rastreáveis. Evidências externas devem ter localização estável, controle de
acesso e política de retenção compatível com o projeto.
