# Simulado B — 60 questões, 120 minutos

Seleção do banco original, sem repetição entre A e B; não equivale a perguntas inéditas se já estudou o banco. Não consulte o gabarito até concluir.

### 1. P04-12
Qual descrição técnica corresponde melhor a Audit and access?
- A. O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.
- B. System tables de auditoria registram eventos de acesso e administração de acordo com escopo e retenção disponíveis.
- C. Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.
- D. Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis.

### 2. P07-06
A empresa quer encontrar tabelas relacionadas a vendas e identificar dados críticos. O que adicionar?
- A. Tags com taxonomia e governança definidas.
- B. Nome aleatório sem documentação.
- C. Conceder SELECT global.
- D. Senhas em comentários.

### 3. P01-13
Qual descrição técnica corresponde melhor a UDFs?
- A. A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.
- B. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.
- C. Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.
- D. Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.

### 4. P02-22
Qual evidência de laboratório é mais diretamente adequada para validar Schema evolution?
- A. Conferir tipos do DataFrame e amostras após ingestão.
- B. Testar acesso ao compartilhamento e revogação controlada em laboratório.
- C. Validar conectividade e captura de insert/update/delete no ambiente de teste.
- D. Inserir registro incompatível e conferir captura do dado resgatado.

### 5. P08-09
Dois desenvolvedores alteram a mesma pipeline sem revisão. Qual processo?
- A. Enviar código por chat sem commit.
- B. Editar sempre direto em prod.
- C. Branches, pull request, testes e deploy a partir de código versionado.
- D. Compartilhar único notebook sem histórico.

### 6. P05-04
Consultas de uma tabela grande mudaram de filtros por data para cliente e região. Qual estratégia avaliar?
- A. Particionar por todos os IDs distintos.
- B. Liquid clustering com chaves alinhadas ao workload.
- C. Criar um arquivo por cliente individual.
- D. Forçar ZORDER e clustering simultaneamente.

### 7. P02-20
Qual descrição técnica corresponde melhor a Lakehouse Federation?
- A. Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.
- B. Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.
- C. Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem.
- D. O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.

### 8. P08-12
Qual descrição técnica corresponde melhor a Driver e executor logs?
- A. Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos.
- B. Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis.
- C. Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura.
- D. Driver coordena a execução e logs indicam falhas de planejamento e aplicação; logs de executores ajudam tarefas distribuídas e memória. Relacione horário, erro e contexto.

### 9. P07-26
Qual evidência de laboratório é mais diretamente adequada para validar Tags?
- A. Inspecionar caminho efetivo de autorização e validar revogação.
- B. Criar tabela de teste no schema e verificar leitura do grupo.
- C. Pesquisar objetos por tag e conferir consistência da classificação.
- D. Revisar comentários com responsável e verificar descoberta.

### 10. P09-29
Qual evidência de laboratório é mais diretamente adequada para validar Metric Views?
- A. Aplicar correção e verificar uma versão atual por chave.
- B. Conferir unicidade no grão definido.
- C. Comparar resultados em consumidores usando mesma definição.
- D. Comparar o resultado com cálculo sobre os eventos originais.

### 11. P08-27
Qual evidência de laboratório é mais diretamente adequada para validar Bundle validation?
- A. Validar bundle no target de desenvolvimento sem executar em produção.
- B. Simular falha em último step e confirmar execução reparada.
- C. Identificar stage dominante e comparar bytes de shuffle.
- D. Registrar baseline e comparação após ajuste.

### 12. P01-20
Qual descrição técnica corresponde melhor a Watermark, checkpoint e foreachBatch?
- A. Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.
- B. Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.
- C. Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.
- D. Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.

### 13. P01-16
Qual descrição técnica corresponde melhor a AUTO CDC e SCD?
- A. Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.
- B. Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.
- C. Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.
- D. AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.

### 14. P06-20
Qual descrição técnica corresponde melhor a Secrets?
- A. Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.
- B. ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.
- C. Segredos não devem ficar em código, argumentos expostos ou outputs. Use secret scope/credencial gerenciada suportada e restrinja seus leitores.
- D. DELETE lógico não garante remoção física imediata de arquivos antigos, backups ou CDF. Planeje retenção, VACUUM elegível, dependências e procedimentos aprovados.

### 15. P04-13
Qual descrição técnica corresponde melhor a Lakeflow system tables?
- A. O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.
- B. Tabelas de sistema de Lakeflow permitem examinar histórico de jobs e tarefas, identificadores, estados e duração conforme esquema disponível.
- C. APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros.
- D. Use system.billing.usage e metadados disponíveis para atribuir consumo e investigar custo. DBUs, preço e moeda exigem junção apropriada.

### 16. P01-05
Um agregado de vendas deve refletir correções de pedidos antigos na próxima atualização. Qual objeto é mais adequado?
- A. Uma view temporária persistida em outro workspace.
- B. Streaming table append-only sem lógica de correção.
- C. Uma tabela externa somente de arquivos estáticos.
- D. Materialized view com atualização planejada.

### 17. P04-23
Qual evidência de laboratório é mais diretamente adequada para validar Lakeflow system tables?
- A. Comparar consumo absoluto e normalizado para duas cargas.
- B. Verificar timestamp máximo de origem e destino em janela acordada.
- C. Calcular duração mediana por job em dois períodos comparáveis.
- D. Simular atraso e confirmar que condição dispara, depois normalizar.

### 18. P03-30
Qual evidência de laboratório é mais diretamente adequada para validar Anti join e reconciliacão?
- A. Criar dois pedidos no mesmo horário e confirmar desempate.
- B. Comparar a versão escolhida contra a sequência mais recente esperada.
- C. Comparar cálculo com dados detalhados de uma filial pequena e uma grande.
- D. Contar e listar chaves órfãs com dados conhecidos.

### 19. P01-26
Qual evidência de laboratório é mais diretamente adequada para validar AUTO CDC e SCD?
- A. Simular uma falha e verificar que apenas a ramificação permitida executa.
- B. Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.
- C. Demonstrar falha do teste ao mudar deliberadamente um tipo.
- D. Inverter a chegada de dois eventos e conferir intervalos históricos.

### 20. P05-07
Uma tabela atualiza pedidos existentes e o consumidor só quer mudanças posteriores a uma versão. Qual opção?
- A. Ler CDF com ponto inicial válido e aplicar mudanças idempotentes.
- B. Excluir a tabela após cada consumo.
- C. Tratar updates como append sem chave.
- D. Reler todos os pedidos diariamente sem necessidade.

### 21. P02-15
Qual descrição técnica corresponde melhor a CDC em Delta e Iceberg?
- A. O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.
- B. Mudanças de schema precisam de política explícita. Preserve campos inesperados em coluna de resgate quando configurado; analise antes de promover mudanças.
- C. Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.
- D. CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.

### 22. P05-28
Qual evidência de laboratório é mais diretamente adequada para validar Data skipping e file pruning?
- A. Medir número e distribuição de tamanhos de arquivos.
- B. Comparar arquivos/bytes lidos antes e depois de ajuste.
- C. Comparar duração e bytes por tarefa e verificar distribuição de chaves.
- D. Comparar arquivos afetados e métricas de escrita em laboratório.

### 23. P02-19
Qual descrição técnica corresponde melhor a Clean Rooms?
- A. Clean Rooms permitem colaboração sob regras, sem expor irrestritamente dados subjacentes entre organizações; analise permissões, código e resultados autorizados.
- B. Compartilhamento entre ambientes Databricks usa shares e recipients sob governança; não exige copiar arquivos manualmente para o consumidor.
- C. Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem.
- D. CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.

### 24. P07-01
Dados da área Financeiro devem ser separados de Marketing em schemas/catalogs. Qual desenho?
- A. Conceder acesso global para simplificar.
- B. Estruturar hierarquia e grants para cada domínio e grupo.
- C. Colocar tudo em tabelas temporárias no driver.
- D. Remover metastore.

### 25. P05-02
A equipe precisa automatizar manutenção de tabelas managed. Qual opção avaliar?
- A. Predictive Optimization respeitando requisitos e políticas de retenção.
- B. Overwrite diário independente do volume.
- C. Acesso ao storage sem governança.
- D. VACUUM zero horas em todos os objetos.

### 26. P08-03
Uma consulta SQL ficou lenta após alterar filtro. Qual técnica?
- A. Executar SELECT * em todos os dados.
- B. Aumentar timeout e não medir.
- C. Comparar query profiles e métricas de arquivos/bytes lidos.
- D. Eliminar todos os filtros.

### 27. P08-07
Uma mudança YAML altera task e paths, antes do deploy qual etapa?
- A. Copiar a task pela UI.
- B. Excluir recursos existentes.
- C. databricks bundle validate -t dev e revisão de mudanças.
- D. Implantar direto em prod para descobrir erros.

### 28. P02-10
O time precisa explorar dados PostgreSQL raramente, sem replicação imediata. Qual alternativa?
- A. Colocar credenciais em notebooks públicos.
- B. Lakehouse Federation com conexão e foreign catalog governados.
- C. Converter todos os registros em JSON manualmente.
- D. Ingestão integral obrigatória de todo banco a cada minuto.

### 29. P09-16
Qual descrição técnica corresponde melhor a Particionamento?
- A. Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.
- B. SCD1 substitui atributos pelo estado atual; use quando histórico de mudança não é requerido. Preserve idempotência.
- C. Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves.
- D. Fatos guardam eventos/medidas; dimensões descrevem entidades. Relações muitos-para-um evitam multiplicação e facilitam agregações.

### 30. P05-14
Qual descrição técnica corresponde melhor a Liquid clustering?
- A. Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.
- B. Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela.
- C. Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.
- D. CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.

### 31. P03-08
Uma chave obrigatória faltante torna todos os relatórios financeiros inconsistentes. Qual política?
- A. Aceitar chaves nulas em qualquer tabela Gold.
- B. Fail update na condição crítica e investigar a falha.
- C. Ignorar a regra sempre.
- D. Gerar IDs aleatórios para todas as linhas.

### 32. P06-17
Qual descrição técnica corresponde melhor a PII em batch e streaming?
- A. Segredos não devem ficar em código, argumentos expostos ou outputs. Use secret scope/credencial gerenciada suportada e restrinja seus leitores.
- B. Aplique classificação e controles ao fluxo inteiro, incluindo quarentena, logs, sinks e acesso a Bronze. Dados de teste devem ser sintéticos.
- C. Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.
- D. Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.

### 33. P05-16
Qual descrição técnica corresponde melhor a Cache?
- A. Shuffle redistribui dados entre partições; chaves muito concentradas podem criar tarefas desbalanceadas. Use perfil para avaliar estratégia de join e distribuição.
- B. Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.
- C. Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.
- D. Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.

### 34. P08-01
Um job demorou muito após adicionar join. Onde olhar para comparar stages e tarefas?
- A. Spark UI e métricas de shuffle/skew.
- B. Apenas número de células do notebook.
- C. Somente tabela de billing.
- D. O nome do job.

### 35. P01-02
Um wheel funciona no cluster interativo mas falha na execução serverless do job. Qual diagnóstico é mais útil?
- A. Instalar o wheel apenas no computador local.
- B. Reiniciar todos os jobs sem ler logs.
- C. Verificar dependências, versão Python e ambiente configurado na tarefa.
- D. Migrar a tabela Delta para Parquet.

### 36. P05-11
Qual descrição técnica corresponde melhor a UC managed tables?
- A. Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.
- B. Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.
- C. Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.
- D. Unity Catalog gerencia localização e ciclo de vida de tabelas managed; recursos de manutenção automatizada podem reduzir esforço quando habilitados e suportados.

### 37. P06-12
Qual descrição técnica corresponde melhor a ACL de workspace?
- A. Políticas ABAC usam atributos, tags governadas e funções de máscara/filtro para aplicar controles em escala. Confira requisitos de runtime e compute.
- B. ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.
- C. Máscaras alteram valor retornado a usuários sem privilégio apropriado, sem necessariamente alterar dado original. Avalie política e acesso a caminhos físicos.
- D. Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes.

### 38. P05-22
Qual evidência de laboratório é mais diretamente adequada para validar Predictive Optimization?
- A. Verificar configuração e histórico de manutenção de objetos elegíveis.
- B. Comparar arquivos afetados e métricas de escrita em laboratório.
- C. Confirmar elegibilidade e mecanismo de manutenção da tabela.
- D. Comparar duração e bytes por tarefa e verificar distribuição de chaves.

### 39. P05-20
Qual descrição técnica corresponde melhor a Partições, ZORDER e clustering?
- A. Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.
- B. Escolha layout conforme tamanho, grão e padrões de consulta. Particionamento excessivo gera arquivos pequenos; ZORDER e liquid clustering são alternativas, não técnicas a empilhar sem critério.
- C. Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela.
- D. Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela.

### 40. P01-17
Qual descrição técnica corresponde melhor a Jobs e controle de fluxo?
- A. Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.
- B. Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.
- C. Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.
- D. Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.

### 41. P03-06
Uma regra nova precisa observar falhas sem interromper carga nem descartar registros. Qual comportamento?
- A. Fail update em qualquer violação.
- B. Drop automático de todas as linhas.
- C. Excluir tabela inteira.
- D. Expectation com manutenção dos registros e métricas de violações.

### 42. P01-19
Qual descrição técnica corresponde melhor a Testes Spark?
- A. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.
- B. Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.
- C. Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.
- D. Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.

### 43. P04-26
Qual evidência de laboratório é mais diretamente adequada para validar Alertas de dados?
- A. Simular atraso e confirmar que condição dispara, depois normalizar.
- B. Comparar agregados por período e unidade de consumo.
- C. Correlacionar atualização, rule e quantidade de violações.
- D. Verificar timestamp máximo de origem e destino em janela acordada.

### 44. P03-29
Qual evidência de laboratório é mais diretamente adequada para validar Deduplicação?
- A. Comparar a versão escolhida contra a sequência mais recente esperada.
- B. Criar dois pedidos no mesmo horário e confirmar desempate.
- C. Comparar soma e contagem por chave antes e depois do join.
- D. Conferir partição entre válidos e quarentena e total reconciliado.

### 45. P03-23
Qual evidência de laboratório é mais diretamente adequada para validar Agregações?
- A. Criar dois pedidos no mesmo horário e confirmar desempate.
- B. Comparar cálculo com dados detalhados de uma filial pequena e uma grande.
- C. Comparar soma e contagem por chave antes e depois do join.
- D. Comparar amostra rotulada com saída e medir erro/custo.

### 46. P03-19
Qual descrição técnica corresponde melhor a Deduplicação?
- A. Left anti join localiza chaves da esquerda sem correspondência. É útil para qualidade referencial e investigação de fontes faltantes.
- B. O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.
- C. VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação.
- D. Deduplicação precisa de chave de negócio e critério de desempate; em streaming, considere watermark e estado. Não confunda duplicata com versão legítima.

### 47. P04-03
O time quer identificar jobs com aumento de duração semanal. Qual método?
- A. Analisar só o job que executou por último.
- B. Consultar histórico de execução do Lakeflow, agrupar por job e comparar períodos.
- C. Medir tamanho da pasta do projeto.
- D. Excluir execuções que falharam sem justificar.

### 48. P04-05
Uma pipeline passou a descartar muitas linhas após mudança de regra. Onde investigar?
- A. Excluir toda tabela para refazer.
- B. Event logs e métricas de expectations da atualização.
- C. Somente logs de autenticação de usuário.
- D. Preço de DBU sem detalhes de pipeline.

### 49. P02-21
Qual evidência de laboratório é mais diretamente adequada para validar Formatos de origem?
- A. Verificar offsets mais antigos disponíveis e estimar lacuna.
- B. Testar acesso ao compartilhamento e revogação controlada em laboratório.
- C. Inserir registro incompatível e conferir captura do dado resgatado.
- D. Conferir tipos do DataFrame e amostras após ingestão.

### 50. P02-18
Qual descrição técnica corresponde melhor a OpenSharing aberto?
- A. Para consumidores fora do Databricks, o protocolo aberto permite acesso autorizado a dados compartilhados em clientes compatíveis; configure credenciais seguras e revogação.
- B. CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.
- C. Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.
- D. Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.

### 51. P03-02
Após juntar vendas com dimensão de produto, receita duplicou. Qual investigação?
- A. Trocar o tipo para CROSS JOIN.
- B. Aplicar DISTINCT sem investigar.
- C. Verificar unicidade da chave da dimensão e cardinalidade do join.
- D. Aumentar número de executores e repetir.

### 52. P06-19
Qual descrição técnica corresponde melhor a Identidade de execução?
- A. Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes.
- B. DELETE lógico não garante remoção física imediata de arquivos antigos, backups ou CDF. Planeje retenção, VACUUM elegível, dependências e procedimentos aprovados.
- C. Filtro de linha restringe registros com base em critério e identidade; não é máscara de coluna. Controle e teste grupos/atributos.
- D. Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.

### 53. P01-12
Qual descrição técnica corresponde melhor a Dependências Python?
- A. Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.
- B. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.
- C. A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.
- D. Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.

### 54. P06-05
Usuários podem ver transações, mas não os números de documento completos. Qual proteção?
- A. Row filter sem avaliação de coluna.
- B. Enviar número completo para todos.
- C. Column mask aplicável ao campo sensível e controle de acesso à origem.
- D. Drop de todas as transações.

### 55. P01-04
Arquivos JSON chegam continuamente a um volume; a equipe quer evitar listar e reprocessar todos a cada rodada. Qual abordagem?
- A. Criar novo caminho de checkpoint em cada execução.
- B. Auto Loader em uma streaming table com configuração de schema e estado.
- C. Um SELECT estático sem controle de progresso.
- D. Um overwrite do mesmo destino a cada arquivo.

### 56. P01-06
Os eventos de cliente chegam fora de ordem e é necessário manter histórico de alterações. Qual estratégia?
- A. Append sem chave ou sequência.
- B. AUTO CDC com sequência de negócio e SCD Type 2.
- C. SCD1 sobrescrevendo a versão anterior.
- D. Selecionar o último evento pela hora de ingestão sem considerar sequência.

### 57. P01-21
Qual evidência de laboratório é mais diretamente adequada para validar Projeto modular e Bundles?
- A. Comparar resultados e plano de execução entre as duas implementações.
- B. Simular uma falha e verificar que apenas a ramificação permitida executa.
- C. Validar o bundle e comparar configurações dos alvos sem publicar credenciais.
- D. Demonstrar falha do teste ao mudar deliberadamente um tipo.

### 58. P01-10
Uma escrita foreachBatch repete um microbatch após falha no destino. Como proteger contra duplicatas?
- A. Usar chave ou batch ID estável para escrita idempotente e preservar checkpoint.
- B. Apagar checkpoint após cada falha.
- C. Gravar append sem controle.
- D. Confiar apenas na contagem global de linhas.

### 59. P01-25
Qual evidência de laboratório é mais diretamente adequada para validar Streaming table vs materialized view?
- A. Comparar execuções representativas e registrar custo e duração.
- B. Simular uma falha e verificar que apenas a ramificação permitida executa.
- C. Validar o bundle e comparar configurações dos alvos sem publicar credenciais.
- D. Corrigir um pedido antigo e verificar se a próxima atualização muda o total.

### 60. P09-18
Qual descrição técnica corresponde melhor a Materialized views?
- A. Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção.
- B. Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves.
- C. Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.
- D. Ambos têm metadados de tabela; dimensione arquivos e estratégia de layout de acordo com grão, volume e filtros, considerando recursos do formato suportados.
