# Módulo 05 — Cost & Performance Optimization (15%)

## Objetivo
Praticar decisões de engenharia de dados em cenário produtivo. Use o guia e a documentação para verificar restrições específicas do runtime/edição.

- [Guia oficial Professional — 09/10/2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf)
- [Referência técnica](https://docs.databricks.com/aws/en/optimizations/)

## Teoria e situações de produção

### 1. UC managed tables
Unity Catalog gerencia localização e ciclo de vida de tabelas managed; recursos de manutenção automatizada podem reduzir esforço quando habilitados e suportados.

**Decisão prática:** Uma equipe mantém rotinas manuais em dezenas de tabelas e quer reduzir manutenção operacional. O que avaliar? Managed tables com manutenção e predictive optimization aplicáveis.

**Como comprovar:** Confirmar elegibilidade e mecanismo de manutenção da tabela.

### 2. Predictive Optimization
Pode executar manutenção como OPTIMIZE, VACUUM e ANALYZE em managed tables suportadas. Confirme configuração, retenção e histórico antes de depender dela.

**Decisão prática:** A equipe precisa automatizar manutenção de tabelas managed. Qual opção avaliar? Predictive Optimization respeitando requisitos e políticas de retenção.

**Como comprovar:** Verificar configuração e histórico de manutenção de objetos elegíveis.

### 3. Deletion vectors
Deletion vectors representam modificações de linhas sem reescrever imediatamente todo arquivo quando a tabela e operação suportam o recurso; podem exigir manutenção posterior.

**Decisão prática:** Um Delta grande recebe pequenas exclusões frequentes. Qual técnica pode reduzir reescrita imediata? Deletion vectors com compatibilidade verificada.

**Como comprovar:** Comparar arquivos afetados e métricas de escrita em laboratório.

### 4. Liquid clustering
Liquid clustering organiza dados por chaves de acesso e permite evoluir layout sem necessidade de partições fixas. Não combine indiscriminadamente com ZORDER/particionamento.

**Decisão prática:** Consultas de uma tabela grande mudaram de filtros por data para cliente e região. Qual estratégia avaliar? Liquid clustering com chaves alinhadas ao workload.

**Como comprovar:** Medir leitura de arquivos e tempo para filtros representativos.

### 5. CLUSTER BY AUTO
Clustering automático pode escolher chaves com base em padrões de consulta quando suportado. Não assumir suporte para qualquer runtime e tipo de tabela.

**Decisão prática:** Uma tabela managed tem workload variável e a equipe não quer manter chaves manualmente. O que avaliar? CLUSTER BY AUTO quando elegível, com validação de desempenho.

**Como comprovar:** Confirmar elegibilidade e métricas após manutenção.

### 6. Cache
Delta/disk cache acelera leituras repetidas de arquivos remotos quando disponível; não substitui persistência e não garante ganho no primeiro acesso.

**Decisão prática:** Consultas repetem leitura dos mesmos arquivos em compute compatível. Qual técnica pode reduzir I/O remoto? Cache de dados apropriado e comparação de execuções quentes/frias.

**Como comprovar:** Comparar primeira execução e leitura repetida mantendo condições equivalentes.

### 7. Change Data Feed
CDF expõe mudanças por versão/commit após habilitação e respeita retenção disponível. Permite consumidores incrementais processarem inserts, updates e deletes.

**Decisão prática:** Uma tabela atualiza pedidos existentes e o consumidor só quer mudanças posteriores a uma versão. Qual opção? Ler CDF com ponto inicial válido e aplicar mudanças idempotentes.

**Como comprovar:** Alterar e excluir registros e conferir metadados de mudanças.

### 8. Data skipping e file pruning
Estatísticas e organização de arquivos permitem evitar leituras desnecessárias quando predicados são compatíveis. Query profile ajuda verificar bytes e arquivos lidos.

**Decisão prática:** Uma consulta filtrada lê quase todos os arquivos. Qual análise inicial? Verificar seletividade, estatísticas, layout e predicados no query profile.

**Como comprovar:** Comparar arquivos/bytes lidos antes e depois de ajuste.

### 9. Shuffle e skew
Shuffle redistribui dados entre partições; chaves muito concentradas podem criar tarefas desbalanceadas. Use perfil para avaliar estratégia de join e distribuição.

**Decisão prática:** Uma tarefa de join fica muito mais lenta que as demais e concentra uma chave. Qual abordagem? Identificar skew no Spark UI e avaliar estratégia de join/reparticionamento.

**Como comprovar:** Comparar duração e bytes por tarefa e verificar distribuição de chaves.

### 10. Partições, ZORDER e clustering
Escolha layout conforme tamanho, grão e padrões de consulta. Particionamento excessivo gera arquivos pequenos; ZORDER e liquid clustering são alternativas, não técnicas a empilhar sem critério.

**Decisão prática:** Uma tabela pequena recebe poucos registros por ID e ficou com milhares de partições. Qual recomendação? Reavaliar particionamento de alta cardinalidade e consolidar layout adequado.

**Como comprovar:** Medir número e distribuição de tamanhos de arquivos.

## Checklist
- [ ] UC managed tables
- [ ] Predictive Optimization
- [ ] Deletion vectors
- [ ] Liquid clustering
- [ ] CLUSTER BY AUTO
- [ ] Cache
- [ ] Change Data Feed
- [ ] Data skipping e file pruning
- [ ] Shuffle e skew
- [ ] Partições, ZORDER e clustering

## Estudo
- [PowerPoint editável](study-guide.pptx)
- [PDF do módulo](study-guide.pdf)
- [Laboratório](lab.md)
- [30 questões](quiz.md)
- [Gabarito comentado](answers.md)
- Registre erros e progresso em docs/ antes de avançar.
