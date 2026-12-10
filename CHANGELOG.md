# Changelog

Todas as mudanças relevantes deste projeto serão documentadas neste arquivo.
O formato segue os princípios de Keep a Changelog e o versionamento seguirá
Semantic Versioning a partir da estabilização da API documental.

## [Não lançado]

## [0.1.0-alpha.1]

Pré-release experimental autorizada para GitHub Releases, condicionada aos quality gates aprovados. A versão estável 1.0 permanece futura.

### Adicionado

- Eficiência como requisito não funcional: agente único por padrão, modelo proporcional, execução por unidade sem franquia observável e avaliação local de limites operacionais e saldo informado no utilitário de orçamento.
- Modos FAST, STANDARD e FULL por adesão, skill universal e política de autonomia da ADR-001.
- Classificação local, índice incremental, checkpoint, avaliação de orçamento e comparação estruturada de evidências. Configuração de CI para validar o framework.
- Contrato pós-release, avaliação de eficiência e migração com preservação das referências históricas.


- Estrutura operacional do framework com entradas para agentes de IA.
- Documentação modular de adoção, arquitetura, agentes, workflows e governança.
- Contratos dos papéis centrais do ciclo SDD.
- Templates de PROJECT, TASK, ADR, revisão e conhecimento.
- Catálogos versionáveis para specs, tasks, reviews, ADRs e knowledge.
- Padrões de UX/UI, acessibilidade, testes, QA e quality gates.

### Alterado

- Estado do projeto explicitado como pré-1.0 em desenvolvimento ativo.
- Fluxo de entrega expandido com discovery, design, validação e evidências.

### Corrigido

- Verificação FULL rejeita referências SPEC/AC malformadas sem truncar identificadores ou inferir vínculos de nomes de arquivos; mantém referências canônicas e SPECs emendadas.
