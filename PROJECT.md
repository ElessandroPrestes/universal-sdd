# Estado do Projeto Universal SDD

## Estado atual

| Campo | Valor |
|---|---|
| Produto | Universal SDD Framework (USF) |
| Versão e status | Rascunho de desenvolvimento pré-1.0; em desenvolvimento ativo |
| Entrega autorizada | Pré-release experimental `v0.1.0-alpha.1`, GitHub Releases; publicação autorizada pelo mantenedor condicionada aos quality gates, sem promoção a 1.0 |
| Runtime e dependências | Núcleo Markdown. Ferramentas opcionais usam Git e Python 3.10+; verificador YAML usa PyYAML |
| Resultado principal | Requisitos aprovados tornam-se implementação rastreável e evidências de qualidade reprodutíveis |

## Hierarquia canônica

1. A especificação autorizada conforme o modo é a linha de base de aceitação para uma mudança ativa.
2. Este índice e seus módulos de estado do projeto vinculados registram o estado atual canônico.
3. O conteúdo do repositório e as evidências de QA demonstram o comportamento entregue.
4. Resolva divergências como defeito, mudança de escopo ou dívida de documentação.

## Índice de contexto

Use `knowledge/INDEX.md` para selecionar um módulo. Não carregue todos os módulos; siga o pacote de fases em `docs/context-budget.md` e as referências (`Refs:`) da SPEC ativa.

| Módulo | Cobertura do estado atual |
|---|---|
| `knowledge/modules/framework-overview.md` | Domínio, usuários, resultado, versão, runtime, dependências, tecnologias excluídas |
| `knowledge/modules/governance-and-structure.md` | Responsabilidades do repositório e arquitetura modular de documentos |
| `knowledge/modules/delivery-and-quality.md` | UX, acessibilidade, QA, segurança, entrega e limitações conhecidas |

## Documentos autoritativos do framework

| Necessidade | Fonte |
|---|---|
| Definição do framework | `UNIVERSAL_SDD_FRAMEWORK.md` |
| Protocolo de sessão | `AGENTS.md` e arquivos de entrada de IA |
| Papéis e fluxo de trabalho | `agents/` e `workflows/` |
| Práticas normativas | `standards/` |
| Registros de mudança | `specs/`, `tasks/`, `reviews/`, `adr/` |
| Artefatos reutilizáveis | `templates/`, `knowledge/`, `profiles/`, `docs/` |

## Política ativa deste repositório

Fluxo adaptativo. O mantenedor autoriza produto, arquitetura, alterações normativas e releases. A concessão da SPEC-006 abrange implementação local das quatro etapas. Qualquer outra demanda requer autorização própria ou política prévia documentada. Use revisão independente para STANDARD e FULL. O repositório não concede acesso operacional a produção.

## Migração

Adotantes existentes podem manter um `PROJECT.md` monolítico enquanto criam módulos e um índice incrementalmente. Nenhum caminho de arquivo existente é removido ou renomeado.
