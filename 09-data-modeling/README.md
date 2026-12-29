# Módulo 09 — Data Modeling (5%)

## Objetivo
Praticar decisões de engenharia de dados em cenário produtivo. Use o guia e a documentação para verificar restrições específicas do runtime/edição.

- [Guia oficial Professional — 09/10/2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf)
- [Referência técnica](https://docs.databricks.com/aws/en/ldp/best-practices)

## Teoria e situações de produção

### 1. Grão da fato
Defina um registro por evento de negócio antes das agregações. Medidas e dimensões devem respeitar esse grão para evitar dupla contagem.

**Decisão prática:** A fato deve armazenar itens de pedidos com múltiplos produtos. Qual chave lógica? Pedido + item (ou identificador único da linha).

**Como comprovar:** Conferir unicidade no grão definido.

### 2. Modelo estrela
Fatos guardam eventos/medidas; dimensões descrevem entidades. Relações muitos-para-um evitam multiplicação e facilitam agregações.

**Decisão prática:** Dashboard reúne vendas por região, produto e período. Qual modelo? Fato de vendas com dimensões de produto, loja e calendário.

**Como comprovar:** Comparar resultado do modelo estrela com consulta detalhada.

### 3. SCD Type 1
SCD1 substitui atributos pelo estado atual; use quando histórico de mudança não é requerido. Preserve idempotência.

**Decisão prática:** Uma correção ortográfica de nome precisa aparecer em relatórios atuais sem histórico. Qual estratégia? SCD Type 1 para o atributo corrigido.

**Como comprovar:** Aplicar correção e verificar uma versão atual por chave.

### 4. SCD Type 2
SCD2 mantém versões efetivas com intervalo e chave. Fatos históricas precisam associar dimensão válida no momento do evento.

**Decisão prática:** A categoria de cliente muda e relatórios antigos devem refletir a categoria da época. Qual estratégia? SCD2 com data de vigência e join temporal correto.

**Como comprovar:** Alterar categoria e validar dois eventos antes/depois da mudança.

### 5. Delta e Iceberg layout
Ambos têm metadados de tabela; dimensione arquivos e estratégia de layout de acordo com grão, volume e filtros, considerando recursos do formato suportados.

**Decisão prática:** Uma tabela recebe pequenas cargas por minuto e gera milhares de arquivos. O que avaliar? Compactação/manutenção e layout adequado à leitura.

**Como comprovar:** Medir distribuição de tamanho e tempo de leitura antes/depois.

### 6. Particionamento
Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves.

**Decisão prática:** Uma grande tabela consultada por dia tem muitas linhas em cada dia. Qual possível layout? Avaliar particionamento por data ou clustering conforme workload e tamanho.

**Como comprovar:** Comparar volume por partição e filtros representativos.

### 7. Clustering para relações
Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção.

**Decisão prática:** Relatórios filtram cliente e período frequentemente, mas layout atual não ajuda. Qual ação? Avaliar clustering em chaves de acesso representativas.

**Como comprovar:** Medir bytes e arquivos por filtro antes/depois.

### 8. Materialized views
Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.

**Decisão prática:** Consultas repetem complexa agregação diária e podem aceitar atualização agendada. Qual objeto? Materialized view da agregação.

**Como comprovar:** Comparar tempo de consulta e correção após atualização.

### 9. Metric Views
Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado.

**Decisão prática:** Três dashboards calculam receita líquida com fórmulas diferentes. O que centralizar? Definição de métrica governada em Metric View.

**Como comprovar:** Comparar resultados em consumidores usando mesma definição.

### 10. Medidas não aditivas
Razões, percentuais e médias muitas vezes devem ser recalculados no nível de agregação, não somados. Documente numerador e denominador.

**Decisão prática:** Dashboard precisa percentual de cancelamento mensal a partir de dias com volumes diferentes. Qual cálculo? Soma de cancelamentos dividida pela soma de pedidos.

**Como comprovar:** Comparar o resultado com cálculo sobre os eventos originais.

## Checklist
- [ ] Grão da fato
- [ ] Modelo estrela
- [ ] SCD Type 1
- [ ] SCD Type 2
- [ ] Delta e Iceberg layout
- [ ] Particionamento
- [ ] Clustering para relações
- [ ] Materialized views
- [ ] Metric Views
- [ ] Medidas não aditivas

## Estudo
- [PowerPoint editável](study-guide.pptx)
- [PDF do módulo](study-guide.pdf)
- [Laboratório](lab.md)
- [30 questões](quiz.md)
- [Gabarito comentado](answers.md)
- Registre erros e progresso em docs/ antes de avançar.
