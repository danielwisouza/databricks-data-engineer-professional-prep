# Questões originais — módulo 09

30 questões de múltipla escolha (10 casos, 10 conceitos, 10 validações). Responda antes de abrir o gabarito.

### P09-01
A fato deve armazenar itens de pedidos com múltiplos produtos. Qual chave lógica?
- A. Um campo aleatório.
- B. Somente ID de cliente.
- C. Pedido + item (ou identificador único da linha).
- D. Somente dia da semana.

### P09-02
Dashboard reúne vendas por região, produto e período. Qual modelo?
- A. Fato de vendas com dimensões de produto, loja e calendário.
- B. Uma fato por visual do dashboard sem consistência.
- C. CROSS JOIN de todas as tabelas.
- D. Uma dimensão apenas com valores agregados.

### P09-03
Uma correção ortográfica de nome precisa aparecer em relatórios atuais sem histórico. Qual estratégia?
- A. SCD2 obrigatório para todo campo.
- B. SCD Type 1 para o atributo corrigido.
- C. Append de cada versão sem seleção.
- D. Excluir todas as vendas relacionadas.

### P09-04
A categoria de cliente muda e relatórios antigos devem refletir a categoria da época. Qual estratégia?
- A. Remover fatos anteriores à mudança.
- B. SCD2 com data de vigência e join temporal correto.
- C. SCD1 para sobrescrever toda história.
- D. Join apenas pelo nome sem intervalo.

### P09-05
Uma tabela recebe pequenas cargas por minuto e gera milhares de arquivos. O que avaliar?
- A. Compactação/manutenção e layout adequado à leitura.
- B. Converter tudo para texto sem metadados.
- C. Criar uma tabela por arquivo.
- D. Particionar por ID de registro.

### P09-06
Uma grande tabela consultada por dia tem muitas linhas em cada dia. Qual possível layout?
- A. Particionar por UUID único.
- B. Um arquivo por linha.
- C. Particionar por cada atributo do registro.
- D. Avaliar particionamento por data ou clustering conforme workload e tamanho.

### P09-07
Relatórios filtram cliente e período frequentemente, mas layout atual não ajuda. Qual ação?
- A. Selecionar chave aleatória.
- B. Aumentar executores sem avaliar leitura.
- C. Particionar por descrição de texto inteira.
- D. Avaliar clustering em chaves de acesso representativas.

### P09-08
Consultas repetem complexa agregação diária e podem aceitar atualização agendada. Qual objeto?
- A. Materialized view da agregação.
- B. Tabela temporária recriada por visual.
- C. COLLECT no driver de cada consulta.
- D. Exportar toda fato como CSV.

### P09-09
Três dashboards calculam receita líquida com fórmulas diferentes. O que centralizar?
- A. Definir métrica em comentário não executável.
- B. Definição de métrica governada em Metric View.
- C. Aumentar cache sem unificar lógica.
- D. Copiar três fórmulas independentes.

### P09-10
Dashboard precisa percentual de cancelamento mensal a partir de dias com volumes diferentes. Qual cálculo?
- A. Soma dos percentuais diários.
- B. Média simples dos percentuais diários sem pesos.
- C. Soma de cancelamentos dividida pela soma de pedidos.
- D. Quantidade de dias dividido por clientes.

### P09-11
Qual descrição técnica corresponde melhor a Grão da fato?
- A. Defina um registro por evento de negócio antes das agregações. Medidas e dimensões devem respeitar esse grão para evitar dupla contagem.
- B. Fatos guardam eventos/medidas; dimensões descrevem entidades. Relações muitos-para-um evitam multiplicação e facilitam agregações.
- C. Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado.
- D. Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.

### P09-12
Qual descrição técnica corresponde melhor a Modelo estrela?
- A. Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado.
- B. Fatos guardam eventos/medidas; dimensões descrevem entidades. Relações muitos-para-um evitam multiplicação e facilitam agregações.
- C. SCD1 substitui atributos pelo estado atual; use quando histórico de mudança não é requerido. Preserve idempotência.
- D. Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção.

### P09-13
Qual descrição técnica corresponde melhor a SCD Type 1?
- A. Defina um registro por evento de negócio antes das agregações. Medidas e dimensões devem respeitar esse grão para evitar dupla contagem.
- B. SCD2 mantém versões efetivas com intervalo e chave. Fatos históricas precisam associar dimensão válida no momento do evento.
- C. Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado.
- D. SCD1 substitui atributos pelo estado atual; use quando histórico de mudança não é requerido. Preserve idempotência.

### P09-14
Qual descrição técnica corresponde melhor a SCD Type 2?
- A. SCD2 mantém versões efetivas com intervalo e chave. Fatos históricas precisam associar dimensão válida no momento do evento.
- B. Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.
- C. Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves.
- D. Razões, percentuais e médias muitas vezes devem ser recalculados no nível de agregação, não somados. Documente numerador e denominador.

### P09-15
Qual descrição técnica corresponde melhor a Delta e Iceberg layout?
- A. Ambos têm metadados de tabela; dimensione arquivos e estratégia de layout de acordo com grão, volume e filtros, considerando recursos do formato suportados.
- B. Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado.
- C. Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção.
- D. Razões, percentuais e médias muitas vezes devem ser recalculados no nível de agregação, não somados. Documente numerador e denominador.

### P09-16
Qual descrição técnica corresponde melhor a Particionamento?
- A. Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.
- B. SCD1 substitui atributos pelo estado atual; use quando histórico de mudança não é requerido. Preserve idempotência.
- C. Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves.
- D. Fatos guardam eventos/medidas; dimensões descrevem entidades. Relações muitos-para-um evitam multiplicação e facilitam agregações.

### P09-17
Qual descrição técnica corresponde melhor a Clustering para relações?
- A. SCD1 substitui atributos pelo estado atual; use quando histórico de mudança não é requerido. Preserve idempotência.
- B. Fatos guardam eventos/medidas; dimensões descrevem entidades. Relações muitos-para-um evitam multiplicação e facilitam agregações.
- C. Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção.
- D. Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado.

### P09-18
Qual descrição técnica corresponde melhor a Materialized views?
- A. Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção.
- B. Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves.
- C. Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.
- D. Ambos têm metadados de tabela; dimensione arquivos e estratégia de layout de acordo com grão, volume e filtros, considerando recursos do formato suportados.

### P09-19
Qual descrição técnica corresponde melhor a Metric Views?
- A. Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado.
- B. SCD1 substitui atributos pelo estado atual; use quando histórico de mudança não é requerido. Preserve idempotência.
- C. Defina um registro por evento de negócio antes das agregações. Medidas e dimensões devem respeitar esse grão para evitar dupla contagem.
- D. Fatos guardam eventos/medidas; dimensões descrevem entidades. Relações muitos-para-um evitam multiplicação e facilitam agregações.

### P09-20
Qual descrição técnica corresponde melhor a Medidas não aditivas?
- A. Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves.
- B. Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção.
- C. Ambos têm metadados de tabela; dimensione arquivos e estratégia de layout de acordo com grão, volume e filtros, considerando recursos do formato suportados.
- D. Razões, percentuais e médias muitas vezes devem ser recalculados no nível de agregação, não somados. Documente numerador e denominador.

### P09-21
Qual evidência de laboratório é mais diretamente adequada para validar Grão da fato?
- A. Comparar resultado do modelo estrela com consulta detalhada.
- B. Medir bytes e arquivos por filtro antes/depois.
- C. Conferir unicidade no grão definido.
- D. Aplicar correção e verificar uma versão atual por chave.

### P09-22
Qual evidência de laboratório é mais diretamente adequada para validar Modelo estrela?
- A. Comparar resultados em consumidores usando mesma definição.
- B. Alterar categoria e validar dois eventos antes/depois da mudança.
- C. Medir distribuição de tamanho e tempo de leitura antes/depois.
- D. Comparar resultado do modelo estrela com consulta detalhada.

### P09-23
Qual evidência de laboratório é mais diretamente adequada para validar SCD Type 1?
- A. Medir bytes e arquivos por filtro antes/depois.
- B. Comparar tempo de consulta e correção após atualização.
- C. Aplicar correção e verificar uma versão atual por chave.
- D. Comparar resultados em consumidores usando mesma definição.

### P09-24
Qual evidência de laboratório é mais diretamente adequada para validar SCD Type 2?
- A. Comparar tempo de consulta e correção após atualização.
- B. Comparar volume por partição e filtros representativos.
- C. Alterar categoria e validar dois eventos antes/depois da mudança.
- D. Medir distribuição de tamanho e tempo de leitura antes/depois.

### P09-25
Qual evidência de laboratório é mais diretamente adequada para validar Delta e Iceberg layout?
- A. Comparar volume por partição e filtros representativos.
- B. Alterar categoria e validar dois eventos antes/depois da mudança.
- C. Aplicar correção e verificar uma versão atual por chave.
- D. Medir distribuição de tamanho e tempo de leitura antes/depois.

### P09-26
Qual evidência de laboratório é mais diretamente adequada para validar Particionamento?
- A. Comparar tempo de consulta e correção após atualização.
- B. Conferir unicidade no grão definido.
- C. Alterar categoria e validar dois eventos antes/depois da mudança.
- D. Comparar volume por partição e filtros representativos.

### P09-27
Qual evidência de laboratório é mais diretamente adequada para validar Clustering para relações?
- A. Aplicar correção e verificar uma versão atual por chave.
- B. Comparar resultados em consumidores usando mesma definição.
- C. Comparar tempo de consulta e correção após atualização.
- D. Medir bytes e arquivos por filtro antes/depois.

### P09-28
Qual evidência de laboratório é mais diretamente adequada para validar Materialized views?
- A. Comparar tempo de consulta e correção após atualização.
- B. Comparar resultado do modelo estrela com consulta detalhada.
- C. Comparar resultados em consumidores usando mesma definição.
- D. Comparar volume por partição e filtros representativos.

### P09-29
Qual evidência de laboratório é mais diretamente adequada para validar Metric Views?
- A. Aplicar correção e verificar uma versão atual por chave.
- B. Conferir unicidade no grão definido.
- C. Comparar resultados em consumidores usando mesma definição.
- D. Comparar o resultado com cálculo sobre os eventos originais.

### P09-30
Qual evidência de laboratório é mais diretamente adequada para validar Medidas não aditivas?
- A. Alterar categoria e validar dois eventos antes/depois da mudança.
- B. Comparar o resultado com cálculo sobre os eventos originais.
- C. Comparar resultado do modelo estrela com consulta detalhada.
- D. Medir distribuição de tamanho e tempo de leitura antes/depois.
