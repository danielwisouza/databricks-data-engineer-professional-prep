# Gabarito comentado

### P04-01 — D
**system.billing.usage e dimensões relevantes de pricing/compute.**

Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.

### P04-02 — A
**Tabelas de auditoria do schema system.access com filtros de tempo e ação.**

System tables de auditoria registram eventos de acesso e administração de acordo com escopo e retenção disponíveis.

### P04-03 — B
**Consultar histórico de execução do Lakeflow, agrupar por job e comparar períodos.**

Tabelas de sistema de Lakeflow permitem examinar histórico de jobs e tarefas, identificadores, estados e duração conforme esquema disponível.

### P04-04 — B
**Consultar Jobs API/CLI/SDK com paginação e identidade autorizada.**

APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros.

### P04-05 — B
**Event logs e métricas de expectations da atualização.**

Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.

### P04-06 — D
**Consulta de freshness com limiar de 30 min, agenda e notificação.**

Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade.

### P04-07 — C
**Custo por unidade processada em janelas equivalentes.**

Crie alertas baseados em consumo comparável, tags, janela e limiares; diferencie crescimento de volume de regressão de eficiência.

### P04-08 — D
**Notificação de falha na tarefa/job com canal e responsável definidos.**

Notificações de tarefas/jobs podem alertar falhas, duração e status. A configuração deve indicar responsável e procedimento de resposta.

### P04-09 — D
**Freshness do dado e validação da carga esperada.**

O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.

### P04-10 — C
**Runbook com triagem, responsáveis, evidências e critérios de recuperação.**

Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis.

### P04-11 — C
**Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.**

Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.

### P04-12 — B
**System tables de auditoria registram eventos de acesso e administração de acordo com escopo e retenção disponíveis.**

System tables de auditoria registram eventos de acesso e administração de acordo com escopo e retenção disponíveis.

### P04-13 — B
**Tabelas de sistema de Lakeflow permitem examinar histórico de jobs e tarefas, identificadores, estados e duração conforme esquema disponível.**

Tabelas de sistema de Lakeflow permitem examinar histórico de jobs e tarefas, identificadores, estados e duração conforme esquema disponível.

### P04-14 — A
**APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros.**

APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros.

### P04-15 — D
**Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.**

Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.

### P04-16 — D
**Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade.**

Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade.

### P04-17 — A
**Crie alertas baseados em consumo comparável, tags, janela e limiares; diferencie crescimento de volume de regressão de eficiência.**

Crie alertas baseados em consumo comparável, tags, janela e limiares; diferencie crescimento de volume de regressão de eficiência.

### P04-18 — C
**Notificações de tarefas/jobs podem alertar falhas, duração e status. A configuração deve indicar responsável e procedimento de resposta.**

Notificações de tarefas/jobs podem alertar falhas, duração e status. A configuração deve indicar responsável e procedimento de resposta.

### P04-19 — A
**O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.**

O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.

### P04-20 — C
**Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis.**

Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis.

### P04-21 — A
**Comparar agregados por período e unidade de consumo.**

Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada. A evidência proposta é: Comparar agregados por período e unidade de consumo.

### P04-22 — B
**Localizar identidade, horário e ação auditada.**

System tables de auditoria registram eventos de acesso e administração de acordo com escopo e retenção disponíveis. A evidência proposta é: Localizar identidade, horário e ação auditada.

### P04-23 — C
**Calcular duração mediana por job em dois períodos comparáveis.**

Tabelas de sistema de Lakeflow permitem examinar histórico de jobs e tarefas, identificadores, estados e duração conforme esquema disponível. A evidência proposta é: Calcular duração mediana por job em dois períodos comparáveis.

### P04-24 — C
**Testar paginação e distinguir execução falha de erro na chamada.**

APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros. A evidência proposta é: Testar paginação e distinguir execução falha de erro na chamada.

### P04-25 — A
**Correlacionar atualização, rule e quantidade de violações.**

Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes. A evidência proposta é: Correlacionar atualização, rule e quantidade de violações.

### P04-26 — A
**Simular atraso e confirmar que condição dispara, depois normalizar.**

Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade. A evidência proposta é: Simular atraso e confirmar que condição dispara, depois normalizar.

### P04-27 — A
**Comparar consumo absoluto e normalizado para duas cargas.**

Crie alertas baseados em consumo comparável, tags, janela e limiares; diferencie crescimento de volume de regressão de eficiência. A evidência proposta é: Comparar consumo absoluto e normalizado para duas cargas.

### P04-28 — C
**Forçar uma falha controlada e confirmar a notificação.**

Notificações de tarefas/jobs podem alertar falhas, duração e status. A configuração deve indicar responsável e procedimento de resposta. A evidência proposta é: Forçar uma falha controlada e confirmar a notificação.

### P04-29 — A
**Verificar timestamp máximo de origem e destino em janela acordada.**

O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte. A evidência proposta é: Verificar timestamp máximo de origem e destino em janela acordada.

### P04-30 — B
**Executar simulação e verificar recuperação e registro do incidente.**

Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis. A evidência proposta é: Executar simulação e verificar recuperação e registro do incidente.
