# Runbook proposto
- Sinal: atraso de carga, falha de tarefa, expectativa violada, custo por unidade ou divergência de reconciliação.
- Triagem: identifique execução, task/flow, timestamps, quantidade; consulte event log/Spark UI/query profile/system tables quando permitido.
- Correção: aplique patch em branch de teste, valide código e reprocessamento idempotente, revise impacto antes de reparar.
- Recuperação: confirmar chaves, total, freshness e ausência de duplicatas; registrar incidentes e resultado.
- Dados sensíveis: não copie dados reais para código, logs de compartilhamento ou Git.
