# Questões originais — módulo 01

30 questões de múltipla escolha (10 casos, 10 conceitos, 10 validações). Responda antes de abrir o gabarito.

### P01-01
Uma equipe tem três cópias de notebooks e configurações divergentes entre dev e prod. Qual desenho torna as implantações reprodutíveis?
- A. Manter notebooks com caminhos e tokens fixos.
- B. Empacotar módulos Python e declarar recursos em um bundle com targets separados.
- C. Usar somente um workspace para todos os ambientes.
- D. Copiar manualmente notebooks por workspace.

### P01-02
Um wheel funciona no cluster interativo mas falha na execução serverless do job. Qual diagnóstico é mais útil?
- A. Instalar o wheel apenas no computador local.
- B. Reiniciar todos os jobs sem ler logs.
- C. Verificar dependências, versão Python e ambiente configurado na tarefa.
- D. Migrar a tabela Delta para Parquet.

### P01-03
Uma transformação usa função nativa disponível no Spark, mas foi implementada como Python UDF linha a linha. Qual melhoria inicial?
- A. Mover a lógica para um loop no driver.
- B. Executar collect para cada linha.
- C. Aumentar apenas o número de partições de saída.
- D. Substituir pela função nativa e comparar plano e tempo.

### P01-04
Arquivos JSON chegam continuamente a um volume; a equipe quer evitar listar e reprocessar todos a cada rodada. Qual abordagem?
- A. Criar novo caminho de checkpoint em cada execução.
- B. Auto Loader em uma streaming table com configuração de schema e estado.
- C. Um SELECT estático sem controle de progresso.
- D. Um overwrite do mesmo destino a cada arquivo.

### P01-05
Um agregado de vendas deve refletir correções de pedidos antigos na próxima atualização. Qual objeto é mais adequado?
- A. Uma view temporária persistida em outro workspace.
- B. Streaming table append-only sem lógica de correção.
- C. Uma tabela externa somente de arquivos estáticos.
- D. Materialized view com atualização planejada.

### P01-06
Os eventos de cliente chegam fora de ordem e é necessário manter histórico de alterações. Qual estratégia?
- A. Append sem chave ou sequência.
- B. AUTO CDC com sequência de negócio e SCD Type 2.
- C. SCD1 sobrescrevendo a versão anterior.
- D. Selecionar o último evento pela hora de ingestão sem considerar sequência.

### P01-07
O processo deve transformar apenas os países cuja carga terminou com sucesso. Como organizar?
- A. Usar dependências, condições e For Each para o conjunto parametrizado.
- B. Executar tudo mesmo com ingestão incompleta.
- C. Executar todas as regiões em notebooks desconectados.
- D. Criar um job manual para cada arquivo.

### P01-08
Um job com biblioteca compatível e baixa frequência tem grande tempo de provisionamento. O que avaliar primeiro?
- A. Fixar cluster gigante permanentemente ligado.
- B. Desabilitar monitoramento para acelerar.
- C. Executar o job em toda estação de desenvolvedor.
- D. Serverless para a tarefa suportada, medindo custo e tempo total.

### P01-09
Uma refatoração altera tipos de colunas sem mudar as contagens. Como detectar?
- A. Teste de schema e comparação de DataFrames representativos.
- B. Comparar apenas total de linhas.
- C. Executar apenas o job de produção.
- D. Validar apenas se o código compila.

### P01-10
Uma escrita foreachBatch repete um microbatch após falha no destino. Como proteger contra duplicatas?
- A. Usar chave ou batch ID estável para escrita idempotente e preservar checkpoint.
- B. Apagar checkpoint após cada falha.
- C. Gravar append sem controle.
- D. Confiar apenas na contagem global de linhas.

### P01-11
Qual descrição técnica corresponde melhor a Projeto modular e Bundles?
- A. Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias.
- B. Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.
- C. Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.
- D. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.

### P01-12
Qual descrição técnica corresponde melhor a Dependências Python?
- A. Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.
- B. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.
- C. A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.
- D. Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.

### P01-13
Qual descrição técnica corresponde melhor a UDFs?
- A. A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.
- B. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.
- C. Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.
- D. Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.

### P01-14
Qual descrição técnica corresponde melhor a Auto Loader e pipeline declarativo?
- A. A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.
- B. Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.
- C. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.
- D. AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.

### P01-15
Qual descrição técnica corresponde melhor a Streaming table vs materialized view?
- A. Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias.
- B. Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.
- C. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.
- D. AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.

### P01-16
Qual descrição técnica corresponde melhor a AUTO CDC e SCD?
- A. Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.
- B. Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.
- C. Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.
- D. AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.

### P01-17
Qual descrição técnica corresponde melhor a Jobs e controle de fluxo?
- A. Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.
- B. Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.
- C. Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.
- D. Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.

### P01-18
Qual descrição técnica corresponde melhor a Escolha de compute?
- A. Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.
- B. Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.
- C. Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.
- D. A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.

### P01-19
Qual descrição técnica corresponde melhor a Testes Spark?
- A. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.
- B. Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.
- C. Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.
- D. Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.

### P01-20
Qual descrição técnica corresponde melhor a Watermark, checkpoint e foreachBatch?
- A. Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.
- B. Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.
- C. Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.
- D. Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.

### P01-21
Qual evidência de laboratório é mais diretamente adequada para validar Projeto modular e Bundles?
- A. Comparar resultados e plano de execução entre as duas implementações.
- B. Simular uma falha e verificar que apenas a ramificação permitida executa.
- C. Validar o bundle e comparar configurações dos alvos sem publicar credenciais.
- D. Demonstrar falha do teste ao mudar deliberadamente um tipo.

### P01-22
Qual evidência de laboratório é mais diretamente adequada para validar Dependências Python?
- A. Comparar resultados e plano de execução entre as duas implementações.
- B. Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.
- C. Reexecutar o mesmo batch e conferir mesmas chaves e contagens.
- D. Inverter a chegada de dois eventos e conferir intervalos históricos.

### P01-23
Qual evidência de laboratório é mais diretamente adequada para validar UDFs?
- A. Comparar resultados e plano de execução entre as duas implementações.
- B. Comparar execuções representativas e registrar custo e duração.
- C. Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.
- D. Simular uma falha e verificar que apenas a ramificação permitida executa.

### P01-24
Qual evidência de laboratório é mais diretamente adequada para validar Auto Loader e pipeline declarativo?
- A. Reexecutar o mesmo batch e conferir mesmas chaves e contagens.
- B. Comparar execuções representativas e registrar custo e duração.
- C. Adicionar segundo lote e conferir que o primeiro não foi duplicado.
- D. Demonstrar falha do teste ao mudar deliberadamente um tipo.

### P01-25
Qual evidência de laboratório é mais diretamente adequada para validar Streaming table vs materialized view?
- A. Comparar execuções representativas e registrar custo e duração.
- B. Simular uma falha e verificar que apenas a ramificação permitida executa.
- C. Validar o bundle e comparar configurações dos alvos sem publicar credenciais.
- D. Corrigir um pedido antigo e verificar se a próxima atualização muda o total.

### P01-26
Qual evidência de laboratório é mais diretamente adequada para validar AUTO CDC e SCD?
- A. Simular uma falha e verificar que apenas a ramificação permitida executa.
- B. Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.
- C. Demonstrar falha do teste ao mudar deliberadamente um tipo.
- D. Inverter a chegada de dois eventos e conferir intervalos históricos.

### P01-27
Qual evidência de laboratório é mais diretamente adequada para validar Jobs e controle de fluxo?
- A. Inverter a chegada de dois eventos e conferir intervalos históricos.
- B. Comparar execuções representativas e registrar custo e duração.
- C. Simular uma falha e verificar que apenas a ramificação permitida executa.
- D. Adicionar segundo lote e conferir que o primeiro não foi duplicado.

### P01-28
Qual evidência de laboratório é mais diretamente adequada para validar Escolha de compute?
- A. Comparar execuções representativas e registrar custo e duração.
- B. Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.
- C. Comparar resultados e plano de execução entre as duas implementações.
- D. Reexecutar o mesmo batch e conferir mesmas chaves e contagens.

### P01-29
Qual evidência de laboratório é mais diretamente adequada para validar Testes Spark?
- A. Validar o bundle e comparar configurações dos alvos sem publicar credenciais.
- B. Demonstrar falha do teste ao mudar deliberadamente um tipo.
- C. Simular uma falha e verificar que apenas a ramificação permitida executa.
- D. Reexecutar o mesmo batch e conferir mesmas chaves e contagens.

### P01-30
Qual evidência de laboratório é mais diretamente adequada para validar Watermark, checkpoint e foreachBatch?
- A. Validar o bundle e comparar configurações dos alvos sem publicar credenciais.
- B. Adicionar segundo lote e conferir que o primeiro não foi duplicado.
- C. Corrigir um pedido antigo e verificar se a próxima atualização muda o total.
- D. Reexecutar o mesmo batch e conferir mesmas chaves e contagens.
