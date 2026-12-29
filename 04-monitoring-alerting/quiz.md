# Questões originais — módulo 04

30 questões de múltipla escolha (10 casos, 10 conceitos, 10 validações). Responda antes de abrir o gabarito.

### P04-01
O gerente quer consumo por workload e período. Qual fonte central governada?
- A. Logs de um único driver.
- B. Um print da página inicial do workspace.
- C. Contagem de linhas em uma tabela Bronze.
- D. system.billing.usage e dimensões relevantes de pricing/compute.

### P04-02
É preciso investigar qual principal efetuou determinada alteração de configuração. Qual fonte revisar?
- A. Tabelas de auditoria do schema system.access com filtros de tempo e ação.
- B. O histórico local do Excel.
- C. Métricas de memória do executor.
- D. Apenas a camada Gold.

### P04-03
O time quer identificar jobs com aumento de duração semanal. Qual método?
- A. Analisar só o job que executou por último.
- B. Consultar histórico de execução do Lakeflow, agrupar por job e comparar períodos.
- C. Medir tamanho da pasta do projeto.
- D. Excluir execuções que falharam sem justificar.

### P04-04
Uma automação precisa coletar status de 200 jobs sem abrir a UI. Qual solução?
- A. Compartilhar PAT pessoal no repositório.
- B. Consultar Jobs API/CLI/SDK com paginação e identidade autorizada.
- C. Copiar telas manualmente.
- D. Consultar uma tabela sem relação com jobs.

### P04-05
Uma pipeline passou a descartar muitas linhas após mudança de regra. Onde investigar?
- A. Excluir toda tabela para refazer.
- B. Event logs e métricas de expectations da atualização.
- C. Somente logs de autenticação de usuário.
- D. Preço de DBU sem detalhes de pipeline.

### P04-06
A equipe quer aviso quando atraso de ingestão ultrapassa 30 minutos. Qual alarme?
- A. Notificar a cada linha nova.
- B. Enviar alerta apenas quando usuário lembrar.
- C. Usar alerta sem consulta ou referência temporal.
- D. Consulta de freshness com limiar de 30 min, agenda e notificação.

### P04-07
O consumo diário aumentou, mas quantidade de dados também mudou. Qual métrica complementa o custo total?
- A. Tempo de digitação do analista.
- B. Quantidade de tabelas no catálogo.
- C. Custo por unidade processada em janelas equivalentes.
- D. Somente número de usuários do workspace.

### P04-08
O time deseja aviso quando uma tarefa crítica falha e outra equipe precisa atuar. Qual configuração?
- A. Alterar dados manualmente sem diagnóstico.
- B. Enviar todas as mensagens a todos os usuários.
- C. Avisar apenas quando o job termina com sucesso.
- D. Notificação de falha na tarefa/job com canal e responsável definidos.

### P04-09
Um job consta succeeded, porém dashboard está com dados antigos. Qual indicador faltou?
- A. RAM instalada no computador.
- B. Somente estado final do job.
- C. Número total de notebooks.
- D. Freshness do dado e validação da carga esperada.

### P04-10
Uma falha recorrente gera alertas, mas ninguém sabe o que fazer. Qual melhoria?
- A. Aumentar frequência de mensagens indiscriminadamente.
- B. Desligar alerta sem investigar.
- C. Runbook com triagem, responsáveis, evidências e critérios de recuperação.
- D. Reiniciar tudo com privilégios de administrador.

### P04-11
Qual descrição técnica corresponde melhor a Billing system tables?
- A. Notificações de tarefas/jobs podem alertar falhas, duração e status. A configuração deve indicar responsável e procedimento de resposta.
- B. Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.
- C. Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.
- D. O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.

### P04-12
Qual descrição técnica corresponde melhor a Audit and access?
- A. O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.
- B. System tables de auditoria registram eventos de acesso e administração de acordo com escopo e retenção disponíveis.
- C. Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.
- D. Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis.

### P04-13
Qual descrição técnica corresponde melhor a Lakeflow system tables?
- A. O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.
- B. Tabelas de sistema de Lakeflow permitem examinar histórico de jobs e tarefas, identificadores, estados e duração conforme esquema disponível.
- C. APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros.
- D. Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.

### P04-14
Qual descrição técnica corresponde melhor a Jobs API e CLI?
- A. APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros.
- B. System tables de auditoria registram eventos de acesso e administração de acordo com escopo e retenção disponíveis.
- C. Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade.
- D. Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.

### P04-15
Qual descrição técnica corresponde melhor a Event logs?
- A. Notificações de tarefas/jobs podem alertar falhas, duração e status. A configuração deve indicar responsável e procedimento de resposta.
- B. Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.
- C. APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros.
- D. Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.

### P04-16
Qual descrição técnica corresponde melhor a Alertas de dados?
- A. Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.
- B. Tabelas de sistema de Lakeflow permitem examinar histórico de jobs e tarefas, identificadores, estados e duração conforme esquema disponível.
- C. Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis.
- D. Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade.

### P04-17
Qual descrição técnica corresponde melhor a Alertas de custo?
- A. Crie alertas baseados em consumo comparável, tags, janela e limiares; diferencie crescimento de volume de regressão de eficiência.
- B. System tables de auditoria registram eventos de acesso e administração de acordo com escopo e retenção disponíveis.
- C. Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis.
- D. Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.

### P04-18
Qual descrição técnica corresponde melhor a Notificações de jobs?
- A. Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade.
- B. APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros.
- C. Notificações de tarefas/jobs podem alertar falhas, duração e status. A configuração deve indicar responsável e procedimento de resposta.
- D. System tables de auditoria registram eventos de acesso e administração de acordo com escopo e retenção disponíveis.

### P04-19
Qual descrição técnica corresponde melhor a SLA e freshness?
- A. O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.
- B. Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade.
- C. Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.
- D. Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.

### P04-20
Qual descrição técnica corresponde melhor a Runbook?
- A. Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.
- B. O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.
- C. Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis.
- D. Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade.

### P04-21
Qual evidência de laboratório é mais diretamente adequada para validar Billing system tables?
- A. Comparar agregados por período e unidade de consumo.
- B. Testar paginação e distinguir execução falha de erro na chamada.
- C. Localizar identidade, horário e ação auditada.
- D. Correlacionar atualização, rule e quantidade de violações.

### P04-22
Qual evidência de laboratório é mais diretamente adequada para validar Audit and access?
- A. Comparar consumo absoluto e normalizado para duas cargas.
- B. Localizar identidade, horário e ação auditada.
- C. Executar simulação e verificar recuperação e registro do incidente.
- D. Comparar agregados por período e unidade de consumo.

### P04-23
Qual evidência de laboratório é mais diretamente adequada para validar Lakeflow system tables?
- A. Comparar consumo absoluto e normalizado para duas cargas.
- B. Verificar timestamp máximo de origem e destino em janela acordada.
- C. Calcular duração mediana por job em dois períodos comparáveis.
- D. Simular atraso e confirmar que condição dispara, depois normalizar.

### P04-24
Qual evidência de laboratório é mais diretamente adequada para validar Jobs API e CLI?
- A. Verificar timestamp máximo de origem e destino em janela acordada.
- B. Calcular duração mediana por job em dois períodos comparáveis.
- C. Testar paginação e distinguir execução falha de erro na chamada.
- D. Localizar identidade, horário e ação auditada.

### P04-25
Qual evidência de laboratório é mais diretamente adequada para validar Event logs?
- A. Correlacionar atualização, rule e quantidade de violações.
- B. Forçar uma falha controlada e confirmar a notificação.
- C. Comparar agregados por período e unidade de consumo.
- D. Testar paginação e distinguir execução falha de erro na chamada.

### P04-26
Qual evidência de laboratório é mais diretamente adequada para validar Alertas de dados?
- A. Simular atraso e confirmar que condição dispara, depois normalizar.
- B. Comparar agregados por período e unidade de consumo.
- C. Correlacionar atualização, rule e quantidade de violações.
- D. Verificar timestamp máximo de origem e destino em janela acordada.

### P04-27
Qual evidência de laboratório é mais diretamente adequada para validar Alertas de custo?
- A. Comparar consumo absoluto e normalizado para duas cargas.
- B. Executar simulação e verificar recuperação e registro do incidente.
- C. Verificar timestamp máximo de origem e destino em janela acordada.
- D. Forçar uma falha controlada e confirmar a notificação.

### P04-28
Qual evidência de laboratório é mais diretamente adequada para validar Notificações de jobs?
- A. Calcular duração mediana por job em dois períodos comparáveis.
- B. Testar paginação e distinguir execução falha de erro na chamada.
- C. Forçar uma falha controlada e confirmar a notificação.
- D. Correlacionar atualização, rule e quantidade de violações.

### P04-29
Qual evidência de laboratório é mais diretamente adequada para validar SLA e freshness?
- A. Verificar timestamp máximo de origem e destino em janela acordada.
- B. Executar simulação e verificar recuperação e registro do incidente.
- C. Localizar identidade, horário e ação auditada.
- D. Comparar consumo absoluto e normalizado para duas cargas.

### P04-30
Qual evidência de laboratório é mais diretamente adequada para validar Runbook?
- A. Verificar timestamp máximo de origem e destino em janela acordada.
- B. Executar simulação e verificar recuperação e registro do incidente.
- C. Calcular duração mediana por job em dois períodos comparáveis.
- D. Forçar uma falha controlada e confirmar a notificação.
