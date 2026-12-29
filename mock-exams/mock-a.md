# Simulado A — 60 questões, 120 minutos

Seleção do banco original, sem repetição entre A e B; não equivale a perguntas inéditas se já estudou o banco. Não consulte o gabarito até concluir.

### 1. P01-18
Qual descrição técnica corresponde melhor a Escolha de compute?
- A. Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.
- B. Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.
- C. Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.
- D. A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.

### 2. P07-17
Qual descrição técnica corresponde melhor a Comentários?
- A. Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado.
- B. Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada.
- C. Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.
- D. A linhagem UC facilita rastrear dependências registradas e avaliar impacto. A cobertura depende de execução e integrações suportadas; complemente com documentação.

### 3. P01-08
Um job com biblioteca compatível e baixa frequência tem grande tempo de provisionamento. O que avaliar primeiro?
- A. Fixar cluster gigante permanentemente ligado.
- B. Desabilitar monitoramento para acelerar.
- C. Executar o job em toda estação de desenvolvedor.
- D. Serverless para a tarefa suportada, medindo custo e tempo total.

### 4. P07-13
Qual descrição técnica corresponde melhor a USE SCHEMA?
- A. Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.
- B. USE CATALOG permite usar o namespace do catálogo, não concede automaticamente SELECT nas tabelas.
- C. USE SCHEMA é requisito de uso do namespace, separado dos privilégios de dados. Conferir também acesso ao catálogo.
- D. Metadados tornam dados localizáveis mas não liberam acesso aos registros. Separe descoberta, solicitação e leitura autorizada.

### 5. P08-14
Qual descrição técnica corresponde melhor a Job repair?
- A. Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura.
- B. Parâmetros permitem reprocessar janela específica sem edição do código. Registre valores efetivos e valide dependências e side effects.
- C. Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload.
- D. Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.

### 6. P05-26
Qual evidência de laboratório é mais diretamente adequada para validar Cache?
- A. Alterar e excluir registros e conferir metadados de mudanças.
- B. Comparar primeira execução e leitura repetida mantendo condições equivalentes.
- C. Confirmar elegibilidade e métricas após manutenção.
- D. Medir leitura de arquivos e tempo para filtros representativos.

### 7. P02-30
Qual evidência de laboratório é mais diretamente adequada para validar Lakehouse Federation?
- A. Reprocessar lote e verificar comportamento de duplicatas conforme desenho.
- B. Conferir que só o resultado autorizado fica disponível aos participantes.
- C. Inserir registro incompatível e conferir captura do dado resgatado.
- D. Testar consulta limitada, permissões e impacto na fonte.

### 8. P09-04
A categoria de cliente muda e relatórios antigos devem refletir a categoria da época. Qual estratégia?
- A. Remover fatos anteriores à mudança.
- B. SCD2 com data de vigência e join temporal correto.
- C. SCD1 para sobrescrever toda história.
- D. Join apenas pelo nome sem intervalo.

### 9. P03-13
Qual descrição técnica corresponde melhor a Agregações?
- A. Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.
- B. Falhar a atualização é adequado quando uma violação inviabiliza a confiabilidade do resultado. Use diagnóstico e resposta operacional.
- C. Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.
- D. O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.

### 10. P08-10
Um deploy introduziu erro funcional e já escreveu dados incorretos. Qual resposta?
- A. Apenas fazer git revert e assumir dados corretos.
- B. Apagar a conta de produção.
- C. Restaurar código aprovado e avaliar impacto/recuperação dos dados separadamente.
- D. Desligar todo monitoramento.

### 11. P04-28
Qual evidência de laboratório é mais diretamente adequada para validar Notificações de jobs?
- A. Calcular duração mediana por job em dois períodos comparáveis.
- B. Testar paginação e distinguir execução falha de erro na chamada.
- C. Forçar uma falha controlada e confirmar a notificação.
- D. Correlacionar atualização, rule e quantidade de violações.

### 12. P04-04
Uma automação precisa coletar status de 200 jobs sem abrir a UI. Qual solução?
- A. Compartilhar PAT pessoal no repositório.
- B. Consultar Jobs API/CLI/SDK com paginação e identidade autorizada.
- C. Copiar telas manualmente.
- D. Consultar uma tabela sem relação com jobs.

### 13. P01-24
Qual evidência de laboratório é mais diretamente adequada para validar Auto Loader e pipeline declarativo?
- A. Reexecutar o mesmo batch e conferir mesmas chaves e contagens.
- B. Comparar execuções representativas e registrar custo e duração.
- C. Adicionar segundo lote e conferir que o primeiro não foi duplicado.
- D. Demonstrar falha do teste ao mudar deliberadamente um tipo.

### 14. P08-30
Qual evidência de laboratório é mais diretamente adequada para validar Rollback e recuperação?
- A. Testar janela isolada e verificar que dias vizinhos não mudaram.
- B. Em laboratório, reproduzir alteração, recuperar e reconciliar dados.
- C. Validar bundle no target de desenvolvimento sem executar em produção.
- D. Verificar resolução das variáveis para cada target.

### 15. P01-23
Qual evidência de laboratório é mais diretamente adequada para validar UDFs?
- A. Comparar resultados e plano de execução entre as duas implementações.
- B. Comparar execuções representativas e registrar custo e duração.
- C. Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.
- D. Simular uma falha e verificar que apenas a ramificação permitida executa.

### 16. P05-13
Qual descrição técnica corresponde melhor a Deletion vectors?
- A. Shuffle redistribui dados entre partições; chaves muito concentradas podem criar tarefas desbalanceadas. Use perfil para avaliar estratégia de join e distribuição.
- B. CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.
- C. Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.
- D. Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.

### 17. P06-06
Um identificador precisa permitir agrupamento sem expor o valor original. Qual abordagem avaliar?
- A. Exibir identificador original.
- B. Tokenização ou hash controlado com análise do risco de reidentificação.
- C. Armazenar a chave junto a todos os consumidores.
- D. Apenas renomear coluna.

### 18. P02-24
Qual evidência de laboratório é mais diretamente adequada para validar Append-only?
- A. Conferir que só o resultado autorizado fica disponível aos participantes.
- B. Reprocessar lote e verificar comportamento de duplicatas conforme desenho.
- C. Validar acesso do destinatário permitido e ausência de acesso a tabelas não compartilhadas.
- D. Conferir tipos do DataFrame e amostras após ingestão.

### 19. P05-05
Uma tabela managed tem workload variável e a equipe não quer manter chaves manualmente. O que avaliar?
- A. Hardcode de uma partição por segundo.
- B. Coletar todas as linhas no driver.
- C. Remover toda telemetria de consulta.
- D. CLUSTER BY AUTO quando elegível, com validação de desempenho.

### 20. P07-19
Qual descrição técnica corresponde melhor a Privilégios por grupo?
- A. Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.
- B. Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.
- C. Owner controla o objeto e pode delegar permissões conforme regras. Separe ownership técnico do consumo; preferir grupo administrado.
- D. Unity Catalog estrutura objetos em catálogo, schema e objeto. Privilégios herdáveis concedidos a níveis superiores abrangem recursos subordinados compatíveis.

### 21. P03-03
Filiais têm volumes muito diferentes e o KPI exige ticket médio global. Qual cálculo?
- A. Somar tickets médios.
- B. Média simples dos tickets médios de filiais.
- C. Contar apenas filiais.
- D. SUM(valor) dividido por COUNT de pedidos válidos.

### 22. P02-13
Qual descrição técnica corresponde melhor a Kafka e offsets?
- A. Mudanças de schema precisam de política explícita. Preserve campos inesperados em coluna de resgate quando configurado; analise antes de promover mudanças.
- B. Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.
- C. Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.
- D. Compartilhamento entre ambientes Databricks usa shares e recipients sob governança; não exige copiar arquivos manualmente para o consumidor.

### 23. P02-25
Qual evidência de laboratório é mais diretamente adequada para validar CDC em Delta e Iceberg?
- A. Testar acesso ao compartilhamento e revogação controlada em laboratório.
- B. Testar consulta limitada, permissões e impacto na fonte.
- C. Gerar insert, update e delete de teste e comparar estado final.
- D. Inserir registro incompatível e conferir captura do dado resgatado.

### 24. P02-06
Uma fonte SQL Server deve replicar alterações sem manter scripts JDBC completos. Qual abordagem avaliar?
- A. COPY INTO de uma tabela relacional sem arquivos.
- B. Delta Sharing como protocolo para ler diretamente qualquer log SQL Server.
- C. Lakeflow Connect com conector gerenciado e requisitos CDC da fonte.
- D. Exportar planilha manual diariamente.

### 25. P01-07
O processo deve transformar apenas os países cuja carga terminou com sucesso. Como organizar?
- A. Usar dependências, condições e For Each para o conjunto parametrizado.
- B. Executar tudo mesmo com ingestão incompleta.
- C. Executar todas as regiões em notebooks desconectados.
- D. Criar um job manual para cada arquivo.

### 26. P06-27
Qual evidência de laboratório é mais diretamente adequada para validar PII em batch e streaming?
- A. Verificar consistência de token e que não revela diretamente o valor original.
- B. Testar acesso de leitura e ausência de permissão de gerenciamento.
- C. Validar execução sob identidade de serviço em ambiente não produtivo.
- D. Testar amostras sintéticas e inspecionar saídas e logs autorizados.

### 27. P04-20
Qual descrição técnica corresponde melhor a Runbook?
- A. Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.
- B. O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.
- C. Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis.
- D. Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade.

### 28. P06-02
Um usuário pode ver um notebook mas não deve alterar job produtivo. O que configurar?
- A. Incluir segredo no notebook.
- B. Conceder ownership de toda a conta.
- C. Permissão adequada no notebook/job e privilégios de dados independentes.
- D. Apenas GRANT SELECT na tabela para controlar job.

### 29. P02-08
Um parceiro usa um cliente compatível fora de Databricks e precisa consultar dados aprovados. Qual opção?
- A. Atribuir acesso irrestrito ao cloud storage.
- B. Databricks-to-Open sharing com recipient apropriado.
- C. Publicar o token em um repositório.
- D. Transferir o catálogo de produção inteiro.

### 30. P01-28
Qual evidência de laboratório é mais diretamente adequada para validar Escolha de compute?
- A. Comparar execuções representativas e registrar custo e duração.
- B. Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.
- C. Comparar resultados e plano de execução entre as duas implementações.
- D. Reexecutar o mesmo batch e conferir mesmas chaves e contagens.

### 31. P04-07
O consumo diário aumentou, mas quantidade de dados também mudou. Qual métrica complementa o custo total?
- A. Tempo de digitação do analista.
- B. Quantidade de tabelas no catálogo.
- C. Custo por unidade processada em janelas equivalentes.
- D. Somente número de usuários do workspace.

### 32. P05-03
Um Delta grande recebe pequenas exclusões frequentes. Qual técnica pode reduzir reescrita imediata?
- A. Converter tabela em CSV.
- B. Particionar por ID único.
- C. Aumentar retenção de logs para reescrever mais arquivos.
- D. Deletion vectors com compatibilidade verificada.

### 33. P03-15
Qual descrição técnica corresponde melhor a AI functions?
- A. Deduplicação precisa de chave de negócio e critério de desempate; em streaming, considere watermark e estado. Não confunda duplicata com versão legítima.
- B. O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.
- C. Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.
- D. Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.

### 34. P01-22
Qual evidência de laboratório é mais diretamente adequada para validar Dependências Python?
- A. Comparar resultados e plano de execução entre as duas implementações.
- B. Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.
- C. Reexecutar o mesmo batch e conferir mesmas chaves e contagens.
- D. Inverter a chegada de dois eventos e conferir intervalos históricos.

### 35. P01-09
Uma refatoração altera tipos de colunas sem mudar as contagens. Como detectar?
- A. Teste de schema e comparação de DataFrames representativos.
- B. Comparar apenas total de linhas.
- C. Executar apenas o job de produção.
- D. Validar apenas se o código compila.

### 36. P06-25
Qual evidência de laboratório é mais diretamente adequada para validar Column masks?
- A. Testar acesso de leitura e ausência de permissão de gerenciamento.
- B. Verificar valor mascarado para usuário restrito e integral para autorizado.
- C. Verificar consistência de token e que não revela diretamente o valor original.
- D. Testar amostras sintéticas e inspecionar saídas e logs autorizados.

### 37. P05-23
Qual evidência de laboratório é mais diretamente adequada para validar Deletion vectors?
- A. Comparar arquivos afetados e métricas de escrita em laboratório.
- B. Confirmar elegibilidade e métricas após manutenção.
- C. Medir número e distribuição de tamanhos de arquivos.
- D. Confirmar elegibilidade e mecanismo de manutenção da tabela.

### 38. P08-28
Qual evidência de laboratório é mais diretamente adequada para validar Targets e deployment?
- A. Simular PR com teste falhando e confirmar bloqueio.
- B. Registrar baseline e comparação após ajuste.
- C. Verificar resolução das variáveis para cada target.
- D. Localizar erro correspondente à tarefa e horário.

### 39. P03-24
Qual evidência de laboratório é mais diretamente adequada para validar VARIANT?
- A. Contar e listar chaves órfãs com dados conhecidos.
- B. Inserir nulo em ambiente de teste e confirmar falha esperada.
- C. Inserir payloads de estruturas diferentes e verificar extração e nulos.
- D. Criar dois pedidos no mesmo horário e confirmar desempate.

### 40. P08-11
Qual descrição técnica corresponde melhor a Spark UI?
- A. Spark UI mostra stages, tarefas, shuffle, spill e distribuição de duração. Use para localizar gargalo antes de mudar configurações.
- B. Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.
- C. Correlacione event logs, detalhes da atualização e Spark UI para localizar falha de flow ou expectativa. Diferencie erro de dados e infraestrutura.
- D. Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis.

### 41. P04-09
Um job consta succeeded, porém dashboard está com dados antigos. Qual indicador faltou?
- A. RAM instalada no computador.
- B. Somente estado final do job.
- C. Número total de notebooks.
- D. Freshness do dado e validação da carga esperada.

### 42. P05-25
Qual evidência de laboratório é mais diretamente adequada para validar CLUSTER BY AUTO?
- A. Confirmar elegibilidade e métricas após manutenção.
- B. Comparar primeira execução e leitura repetida mantendo condições equivalentes.
- C. Medir leitura de arquivos e tempo para filtros representativos.
- D. Alterar e excluir registros e conferir metadados de mudanças.

### 43. P01-14
Qual descrição técnica corresponde melhor a Auto Loader e pipeline declarativo?
- A. A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.
- B. Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.
- C. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.
- D. AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.

### 44. P05-24
Qual evidência de laboratório é mais diretamente adequada para validar Liquid clustering?
- A. Medir leitura de arquivos e tempo para filtros representativos.
- B. Verificar configuração e histórico de manutenção de objetos elegíveis.
- C. Medir número e distribuição de tamanhos de arquivos.
- D. Comparar arquivos afetados e métricas de escrita em laboratório.

### 45. P03-26
Qual evidência de laboratório é mais diretamente adequada para validar Expectations warn?
- A. Comparar amostra rotulada com saída e medir erro/custo.
- B. Inserir nulo em ambiente de teste e confirmar falha esperada.
- C. Criar dois pedidos no mesmo horário e confirmar desempate.
- D. Inserir dado ruim e conferir métrica e presença no destino.

### 46. P01-03
Uma transformação usa função nativa disponível no Spark, mas foi implementada como Python UDF linha a linha. Qual melhoria inicial?
- A. Mover a lógica para um loop no driver.
- B. Executar collect para cada linha.
- C. Aumentar apenas o número de partições de saída.
- D. Substituir pela função nativa e comparar plano e tempo.

### 47. P01-27
Qual evidência de laboratório é mais diretamente adequada para validar Jobs e controle de fluxo?
- A. Inverter a chegada de dois eventos e conferir intervalos históricos.
- B. Comparar execuções representativas e registrar custo e duração.
- C. Simular uma falha e verificar que apenas a ramificação permitida executa.
- D. Adicionar segundo lote e conferir que o primeiro não foi duplicado.

### 48. P02-14
Qual descrição técnica corresponde melhor a Append-only?
- A. Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.
- B. Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.
- C. O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.
- D. Para consumidores fora do Databricks, o protocolo aberto permite acesso autorizado a dados compartilhados em clientes compatíveis; configure credenciais seguras e revogação.

### 49. P09-08
Consultas repetem complexa agregação diária e podem aceitar atualização agendada. Qual objeto?
- A. Materialized view da agregação.
- B. Tabela temporária recriada por visual.
- C. COLLECT no driver de cada consulta.
- D. Exportar toda fato como CSV.

### 50. P05-12
Qual descrição técnica corresponde melhor a Predictive Optimization?
- A. Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.
- B. CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.
- C. Estatísticas e organização de arquivos permitem evitar leituras desnecessárias quando predicados são compatíveis. Query profile ajuda verificar bytes e arquivos lidos.
- D. Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela.

### 51. P01-11
Qual descrição técnica corresponde melhor a Projeto modular e Bundles?
- A. Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias.
- B. Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.
- C. Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.
- D. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.

### 52. P04-24
Qual evidência de laboratório é mais diretamente adequada para validar Jobs API e CLI?
- A. Verificar timestamp máximo de origem e destino em janela acordada.
- B. Calcular duração mediana por job em dois períodos comparáveis.
- C. Testar paginação e distinguir execução falha de erro na chamada.
- D. Localizar identidade, horário e ação auditada.

### 53. P03-16
Qual descrição técnica corresponde melhor a Expectations warn?
- A. Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.
- B. Funções de janela mantêm granularidade por linha e calculam ranking, acumulados e diferenças com partição e ordenação determinísticas.
- C. Expectations registram regras de qualidade e podem manter, descartar ou falhar conforme política. Em modo warn, registros inválidos permanecem e métricas ajudam investigação.
- D. VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação.

### 54. P03-21
Qual evidência de laboratório é mais diretamente adequada para validar Window functions?
- A. Inserir payloads de estruturas diferentes e verificar extração e nulos.
- B. Contar e listar chaves órfãs com dados conhecidos.
- C. Criar dois pedidos no mesmo horário e confirmar desempate.
- D. Comparar soma e contagem por chave antes e depois do join.

### 55. P09-15
Qual descrição técnica corresponde melhor a Delta e Iceberg layout?
- A. Ambos têm metadados de tabela; dimensione arquivos e estratégia de layout de acordo com grão, volume e filtros, considerando recursos do formato suportados.
- B. Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado.
- C. Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção.
- D. Razões, percentuais e médias muitas vezes devem ser recalculados no nível de agregação, não somados. Documente numerador e denominador.

### 56. P08-05
Um lote de 3 de março falhou, mas os outros dias estão corretos. Qual ação?
- A. Excluir toda tabela primeiro.
- B. Reprocessar anos de histórico sem justificativa.
- C. Modificar código para data fixa em produção.
- D. Reparar/reexecutar com parâmetro de data definido e escrita idempotente.

### 57. P06-01
Analistas devem consultar uma única tabela sem editar dados. Qual concessão?
- A. Account admin para todos.
- B. MODIFY sem necessidade.
- C. USE CATALOG, USE SCHEMA e SELECT na tabela necessária.
- D. ALL PRIVILEGES em todos os catálogos.

### 58. P01-15
Qual descrição técnica corresponde melhor a Streaming table vs materialized view?
- A. Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias.
- B. Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.
- C. Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.
- D. AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.

### 59. P05-10
Uma tabela pequena recebe poucos registros por ID e ficou com milhares de partições. Qual recomendação?
- A. Eliminar métricas de tamanho de arquivo.
- B. Adicionar mais partições por timestamp único.
- C. Manter um arquivo por registro.
- D. Reavaliar particionamento de alta cardinalidade e consolidar layout adequado.

### 60. P01-01
Uma equipe tem três cópias de notebooks e configurações divergentes entre dev e prod. Qual desenho torna as implantações reprodutíveis?
- A. Manter notebooks com caminhos e tokens fixos.
- B. Empacotar módulos Python e declarar recursos em um bundle com targets separados.
- C. Usar somente um workspace para todos os ambientes.
- D. Copiar manualmente notebooks por workspace.
