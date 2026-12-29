# Módulo 01 — Developing Code for Data Processing (23%)

## Objetivo
Praticar decisões de engenharia de dados em cenário produtivo. Use o guia e a documentação para verificar restrições específicas do runtime/edição.

- [Guia oficial Professional — 09/10/2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf)
- [Referência técnica](https://docs.databricks.com/aws/en/ldp/concepts/)

## Teoria e situações de produção

### 1. Projeto modular e Bundles
Separe código reutilizável, testes, recursos YAML e configuração por alvo. O mesmo artefato deve ser promovido entre ambientes, com parâmetros e identidades próprias.

**Decisão prática:** Uma equipe tem três cópias de notebooks e configurações divergentes entre dev e prod. Qual desenho torna as implantações reprodutíveis? Empacotar módulos Python e declarar recursos em um bundle com targets separados.

**Como comprovar:** Validar o bundle e comparar configurações dos alvos sem publicar credenciais.

### 2. Dependências Python
Fixe versões compatíveis e distribua wheels ou dependências no ambiente apropriado; confirme runtime, plataforma e logs de instalação antes de alterar tudo.

**Decisão prática:** Um wheel funciona no cluster interativo mas falha na execução serverless do job. Qual diagnóstico é mais útil? Verificar dependências, versão Python e ambiente configurado na tarefa.

**Como comprovar:** Reproduzir a falha no mesmo ambiente e verificar import e versão instalada.

### 3. UDFs
Priorize funções SQL/Spark nativas; escolha Pandas UDF vetorizada quando houver lógica por lote de dados que não cabe nas expressões nativas. Funções de catálogo podem ser governadas e reutilizadas.

**Decisão prática:** Uma transformação usa função nativa disponível no Spark, mas foi implementada como Python UDF linha a linha. Qual melhoria inicial? Substituir pela função nativa e comparar plano e tempo.

**Como comprovar:** Comparar resultados e plano de execução entre as duas implementações.

### 4. Auto Loader e pipeline declarativo
Use descoberta incremental de arquivos com checkpoint e estratégia explícita de schema. Uma pipeline declarativa gerencia dependências e estados de seus datasets.

**Decisão prática:** Arquivos JSON chegam continuamente a um volume; a equipe quer evitar listar e reprocessar todos a cada rodada. Qual abordagem? Auto Loader em uma streaming table com configuração de schema e estado.

**Como comprovar:** Adicionar segundo lote e conferir que o primeiro não foi duplicado.

### 5. Streaming table vs materialized view
Streaming tables processam dados incrementais, tipicamente append ou CDC. Materialized views mantêm um resultado de consulta atualizado, adequado a agregações e mudanças de origem conforme suporte de atualização.

**Decisão prática:** Um agregado de vendas deve refletir correções de pedidos antigos na próxima atualização. Qual objeto é mais adequado? Materialized view com atualização planejada.

**Como comprovar:** Corrigir um pedido antigo e verificar se a próxima atualização muda o total.

### 6. AUTO CDC e SCD
AUTO CDC ordena eventos por coluna de sequência e aplica chaves e exclusões; SCD1 mantém estado atual, SCD2 mantém versões históricas. Não confie na ordem de chegada.

**Decisão prática:** Os eventos de cliente chegam fora de ordem e é necessário manter histórico de alterações. Qual estratégia? AUTO CDC com sequência de negócio e SCD Type 2.

**Como comprovar:** Inverter a chegada de dois eventos e conferir intervalos históricos.

### 7. Jobs e controle de fluxo
Lakeflow Jobs permite DAGs, parâmetros, dependências, condições If/Else e For Each. Use execução condicional para impedir etapas desnecessárias.

**Decisão prática:** O processo deve transformar apenas os países cuja carga terminou com sucesso. Como organizar? Usar dependências, condições e For Each para o conjunto parametrizado.

**Como comprovar:** Simular uma falha e verificar que apenas a ramificação permitida executa.

### 8. Escolha de compute
A computação deve atender ao tipo de tarefa, bibliotecas e SLA; avalie serverless quando suportado, memória elevada quando o perfil demonstra necessidade e custo versus latência.

**Decisão prática:** Um job com biblioteca compatível e baixa frequência tem grande tempo de provisionamento. O que avaliar primeiro? Serverless para a tarefa suportada, medindo custo e tempo total.

**Como comprovar:** Comparar execuções representativas e registrar custo e duração.

### 9. Testes Spark
Testes unitários validam transformações isoladas e schema; integração verifica entrada, processamento e saída. assertDataFrameEqual e assertSchemaEqual apoiam verificações com dados pequenos.

**Decisão prática:** Uma refatoração altera tipos de colunas sem mudar as contagens. Como detectar? Teste de schema e comparação de DataFrames representativos.

**Como comprovar:** Demonstrar falha do teste ao mudar deliberadamente um tipo.

### 10. Watermark, checkpoint e foreachBatch
Watermark limita o estado associado a eventos tardios de acordo com a semântica da operação. Checkpoint recupera offsets e estado; foreachBatch exige idempotência do destino para evitar efeitos duplicados.

**Decisão prática:** Uma escrita foreachBatch repete um microbatch após falha no destino. Como proteger contra duplicatas? Usar chave ou batch ID estável para escrita idempotente e preservar checkpoint.

**Como comprovar:** Reexecutar o mesmo batch e conferir mesmas chaves e contagens.

## Checklist
- [ ] Projeto modular e Bundles
- [ ] Dependências Python
- [ ] UDFs
- [ ] Auto Loader e pipeline declarativo
- [ ] Streaming table vs materialized view
- [ ] AUTO CDC e SCD
- [ ] Jobs e controle de fluxo
- [ ] Escolha de compute
- [ ] Testes Spark
- [ ] Watermark, checkpoint e foreachBatch

## Estudo
- [PowerPoint editável](study-guide.pptx)
- [PDF do módulo](study-guide.pdf)
- [Laboratório](lab.md)
- [30 questões](quiz.md)
- [Gabarito comentado](answers.md)
- Registre erros e progresso em docs/ antes de avançar.
