# Gabarito do simulado B

1. **B (P04-12)** — System tables de auditoria registram eventos de acesso e administração de acordo com escopo e retenção disponíveis.

2. **A (P07-06)** — Tags organizam metadados e ajudam descoberta; tags governadas são controladas e podem participar de políticas de segurança. Não trate uma tag simples como grant.

3. **B (P01-13)** — Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.

4. **D (P02-22)** — Mudanças de schema precisam de política explícita. Preserve campos inesperados em coluna de resgate quando configurado; analise antes de promover mudanças. A evidência proposta é: Inserir registro incompatível e conferir captura do dado resgatado.

5. **C (P08-09)** — Git folders integram controle de versão de notebooks/código. Use revisão e automação para testes e deploy; evite alterações manuais divergentes.

6. **B (P05-04)** — Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.

7. **C (P02-20)** — Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem.

8. **D (P08-12)** — Driver coordena a execução e logs indicam falhas de planejamento e aplicação; logs de executores ajudam tarefas distribuídas e memória. Relacione horário, erro e contexto.

9. **C (P07-26)** — Tags organizam metadados e ajudam descoberta; tags governadas são controladas e podem participar de políticas de segurança. Não trate uma tag simples como grant. A evidência proposta é: Pesquisar objetos por tag e conferir consistência da classificação.

10. **C (P09-29)** — Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado. A evidência proposta é: Comparar resultados em consumidores usando mesma definição.

11. **A (P08-27)** — Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload. A evidência proposta é: Validar bundle no target de desenvolvimento sem executar em produção.

12. **C (P01-20)** — Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.

13. **D (P01-16)** — AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.

14. **C (P06-20)** — Segredos não devem ficar em código, argumentos expostos ou outputs. Use secret scope/credencial gerenciada suportada e restrinja seus leitores.

15. **B (P04-13)** — Tabelas de sistema de Lakeflow permitem examinar histórico de jobs e tarefas, identificadores, estados e duração conforme esquema disponível.

16. **D (P01-05)** — Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.

17. **C (P04-23)** — Tabelas de sistema de Lakeflow permitem examinar histórico de jobs e tarefas, identificadores, estados e duração conforme esquema disponível. A evidência proposta é: Calcular duração mediana por job em dois períodos comparáveis.

18. **D (P03-30)** — Left anti join localiza chaves da esquerda sem correspondência. É útil para qualidade referencial e investigação de fontes faltantes. A evidência proposta é: Contar e listar chaves órfãs com dados conhecidos.

19. **D (P01-26)** — AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada. A evidência proposta é: Inverter a chegada de dois eventos e conferir intervalos históricos.

20. **A (P05-07)** — CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.

21. **A (P02-15)** — O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.

22. **B (P05-28)** — Estatísticas e organização de arquivos permitem evitar leituras desnecessárias quando predicados são compatíveis. Query profile ajuda verificar bytes e arquivos lidos. A evidência proposta é: Comparar arquivos/bytes lidos antes e depois de ajuste.

23. **A (P02-19)** — Clean Rooms permitem colaboração sob regras, sem expor irrestritamente dados subjacentes entre organizações; analise permissões, código e resultados autorizados.

24. **B (P07-01)** — Unity Catalog estrutura objetos em catálogo, schema e objeto. Privilégios herdáveis concedidos a níveis superiores abrangem recursos subordinados compatíveis.

25. **A (P05-02)** — Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela.

26. **C (P08-03)** — Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis.

27. **C (P08-07)** — Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload.

28. **B (P02-10)** — Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem.

29. **C (P09-16)** — Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves.

30. **A (P05-14)** — Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.

31. **B (P03-08)** — Falhar a atualização é adequado quando uma violação inviabiliza a confiabilidade do resultado. Use diagnóstico e resposta operacional.

32. **B (P06-17)** — Aplique classificação e controles ao fluxo inteiro, incluindo quarentena, logs, sinks e acesso a Bronze. Dados de teste devem ser sintéticos.

33. **D (P05-16)** — Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.

34. **A (P08-01)** — Spark UI mostra stages, tarefas, shuffle, spill e distribuição de duração. Use para localizar gargalo antes de mudar configurações.

35. **C (P01-02)** — Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.

36. **D (P05-11)** — Unity Catalog gerencia localização e ciclo de vida de tabelas managed; recursos de manutenção automatizada podem reduzir esforço quando habilitados e suportados.

37. **B (P06-12)** — ACL de job, notebook e compute controla uso e administração do recurso, não substitui privilégios UC do dado.

38. **A (P05-22)** — Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela. A evidência proposta é: Verificar configuração e histórico de manutenção de objetos elegíveis.

39. **B (P05-20)** — Escolha layout conforme tamanho, grão e padrões de consulta. Particionamento excessivo gera arquivos pequenos; ZORDER e liquid clustering são alternativas, não técnicas a empilhar sem critério.

40. **A (P01-17)** — Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.

41. **D (P03-06)** — Expectations registram regras de qualidade e podem manter, descartar ou falhar conforme política. Em modo warn, registros inválidos permanecem e métricas ajudam investigação.

42. **D (P01-19)** — Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.

43. **A (P04-26)** — Alertas avaliam condição de SQL/métrica em frequência definida. Tenha limiar, janela, destinatário e ação clara; evite alertar repetidamente sem necessidade. A evidência proposta é: Simular atraso e confirmar que condição dispara, depois normalizar.

44. **A (P03-29)** — Deduplicação precisa de chave de negócio e critério de desempate; em streaming, considere watermark e estado. Não confunda duplicata com versão legítima. A evidência proposta é: Comparar a versão escolhida contra a sequência mais recente esperada.

45. **B (P03-23)** — Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos. A evidência proposta é: Comparar cálculo com dados detalhados de uma filial pequena e uma grande.

46. **D (P03-19)** — Deduplicação precisa de chave de negócio e critério de desempate; em streaming, considere watermark e estado. Não confunda duplicata com versão legítima.

47. **B (P04-03)** — Tabelas de sistema de Lakeflow permitem examinar histórico de jobs e tarefas, identificadores, estados e duração conforme esquema disponível.

48. **B (P04-05)** — Pipeline event logs registram evolução, falhas, progresso e métricas de expectativas; identifique flow e atualização relevantes.

49. **D (P02-21)** — CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados. A evidência proposta é: Conferir tipos do DataFrame e amostras após ingestão.

50. **A (P02-18)** — Para consumidores fora do Databricks, o protocolo aberto permite acesso autorizado a dados compartilhados em clientes compatíveis; configure credenciais seguras e revogação.

51. **C (P03-02)** — O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.

52. **A (P06-19)** — Um job produtivo deve rodar como identidade de serviço autorizada quando apropriado; separe credenciais, privilégios e ambientes.

53. **A (P01-12)** — Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.

54. **C (P06-05)** — Máscaras alteram valor retornado a usuários sem privilégio apropriado, sem necessariamente alterar dado original. Avalie política e acesso a caminhos físicos.

55. **B (P01-04)** — Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.

56. **B (P01-06)** — AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.

57. **C (P01-21)** — Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias. A evidência proposta é: Validar o bundle e comparar configurações dos alvos sem publicar credenciais.

58. **A (P01-10)** — Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.

59. **D (P01-25)** — Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização. A evidência proposta é: Corrigir um pedido antigo e verificar se a próxima atualização muda o total.

60. **C (P09-18)** — Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.
