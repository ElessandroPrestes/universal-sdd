---
name: universal-sdd
description: Conduz tickets, bugs e funcionalidades em projetos que adotam o Universal SDD. Seleciona o modo pelo risco e vincula autorização, execução, verificação e evidências para revisão.
---

Leia os limites do AGENTS.md e o índice do PROJECT.md do projeto. Localize o ticket, a política autorizada e o último checkpoint válido. Um projeto sem adesão adaptativa segue seu workflow vigente.

1. Avalie as dimensões e os tipos de mudança do [roteiro de seleção](../../docs/workflows.md). Registre modo, justificativa e escopo no registro da demanda. Confira autoridade, critérios verificáveis, plano e dependências antes da primeira edição. Execute apenas o workflow escolhido.
2. Consulte o [pacote da fase](../../docs/context-budget.md). Busque símbolos e testes dos módulos afetados. Use agente único por padrão (Single-Agent First). Delegue somente por necessidade técnica registrada, com pergunta, limites, referências mínimas e orçamento conjunto; não delegue recursivamente por padrão. Preserve a revisão independente exigida pelo modo. Registre a transição quando acumular papéis.
3. Implemente unidades verificáveis. Reavalie risco ao descobrir dados, contratos, dependências ou impactos novos. Suspenda a ação afetada até obter a autorização necessária. Atualize o checkpoint após cada unidade ou interrupção.
4. Execute testes e gates aplicáveis, confira escopo e prepare evidências para o [QA-Verifier](../../workflows/verification.md). Encaminhe o diff, critérios, evidências e riscos para revisão independente. Registre indisponibilidade do revisor e mantenha pendente a decisão que depende dele.
5. Prepare o conteúdo do PR. Abrir PR, publicar, implantar ou agir em produção exige integração disponível e permissão própria. Após release autorizado, use o plano de observação do adotante.

Eficiência é transversal aos passos: selecione modelo e raciocínio proporcionais ao risco e à complexidade entre as opções disponíveis, registre a escolha e escale após insuficiência demonstrada. Se o cliente não permitir seleção, registre essa limitação. Antes de executar, delimite uma unidade e os limites de pesquisa, ferramentas, retentativas e expansão no registro existente. Use scripts para operações mecânicas. Reutilize contexto e evidências válidos, atualizando apenas o delta impactado. Confira a franquia somente quando houver acesso programático; sem esse acesso, conclua uma unidade, valide, grave checkpoint e encerre. Siga as recomendações do avaliador de orçamento e interrompa loops sem evidência nova. Nenhum orçamento concede expansão de escopo ou dispensa gates.
