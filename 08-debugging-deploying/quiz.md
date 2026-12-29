# Questões originais — módulo 08

30 questões de múltipla escolha (10 casos, 10 conceitos, 10 validações). Responda antes de abrir o gabarito.

### P08-01
Um job demorou muito após adicionar join. Onde olhar para comparar stages e tarefas?
- A. Spark UI e métricas de shuffle/skew.
- B. Apenas número de células do notebook.
- C. Somente tabela de billing.
- D. O nome do job.

### P08-02
O driver informa sucesso parcial e executores perdem memória durante transformação. Qual evidência revisar?
- A. Somente descrição do catálogo.
- B. Arquivo README do projeto.
- C. Alterar grants sem verificar.
- D. Logs do executor, stack trace e métricas do stage afetado.

### P08-03
Uma consulta SQL ficou lenta após alterar filtro. Qual técnica?
- A. Executar SELECT * em todos os dados.
- B. Aumentar timeout e não medir.
- C. Comparar query profiles e métricas de arquivos/bytes lidos.
- D. Eliminar todos os filtros.

### P08-04
Após falha na última tarefa, ingestão anterior terminou corretamente. Qual opção avaliar?
- A. Marcar tarefa como sucesso sem executar.
- B. Refazer tudo sempre, mesmo se gravações forem não idempotentes.
- C. Repair run com tarefas necessárias, após corrigir causa e validar idempotência.
- D. Apagar destino sem confirmação.

### P08-05
Um lote de 3 de março falhou, mas os outros dias estão corretos. Qual ação?
- A. Excluir toda tabela primeiro.
- B. Reprocessar anos de histórico sem justificativa.
- C. Modificar código para data fixa em produção.
- D. Reparar/reexecutar com parâmetro de data definido e escrita idempotente.

### P08-06
Uma pipeline reporta falha de expectation. Qual evidência é mais útil?
- A. Reinstalar VS Code.
- B. Nome do catálogo em outro ambiente.
- C. Evento da atualização e regra específica com métricas/erro.
- D. Apenas custo mensal total.

### P08-07
Uma mudança YAML altera task e paths, antes do deploy qual etapa?
- A. Copiar a task pela UI.
- B. Excluir recursos existentes.
- C. databricks bundle validate -t dev e revisão de mudanças.
- D. Implantar direto em prod para descobrir erros.

### P08-08
O mesmo projeto precisa usar catálogos dev e prod sem alterar código. Qual solução?
- A. Hardcode de catálogo prod em todas as tarefas.
- B. Usar paths locais do desenvolvedor.
- C. Duplicar todo código por ambiente.
- D. Variáveis e overrides por target com código comum.

### P08-09
Dois desenvolvedores alteram a mesma pipeline sem revisão. Qual processo?
- A. Enviar código por chat sem commit.
- B. Editar sempre direto em prod.
- C. Branches, pull request, testes e deploy a partir de código versionado.
- D. Compartilhar único notebook sem histórico.

### P08-10
Um deploy introduziu erro funcional e já escreveu dados incorretos. Qual resposta?
- A. Apenas fazer git revert e assumir dados corretos.
- B. Apagar a conta de produção.
- C. Restaurar código aprovado e avaliar impacto/recuperação dos dados separadamente.
- D. Desligar todo monitoramento.

### P08-11
Qual descrição técnica corresponde melhor a Spark UI?
- A. Spark UI mostra stages, tarefas, shuffle, spill e distribuição de duração. Use para localizar gargalo antes de mudar configurações.
- B. Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.
- C. Correlacione event logs, detalhes da atualização e Spark UI para localizar falha de flow ou expectativa. Diferencie erro de dados e infraestrutura.
- D. Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis.

### P08-12
Qual descrição técnica corresponde melhor a Driver e executor logs?
- A. Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos.
- B. Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis.
- C. Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura.
- D. Driver coordena a execução e logs indicam falhas de planejamento e aplicação; logs de executores ajudam tarefas distribuídas e memória. Relacione horário, erro e contexto.

### P08-13
Qual descrição técnica corresponde melhor a Query profile?
- A. Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.
- B. Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis.
- C. Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos.
- D. Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload.

### P08-14
Qual descrição técnica corresponde melhor a Job repair?
- A. Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura.
- B. Parâmetros permitem reprocessar janela específica sem edição do código. Registre valores efetivos e valide dependências e side effects.
- C. Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload.
- D. Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.

### P08-15
Qual descrição técnica corresponde melhor a Parameter overrides?
- A. Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.
- B. Parâmetros permitem reprocessar janela específica sem edição do código. Registre valores efetivos e valide dependências e side effects.
- C. Spark UI mostra stages, tarefas, shuffle, spill e distribuição de duração. Use para localizar gargalo antes de mudar configurações.
- D. Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos.

### P08-16
Qual descrição técnica corresponde melhor a Pipeline diagnostics?
- A. Git folders integram controle de versão de notebooks/código. Use revisão e automação para testes e deploy; evite alterações manuais divergentes.
- B. Correlacione event logs, detalhes da atualização e Spark UI para localizar falha de flow ou expectativa. Diferencie erro de dados e infraestrutura.
- C. Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos.
- D. Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.

### P08-17
Qual descrição técnica corresponde melhor a Bundle validation?
- A. Git folders integram controle de versão de notebooks/código. Use revisão e automação para testes e deploy; evite alterações manuais divergentes.
- B. Correlacione event logs, detalhes da atualização e Spark UI para localizar falha de flow ou expectativa. Diferencie erro de dados e infraestrutura.
- C. Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload.
- D. Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.

### P08-18
Qual descrição técnica corresponde melhor a Targets e deployment?
- A. Git folders integram controle de versão de notebooks/código. Use revisão e automação para testes e deploy; evite alterações manuais divergentes.
- B. Driver coordena a execução e logs indicam falhas de planejamento e aplicação; logs de executores ajudam tarefas distribuídas e memória. Relacione horário, erro e contexto.
- C. Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos.
- D. Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.

### P08-19
Qual descrição técnica corresponde melhor a Git Folders e CI/CD?
- A. Git folders integram controle de versão de notebooks/código. Use revisão e automação para testes e deploy; evite alterações manuais divergentes.
- B. Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload.
- C. Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.
- D. Driver coordena a execução e logs indicam falhas de planejamento e aplicação; logs de executores ajudam tarefas distribuídas e memória. Relacione horário, erro e contexto.

### P08-20
Qual descrição técnica corresponde melhor a Rollback e recuperação?
- A. Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura.
- B. Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis.
- C. Driver coordena a execução e logs indicam falhas de planejamento e aplicação; logs de executores ajudam tarefas distribuídas e memória. Relacione horário, erro e contexto.
- D. Parâmetros permitem reprocessar janela específica sem edição do código. Registre valores efetivos e valide dependências e side effects.

### P08-21
Qual evidência de laboratório é mais diretamente adequada para validar Spark UI?
- A. Em laboratório, reproduzir alteração, recuperar e reconciliar dados.
- B. Localizar erro correspondente à tarefa e horário.
- C. Identificar stage dominante e comparar bytes de shuffle.
- D. Registrar baseline e comparação após ajuste.

### P08-22
Qual evidência de laboratório é mais diretamente adequada para validar Driver e executor logs?
- A. Validar bundle no target de desenvolvimento sem executar em produção.
- B. Localizar erro correspondente à tarefa e horário.
- C. Verificar resolução das variáveis para cada target.
- D. Simular PR com teste falhando e confirmar bloqueio.

### P08-23
Qual evidência de laboratório é mais diretamente adequada para validar Query profile?
- A. Identificar stage dominante e comparar bytes de shuffle.
- B. Registrar baseline e comparação após ajuste.
- C. Verificar resolução das variáveis para cada target.
- D. Simular falha em último step e confirmar execução reparada.

### P08-24
Qual evidência de laboratório é mais diretamente adequada para validar Job repair?
- A. Simular falha em último step e confirmar execução reparada.
- B. Em laboratório, reproduzir alteração, recuperar e reconciliar dados.
- C. Identificar stage dominante e comparar bytes de shuffle.
- D. Verificar resolução das variáveis para cada target.

### P08-25
Qual evidência de laboratório é mais diretamente adequada para validar Parameter overrides?
- A. Testar janela isolada e verificar que dias vizinhos não mudaram.
- B. Simular falha em último step e confirmar execução reparada.
- C. Registrar baseline e comparação após ajuste.
- D. Localizar erro correspondente à tarefa e horário.

### P08-26
Qual evidência de laboratório é mais diretamente adequada para validar Pipeline diagnostics?
- A. Testar janela isolada e verificar que dias vizinhos não mudaram.
- B. Validar bundle no target de desenvolvimento sem executar em produção.
- C. Localizar erro correspondente à tarefa e horário.
- D. Reproduzir com registro sintético inválido e identificar regra.

### P08-27
Qual evidência de laboratório é mais diretamente adequada para validar Bundle validation?
- A. Validar bundle no target de desenvolvimento sem executar em produção.
- B. Simular falha em último step e confirmar execução reparada.
- C. Identificar stage dominante e comparar bytes de shuffle.
- D. Registrar baseline e comparação após ajuste.

### P08-28
Qual evidência de laboratório é mais diretamente adequada para validar Targets e deployment?
- A. Simular PR com teste falhando e confirmar bloqueio.
- B. Registrar baseline e comparação após ajuste.
- C. Verificar resolução das variáveis para cada target.
- D. Localizar erro correspondente à tarefa e horário.

### P08-29
Qual evidência de laboratório é mais diretamente adequada para validar Git Folders e CI/CD?
- A. Simular PR com teste falhando e confirmar bloqueio.
- B. Verificar resolução das variáveis para cada target.
- C. Registrar baseline e comparação após ajuste.
- D. Localizar erro correspondente à tarefa e horário.

### P08-30
Qual evidência de laboratório é mais diretamente adequada para validar Rollback e recuperação?
- A. Testar janela isolada e verificar que dias vizinhos não mudaram.
- B. Em laboratório, reproduzir alteração, recuperar e reconciliar dados.
- C. Validar bundle no target de desenvolvimento sem executar em produção.
- D. Verificar resolução das variáveis para cada target.
