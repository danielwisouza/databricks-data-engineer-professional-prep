# Gabarito do simulado A

1. **D (P01-18)** — A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.

2. **C (P07-17)** — Descrições de catálogo, schema, tabela e coluna ajudam entendimento de significado, granularidade e limites de uso. Não colocar PII ou segredos em metadados.

3. **D (P01-08)** — A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.

4. **C (P07-13)** — USE SCHEMA é requisito de uso do namespace, separado dos privilégios de dados. Conferir também acesso ao catálogo.

5. **D (P08-14)** — Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.

6. **B (P05-26)** — Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso. A evidência proposta é: Comparar primeira execução e leitura repetida mantendo condições equivalentes.

7. **D (P02-30)** — Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem. A evidência proposta é: Testar consulta limitada, permissões e impacto na fonte.

8. **B (P09-04)** — SCD2 mantém versões efetivas com intervalo e chave. Fatos históricas precisam associar dimensão válida no momento do evento.

9. **A (P03-13)** — Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.

10. **C (P08-10)** — Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura.

11. **C (P04-28)** — Notificações de tarefas/jobs podem alertar falhas, duração e status. A configuração deve indicar responsável e procedimento de resposta. A evidência proposta é: Forçar uma falha controlada e confirmar a notificação.

12. **B (P04-04)** — APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros.

13. **C (P01-24)** — Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets. A evidência proposta é: Adicionar segundo lote e conferir que o primeiro não foi duplicado.

14. **B (P08-30)** — Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura. A evidência proposta é: Em laboratório, reproduzir alteração, recuperar e reconciliar dados.

15. **A (P01-23)** — Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas. A evidência proposta é: Comparar resultados e plano de execução entre as duas implementações.

16. **C (P05-13)** — Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.

17. **B (P06-06)** — Hash, tokenização, supressão e generalização têm propósitos diferentes; pseudonimizar não garante anonimato irreversível. Controle reidentificação e chaves.

18. **B (P02-24)** — Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores. A evidência proposta é: Reprocessar lote e verificar comportamento de duplicatas conforme desenho.

19. **D (P05-05)** — Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela.

20. **B (P07-19)** — Gerencie acesso por grupos e processualmente, evitando grants individuais desnecessários. Revogação direta não elimina permissões por outros caminhos.

21. **D (P03-03)** — Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.

22. **B (P02-13)** — Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.

23. **C (P02-25)** — O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas. A evidência proposta é: Gerar insert, update e delete de teste e comparar estado final.

24. **C (P02-06)** — Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.

25. **A (P01-07)** — Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.

26. **D (P06-27)** — Aplique classificação e controles ao fluxo inteiro, incluindo quarentena, logs, sinks e acesso a Bronze. Dados de teste devem ser sintéticos. A evidência proposta é: Testar amostras sintéticas e inspecionar saídas e logs autorizados.

27. **C (P04-20)** — Monitoramento deve levar a ações reproduzíveis. Registre sintomas, logs, impacto, passos de triagem e escalonamento, sem expor dados sensíveis.

28. **C (P06-02)** — ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.

29. **B (P02-08)** — Para consumidores fora do Databricks, o protocolo aberto permite acesso autorizado a dados compartilhados em clientes compatíveis; configure credenciais seguras e revogação.

30. **A (P01-28)** — A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência. A evidência proposta é: Comparar execuções representativas e registrar custo e duração.

31. **C (P04-07)** — Crie alertas baseados em consumo comparável, tags, janela e limiares; diferencie crescimento de volume de regressão de eficiência.

32. **D (P05-03)** — Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.

33. **D (P03-15)** — Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.

34. **B (P01-22)** — Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo. A evidência proposta é: Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.

35. **A (P01-09)** — Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.

36. **B (P06-25)** — Máscaras alteram valor retornado a usuários sem privilégio apropriado, sem necessariamente alterar dado original. Avalie política e acesso a caminhos físicos. A evidência proposta é: Verificar valor mascarado para usuário restrito e integral para autorizado.

37. **A (P05-23)** — Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior. A evidência proposta é: Comparar arquivos afetados e métricas de escrita em laboratório.

38. **C (P08-28)** — Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos. A evidência proposta é: Verificar resolução das variáveis para cada target.

39. **C (P03-24)** — VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação. A evidência proposta é: Inserir payloads de estruturas diferentes e verificar extração e nulos.

40. **A (P08-11)** — Spark UI mostra stages, tarefas, shuffle, spill e distribuição de duração. Use para localizar gargalo antes de mudar configurações.

41. **D (P04-09)** — O sucesso técnico de execução não prova que o dado está atualizado. Meça último evento válido ou última carga, atraso e cobertura por fonte.

42. **A (P05-25)** — Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela. A evidência proposta é: Confirmar elegibilidade e métricas após manutenção.

43. **B (P01-14)** — Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.

44. **A (P05-24)** — Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento. A evidência proposta é: Medir leitura de arquivos e tempo para filtros representativos.

45. **D (P03-26)** — Expectations registram regras de qualidade e podem manter, descartar ou falhar conforme política. Em modo warn, registros inválidos permanecem e métricas ajudam investigação. A evidência proposta é: Inserir dado ruim e conferir métrica e presença no destino.

46. **D (P01-03)** — Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.

47. **C (P01-27)** — Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias. A evidência proposta é: Simular uma falha e verificar que apenas a ramificação permitida executa.

48. **B (P02-14)** — Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.

49. **A (P09-08)** — Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.

50. **D (P05-12)** — Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela.

51. **A (P01-11)** — Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias.

52. **C (P04-24)** — APIs, CLI e SDK permitem ler status, detalhes e tarefas com autenticação adequada, paginação e tratamento de erros. A evidência proposta é: Testar paginação e distinguir execução falha de erro na chamada.

53. **C (P03-16)** — Expectations registram regras de qualidade e podem manter, descartar ou falhar conforme política. Em modo warn, registros inválidos permanecem e métricas ajudam investigação.

54. **C (P03-21)** — Funções de janela mantêm granularidade por linha e calculam ranking, acumulados e diferenças com partição e ordenação determinísticas. A evidência proposta é: Criar dois pedidos no mesmo horário e confirmar desempate.

55. **A (P09-15)** — Ambos têm metadados de tabela; dimensione arquivos e estratégia de layout de acordo com grão, volume e filtros, considerando recursos do formato suportados.

56. **D (P08-05)** — Parâmetros permitem reprocessar janela específica sem edição do código. Registre valores efetivos e valide dependências e side effects.

57. **C (P06-01)** — Atribua privilégios mínimos a grupos e identidades, distinguindo USE CATALOG, USE SCHEMA, SELECT, MODIFY e permissões de workspace.

58. **B (P01-15)** — Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.

59. **D (P05-10)** — Escolha layout conforme tamanho, grão e padrões de consulta. Particionamento excessivo gera arquivos pequenos; ZORDER e liquid clustering são alternativas, não técnicas a empilhar sem critério.

60. **B (P01-01)** — Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias.
