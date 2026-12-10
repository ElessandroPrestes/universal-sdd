# Avaliação por entrega aceita

Defina projeto, período, moeda, versão, modo, população e unidade antes da coleta. Use uma linha por tarefa encerrada, com PR associado quando houver e janela de observação definida. Registre tentativas, bloqueios e trabalho rejeitado no mesmo período. Preserve a origem dos contadores (medido, estimado, indisponível). Converta cache e raciocínio segundo a semântica do provedor para evitar dupla contagem.

| Métrica | Coleta e cálculo para a população | Limite de interpretação |
|---|---|---|
| Tokens per Task | Soma de entrada + saída acumuladas / tarefas encerradas | Contagens indisponíveis tornam a cobertura parcial |
| Tokens per Accepted PR | Tokens de todas as tentativas da coorte / PRs distintos aceitos | Uma tarefa pode compartilhar PR; fixar regra de atribuição entre períodos |
| Cost per Task | Soma de cobranças atribuídas na mesma moeda / tarefas encerradas | Distinguir fatura e projeção por tabela de preços |
| Context Reuse Rate | Consultas atendidas por contexto previamente validado / consultas elegíveis | Hash válido não comprova utilidade semântica |
| Duplicate Read Rate | Leituras repetidas do mesmo trecho e revisão sem justificativa / leituras registradas | Instrumentação precisa identificar trecho e motivo |
| Cache Hit Rate | Tokens de entrada atendidos por cache / tokens de entrada elegíveis medidos | Denominador varia entre provedores |
| Human Interventions | Contagem de decisões/interrupções humanas por tarefa | Separar aprovação prevista de retrabalho |
| First Pass Success Rate | Entregas aceitas na primeira submissão / entregas submetidas | Tentativas precisam de ID estável |
| Rework Rate | Entregas devolvidas para correção / entregas submetidas | Excluir novo escopo autorizado |
| Regression Rate | Releases observados com regressão confirmada / releases com janela completa | Depende de volume e cobertura de observação |
| Lead Time | Duração entre autorização e aceitação por tarefa; resumir mediana em horas | Registrar fila e fuso horário |
| Quality Gate Success Rate | Execuções de gate aprovadas / execuções concluídas | Separar tentativas, exceções e gates inaplicáveis |

Reporte valores ausentes como indisponíveis. Acompanhe amostra, cobertura e denominador com cada taxa. Um período sem PRs aceitos não tem custo em tokens por PR aceito calculável.

## Experimento reproduzível

1. Congele a base Git, uma correção de ordenação com teste falho, uma funcionalidade de dois módulos com contrato compatível e uma alteração de autorização com critério de negação. Registre a política e os critérios idênticos para os dois braços. Use os mesmos snapshots de entrada e os mesmos comandos de aceitação.
2. Em duas cópias isoladas da mesma base execute cada demanda pelo fluxo de funcionalidade legado e pelo fluxo adaptativo. Fixe executor, modelo, ferramentas e cache inicial. Alterne a ordem entre repetições. Para o segundo ticket no mesmo módulo, preserve o índice válido dentro de cada braço. Repita com uma mudança de branch e com interrupção antes do QA.
3. Use a suíte local para reproduzir as decisões e as falhas de contrato: `python3 -m unittest discover -s tests`. Ela fornece fixtures determinísticas de classificação, Git, retomada, orçamento e evidência. Registre contadores e duração observados em execução real separadamente dos dados sintéticos.
4. Peça ao mesmo processo independente que aplique os critérios e a janela de regressão. Compare tokens e custo por entrega aceita, intervenções, falhas e reaberturas. Apresente distribuições, quantidade de tentativas e dados ausentes. Os testes do framework demonstram comportamentos e limites. O experimento com entregas reais depende de um executor instrumentado.

## Agregação local

Grave um array JSON com uma linha lógica por tarefa encerrada em um braço do experimento e rode `python3 scripts/metrics.py coorte.json --source fixture`. Para um relatório real, escolha measured ou estimated e separe arquivos por origem, moeda e período. Use null ou omita contadores ausentes. A saída inclui cobertura observada. Para tokens por PR aceito, informe accepted_pr em todas as tarefas (null para entrega sem aceite) e todos os totais de tokens, incluindo tentativas rejeitadas.

```json
[{"task":"exemplo","accepted_pr":"pr-1","tokens":2800,"cost":0.10,"human_interventions":1,"lead_hours":2,"reused":2,"eligible_reads":4,"duplicates":1,"reads":5,"cached_input":500,"cache_eligible_input":2000,"first_pass":1,"submitted":1,"returned":0,"gate_passes":3,"gate_runs":3,"observed_release":"v-teste","regression":false}]
```

Use observed_release e regression apenas para janelas concluídas. IDs repetidos de release com o mesmo resultado contam uma vez. O custo está na moeda informada pelo operador para a coorte.
