# Módulo 04 — Monitoring and Alerting (10%)

## Objetivo
Praticar decisões de engenharia de dados em cenário produtivo. Use o guia e a documentação para verificar restrições específicas do runtime/edição.

- [Guia oficial Professional — 09/10/2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf)
- [Referência técnica](https://docs.databricks.com/aws/en/admin/system-tables/)

## Teoria e situações de produção

### 1. Billing system tables
Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.

**Decisão prática:** O gerente quer consumo por workload e período. Qual fonte central governada? system.billing.usage e dimensões relevantes de pricing/compute.

**Como comprovar:** Comparar agregados por período e unidade de consumo.

### 2. Audit and access
System tables de auditoria registram eventos de acesso e administração de acordo com escopo e retenção disponíveis.

**Decisão prática:** É preciso investigar qual principal efetuou determinada alteração de configuração. Qual fonte revisar? Tabelas de auditoria do schema system.access com filtros de tempo e ação.

**Como comprovar:** Localizar identidade, horário e ação auditada.

### 3. Lakeflow system tables
Tabelas de sistema de Lakeflow permitem examinar histórico de jobs e tarefas, identificadores, estados e duração conforme esquema disponível.

**Decisão prática:** O time quer identificar jobs com aumento de duração semanal. Qual método? Consultar histórico de execução do Lakeflow, agrupar por job e comparar períodos.

**Como comprovar:** Calcular duração mediana por job em dois períodos comparáveis.

### 4. Jobs API e CLI
APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros.

**Decisão prática:** Uma automação precisa coletar status de 200 jobs sem abrir a UI. Qual solução? Consultar Jobs API/CLI/SDK com paginação e identidade autorizada.

**Como comprovar:** Testar paginação e distinguir execução falha de erro na chamada.

### 5. Event logs
Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.

**Decisão prática:** Uma pipeline passou a descartar muitas linhas após mudança de regra. Onde investigar? Event logs e métricas de expectations da atualização.

**Como comprovar:** Correlacionar atualização, rule e quantidade de violações.

### 6. Alertas de dados
Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade.

**Decisão prática:** A equipe quer aviso quando atraso de ingestão ultrapassa 30 minutos. Qual alarme? Consulta de freshness com limiar de 30 min, agenda e notificação.

**Como comprovar:** Simular atraso e confirmar que condição dispara, depois normalizar.

### 7. Alertas de custo
Crie alertas baseados em consumo comparável, tags, janela e limiares; diferencie crescimento de volume de regressão de eficiência.

**Decisão prática:** O consumo diário aumentou, mas quantidade de dados também mudou. Qual métrica complementa o custo total? Custo por unidade processada em janelas equivalentes.

**Como comprovar:** Comparar consumo absoluto e normalizado para duas cargas.

### 8. Notificações de jobs
Notificações de tarefas/jobs podem alertar falhas, duração e status. A configuração deve indicar responsável e procedimento de resposta.

**Decisão prática:** O time deseja aviso quando uma tarefa crítica falha e outra equipe precisa atuar. Qual configuração? Notificação de falha na tarefa/job com canal e responsável definidos.

**Como comprovar:** Forçar uma falha controlada e confirmar a notificação.

### 9. SLA e freshness
O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.

**Decisão prática:** Um job consta succeeded, porém dashboard está com dados antigos. Qual indicador faltou? Freshness do dado e validação da carga esperada.

**Como comprovar:** Verificar timestamp máximo de origem e destino em janela acordada.

### 10. Runbook
Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis.

**Decisão prática:** Uma falha recorrente gera alertas, mas ninguém sabe o que fazer. Qual melhoria? Runbook com triagem, responsáveis, evidências e critérios de recuperação.

**Como comprovar:** Executar simulação e verificar recuperação e registro do incidente.

## Checklist
- [ ] Billing system tables
- [ ] Audit and access
- [ ] Lakeflow system tables
- [ ] Jobs API e CLI
- [ ] Event logs
- [ ] Alertas de dados
- [ ] Alertas de custo
- [ ] Notificações de jobs
- [ ] SLA e freshness
- [ ] Runbook

## Estudo
- [PowerPoint editável](study-guide.pptx)
- [PDF do módulo](study-guide.pdf)
- [Laboratório](lab.md)
- [30 questões](quiz.md)
- [Gabarito comentado](answers.md)
- Registre erros e progresso em docs/ antes de avançar.
