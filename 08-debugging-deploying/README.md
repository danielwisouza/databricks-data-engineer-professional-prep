# Módulo 08 — Debugging and Deploying (10%)

## Objetivo
Praticar decisões de engenharia de dados em cenário produtivo. Use o guia e a documentação para verificar restrições específicas do runtime/edição.

- [Guia oficial Professional — 09/10/2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf)
- [Referência técnica](https://docs.databricks.com/aws/en/dev-tools/bundles/)

## Teoria e situações de produção

### 1. Spark UI
Spark UI mostra stages, tarefas, shuffle, spill e distribuição de duração. Use para localizar gargalo antes de mudar configurações.

**Decisão prática:** Um job demorou muito após adicionar join. Onde olhar para comparar stages e tarefas? Spark UI e métricas de shuffle/skew.

**Como comprovar:** Identificar stage dominante e comparar bytes de shuffle.

### 2. Driver e executor logs
Driver coordena a execução e logs indicam falhas de planejamento e aplicação; logs de executores ajudam tarefas distribuídas e memória. Relacione horário, erro e contexto.

**Decisão prática:** O driver informa sucesso parcial e executores perdem memória durante transformação. Qual evidência revisar? Logs do executor, stack trace e métricas do stage afetado.

**Como comprovar:** Localizar erro correspondente à tarefa e horário.

### 3. Query profile
Query profile mostra operações e métricas de consultas. Analise leitura, join, shuffle e tempo de operadores com parâmetros comparáveis.

**Decisão prática:** Uma consulta SQL ficou lenta após alterar filtro. Qual técnica? Comparar query profiles e métricas de arquivos/bytes lidos.

**Como comprovar:** Registrar baseline e comparação após ajuste.

### 4. Job repair
Job repair permite rerun de tarefas falhas ou selecionadas conforme dependências e configuração; operações devem ser idempotentes. Não é sempre necessário reiniciar todo DAG.

**Decisão prática:** Após falha na última tarefa, ingestão anterior terminou corretamente. Qual opção avaliar? Repair run com tarefas necessárias, após corrigir causa e validar idempotência.

**Como comprovar:** Simular falha em último step e confirmar execução reparada.

### 5. Parameter overrides
Parâmetros permitem reprocessar janela específica sem edição do código. Registre valores efetivos e valide dependências e side effects.

**Decisão prática:** Um lote de 3 de março falhou, mas os outros dias estão corretos. Qual ação? Reparar/reexecutar com parâmetro de data definido e escrita idempotente.

**Como comprovar:** Testar janela isolada e verificar que dias vizinhos não mudaram.

### 6. Pipeline diagnostics
Correlacione event logs, detalhes da atualização e Spark UI para localizar falha de flow ou expectativa. Diferencie erro de dados e infraestrutura.

**Decisão prática:** Uma pipeline reporta falha de expectation. Qual evidência é mais útil? Evento da atualização e regra específica com métricas/erro.

**Como comprovar:** Reproduzir com registro sintético inválido e identificar regra.

### 7. Bundle validation
Bundles declaram recursos, variáveis e targets. Validate verifica configuração antes de deploy; não comprova correção funcional do workload.

**Decisão prática:** Uma mudança YAML altera task e paths, antes do deploy qual etapa? databricks bundle validate -t dev e revisão de mudanças.

**Como comprovar:** Validar bundle no target de desenvolvimento sem executar em produção.

### 8. Targets e deployment
Targets permitem configuração por ambiente e promoção do mesmo código versionado; defina identidades, caminhos e variáveis distintos.

**Decisão prática:** O mesmo projeto precisa usar catálogos dev e prod sem alterar código. Qual solução? Variáveis e overrides por target com código comum.

**Como comprovar:** Verificar resolução das variáveis para cada target.

### 9. Git Folders e CI/CD
Git folders integram controle de versão de notebooks/código. Use revisão e automação para testes e deploy; evite alterações manuais divergentes.

**Decisão prática:** Dois desenvolvedores alteram a mesma pipeline sem revisão. Qual processo? Branches, pull request, testes e deploy a partir de código versionado.

**Como comprovar:** Simular PR com teste falhando e confirmar bloqueio.

### 10. Rollback e recuperação
Rollback de código/configuração não equivale a rollback de dados. Planeje versão anterior, recuperação de dados, compatibilidade e validação segura.

**Decisão prática:** Um deploy introduziu erro funcional e já escreveu dados incorretos. Qual resposta? Restaurar código aprovado e avaliar impacto/recuperação dos dados separadamente.

**Como comprovar:** Em laboratório, reproduzir alteração, recuperar e reconciliar dados.

## Checklist
- [ ] Spark UI
- [ ] Driver e executor logs
- [ ] Query profile
- [ ] Job repair
- [ ] Parameter overrides
- [ ] Pipeline diagnostics
- [ ] Bundle validation
- [ ] Targets e deployment
- [ ] Git Folders e CI/CD
- [ ] Rollback e recuperação

## Estudo
- [PowerPoint editável](study-guide.pptx)
- [PDF do módulo](study-guide.pdf)
- [Laboratório](lab.md)
- [30 questões](quiz.md)
- [Gabarito comentado](answers.md)
- Registre erros e progresso em docs/ antes de avançar.
