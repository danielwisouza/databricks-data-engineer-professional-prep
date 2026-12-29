# Gabarito comentado

### P08-01 — A
**Spark UI e métricas de shuffle/skew.**

Spark UI mostra stages, tarefas, shuffle, spill e distribuição de duração. Use para localizar gargalo antes de mudar configurações.

### P08-02 — D
**Logs do executor, stack trace e métricas do stage afetado.**

Driver coordena a execução e logs indicam falhas de planejamento e aplicação; logs de executores ajudam tarefas distribuídas e memória. Relacione horário, erro e contexto.

### P08-03 — C
**Comparar query profiles e métricas de arquivos/bytes lidos.**

Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis.

### P08-04 — C
**Repair run com tarefas necessárias, após corrigir causa e validar idempotência.**

Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.

### P08-05 — D
**Reparar/reexecutar com parâmetro de data definido e escrita idempotente.**

Parâmetros permitem reprocessar janela específica sem edição do código. Registre valores efetivos e valide dependências e side effects.

### P08-06 — C
**Evento da atualização e regra específica com métricas/erro.**

Correlacione event logs, detalhes da atualização e Spark UI para localizar falha de flow ou expectativa. Diferencie erro de dados e infraestrutura.

### P08-07 — C
**databricks bundle validate -t dev e revisão de mudanças.**

Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload.

### P08-08 — D
**Variáveis e overrides por target com código comum.**

Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos.

### P08-09 — C
**Branches, pull request, testes e deploy a partir de código versionado.**

Git folders integram controle de versão de notebooks/código. Use revisão e automação para testes e deploy; evite alterações manuais divergentes.

### P08-10 — C
**Restaurar código aprovado e avaliar impacto/recuperação dos dados separadamente.**

Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura.

### P08-11 — A
**Spark UI mostra stages, tarefas, shuffle, spill e distribuição de duração. Use para localizar gargalo antes de mudar configurações.**

Spark UI mostra stages, tarefas, shuffle, spill e distribuição de duração. Use para localizar gargalo antes de mudar configurações.

### P08-12 — D
**Driver coordena a execução e logs indicam falhas de planejamento e aplicação; logs de executores ajudam tarefas distribuídas e memória. Relacione horário, erro e contexto.**

Driver coordena a execução e logs indicam falhas de planejamento e aplicação; logs de executores ajudam tarefas distribuídas e memória. Relacione horário, erro e contexto.

### P08-13 — B
**Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis.**

Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis.

### P08-14 — D
**Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.**

Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.

### P08-15 — B
**Parâmetros permitem reprocessar janela específica sem edição do código. Registre valores efetivos e valide dependências e side effects.**

Parâmetros permitem reprocessar janela específica sem edição do código. Registre valores efetivos e valide dependências e side effects.

### P08-16 — B
**Correlacione event logs, detalhes da atualização e Spark UI para localizar falha de flow ou expectativa. Diferencie erro de dados e infraestrutura.**

Correlacione event logs, detalhes da atualização e Spark UI para localizar falha de flow ou expectativa. Diferencie erro de dados e infraestrutura.

### P08-17 — C
**Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload.**

Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload.

### P08-18 — C
**Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos.**

Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos.

### P08-19 — A
**Git folders integram controle de versão de notebooks/código. Use revisão e automação para testes e deploy; evite alterações manuais divergentes.**

Git folders integram controle de versão de notebooks/código. Use revisão e automação para testes e deploy; evite alterações manuais divergentes.

### P08-20 — A
**Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura.**

Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura.

### P08-21 — C
**Identificar stage dominante e comparar bytes de shuffle.**

Spark UI mostra stages, tarefas, shuffle, spill e distribuição de duração. Use para localizar gargalo antes de mudar configurações. A evidência proposta é: Identificar stage dominante e comparar bytes de shuffle.

### P08-22 — B
**Localizar erro correspondente à tarefa e horário.**

Driver coordena a execução e logs indicam falhas de planejamento e aplicação; logs de executores ajudam tarefas distribuídas e memória. Relacione horário, erro e contexto. A evidência proposta é: Localizar erro correspondente à tarefa e horário.

### P08-23 — B
**Registrar baseline e comparação após ajuste.**

Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis. A evidência proposta é: Registrar baseline e comparação após ajuste.

### P08-24 — A
**Simular falha em último step e confirmar execução reparada.**

Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG. A evidência proposta é: Simular falha em último step e confirmar execução reparada.

### P08-25 — A
**Testar janela isolada e verificar que dias vizinhos não mudaram.**

Parâmetros permitem reprocessar janela específica sem edição do código. Registre valores efetivos e valide dependências e side effects. A evidência proposta é: Testar janela isolada e verificar que dias vizinhos não mudaram.

### P08-26 — D
**Reproduzir com registro sintético inválido e identificar regra.**

Correlacione event logs, detalhes da atualização e Spark UI para localizar falha de flow ou expectativa. Diferencie erro de dados e infraestrutura. A evidência proposta é: Reproduzir com registro sintético inválido e identificar regra.

### P08-27 — A
**Validar bundle no target de desenvolvimento sem executar em produção.**

Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload. A evidência proposta é: Validar bundle no target de desenvolvimento sem executar em produção.

### P08-28 — C
**Verificar resolução das variáveis para cada target.**

Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos. A evidência proposta é: Verificar resolução das variáveis para cada target.

### P08-29 — A
**Simular PR com teste falhando e confirmar bloqueio.**

Git folders integram controle de versão de notebooks/código. Use revisão e automação para testes e deploy; evite alterações manuais divergentes. A evidência proposta é: Simular PR com teste falhando e confirmar bloqueio.

### P08-30 — B
**Em laboratório, reproduzir alteração, recuperar e reconciliar dados.**

Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura. A evidência proposta é: Em laboratório, reproduzir alteração, recuperar e reconciliar dados.
