# Gabarito comentado

### P01-01 — B
**Empacotar módulos Python e declarar recursos em um bundle com targets separados.**

Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias.

### P01-02 — C
**Verificar dependências, versão Python e ambiente configurado na tarefa.**

Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.

### P01-03 — D
**Substituir pela função nativa e comparar plano e tempo.**

Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.

### P01-04 — B
**Auto Loader em uma streaming table com configuração de schema e estado.**

Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.

### P01-05 — D
**Materialized view com atualização planejada.**

Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.

### P01-06 — B
**AUTO CDC com sequência de negócio e SCD Type 2.**

AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.

### P01-07 — A
**Usar dependências, condições e For Each para o conjunto parametrizado.**

Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.

### P01-08 — D
**Serverless para a tarefa suportada, medindo custo e tempo total.**

A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.

### P01-09 — A
**Teste de schema e comparação de DataFrames representativos.**

Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.

### P01-10 — A
**Usar chave ou batch ID estável para escrita idempotente e preservar checkpoint.**

Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.

### P01-11 — A
**Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias.**

Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias.

### P01-12 — A
**Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.**

Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.

### P01-13 — B
**Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.**

Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.

### P01-14 — B
**Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.**

Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.

### P01-15 — B
**Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.**

Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.

### P01-16 — D
**AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.**

AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.

### P01-17 — A
**Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.**

Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.

### P01-18 — D
**A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.**

A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.

### P01-19 — D
**Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.**

Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.

### P01-20 — C
**Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.**

Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.

### P01-21 — C
**Validar o bundle e comparar configurações dos alvos sem publicar credenciais.**

Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias. A evidência proposta é: Validar o bundle e comparar configurações dos alvos sem publicar credenciais.

### P01-22 — B
**Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.**

Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo. A evidência proposta é: Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.

### P01-23 — A
**Comparar resultados e plano de execução entre as duas implementações.**

Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas. A evidência proposta é: Comparar resultados e plano de execução entre as duas implementações.

### P01-24 — C
**Adicionar segundo lote e conferir que o primeiro não foi duplicado.**

Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets. A evidência proposta é: Adicionar segundo lote e conferir que o primeiro não foi duplicado.

### P01-25 — D
**Corrigir um pedido antigo e verificar se a próxima atualização muda o total.**

Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização. A evidência proposta é: Corrigir um pedido antigo e verificar se a próxima atualização muda o total.

### P01-26 — D
**Inverter a chegada de dois eventos e conferir intervalos históricos.**

AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada. A evidência proposta é: Inverter a chegada de dois eventos e conferir intervalos históricos.

### P01-27 — C
**Simular uma falha e verificar que apenas a ramificação permitida executa.**

Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias. A evidência proposta é: Simular uma falha e verificar que apenas a ramificação permitida executa.

### P01-28 — A
**Comparar execuções representativas e registrar custo e duração.**

A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência. A evidência proposta é: Comparar execuções representativas e registrar custo e duração.

### P01-29 — B
**Demonstrar falha do teste ao mudar deliberadamente um tipo.**

Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos. A evidência proposta é: Demonstrar falha do teste ao mudar deliberadamente um tipo.

### P01-30 — D
**Reexecutar o mesmo batch e conferir mesmas chaves e contagens.**

Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados. A evidência proposta é: Reexecutar o mesmo batch e conferir mesmas chaves e contagens.
