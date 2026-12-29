# Gabarito comentado

### P09-01 — C
**Pedido + item (ou identificador único da linha).**

Defina um registro por evento de negócio antes das agregações. Medidas e dimensões devem respeitar esse grão para evitar dupla contagem.

### P09-02 — A
**Fato de vendas com dimensões de produto, loja e calendário.**

Fatos guardam eventos/medidas; dimensões descrevem entidades. Relações muitos-para-um evitam multiplicação e facilitam agregações.

### P09-03 — B
**SCD Type 1 para o atributo corrigido.**

SCD1 substitui atributos pelo estado atual; use quando histórico de mudança não é requerido. Preserve idempotência.

### P09-04 — B
**SCD2 com data de vigência e join temporal correto.**

SCD2 mantém versões efetivas com intervalo e chave. Fatos históricas precisam associar dimensão válida no momento do evento.

### P09-05 — A
**Compactação/manutenção e layout adequado à leitura.**

Ambos têm metadados de tabela; dimensione arquivos e estratégia de layout de acordo com grão, volume e filtros, considerando recursos do formato suportados.

### P09-06 — D
**Avaliar particionamento por data ou clustering conforme workload e tamanho.**

Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves.

### P09-07 — D
**Avaliar clustering em chaves de acesso representativas.**

Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção.

### P09-08 — A
**Materialized view da agregação.**

Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.

### P09-09 — B
**Definição de métrica governada em Metric View.**

Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado.

### P09-10 — C
**Soma de cancelamentos dividida pela soma de pedidos.**

Razões, percentuais e médias muitas vezes devem ser recalculados no nível de agregação, não somados. Documente numerador e denominador.

### P09-11 — A
**Defina um registro por evento de negócio antes das agregações. Medidas e dimensões devem respeitar esse grão para evitar dupla contagem.**

Defina um registro por evento de negócio antes das agregações. Medidas e dimensões devem respeitar esse grão para evitar dupla contagem.

### P09-12 — B
**Fatos guardam eventos/medidas; dimensões descrevem entidades. Relações muitos-para-um evitam multiplicação e facilitam agregações.**

Fatos guardam eventos/medidas; dimensões descrevem entidades. Relações muitos-para-um evitam multiplicação e facilitam agregações.

### P09-13 — D
**SCD1 substitui atributos pelo estado atual; use quando histórico de mudança não é requerido. Preserve idempotência.**

SCD1 substitui atributos pelo estado atual; use quando histórico de mudança não é requerido. Preserve idempotência.

### P09-14 — A
**SCD2 mantém versões efetivas com intervalo e chave. Fatos históricas precisam associar dimensão válida no momento do evento.**

SCD2 mantém versões efetivas com intervalo e chave. Fatos históricas precisam associar dimensão válida no momento do evento.

### P09-15 — A
**Ambos têm metadados de tabela; dimensione arquivos e estratégia de layout de acordo com grão, volume e filtros, considerando recursos do formato suportados.**

Ambos têm metadados de tabela; dimensione arquivos e estratégia de layout de acordo com grão, volume e filtros, considerando recursos do formato suportados.

### P09-16 — C
**Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves.**

Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves.

### P09-17 — C
**Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção.**

Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção.

### P09-18 — C
**Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.**

Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos.

### P09-19 — A
**Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado.**

Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado.

### P09-20 — D
**Razões, percentuais e médias muitas vezes devem ser recalculados no nível de agregação, não somados. Documente numerador e denominador.**

Razões, percentuais e médias muitas vezes devem ser recalculados no nível de agregação, não somados. Documente numerador e denominador.

### P09-21 — C
**Conferir unicidade no grão definido.**

Defina um registro por evento de negócio antes das agregações. Medidas e dimensões devem respeitar esse grão para evitar dupla contagem. A evidência proposta é: Conferir unicidade no grão definido.

### P09-22 — D
**Comparar resultado do modelo estrela com consulta detalhada.**

Fatos guardam eventos/medidas; dimensões descrevem entidades. Relações muitos-para-um evitam multiplicação e facilitam agregações. A evidência proposta é: Comparar resultado do modelo estrela com consulta detalhada.

### P09-23 — C
**Aplicar correção e verificar uma versão atual por chave.**

SCD1 substitui atributos pelo estado atual; use quando histórico de mudança não é requerido. Preserve idempotência. A evidência proposta é: Aplicar correção e verificar uma versão atual por chave.

### P09-24 — C
**Alterar categoria e validar dois eventos antes/depois da mudança.**

SCD2 mantém versões efetivas com intervalo e chave. Fatos históricas precisam associar dimensão válida no momento do evento. A evidência proposta é: Alterar categoria e validar dois eventos antes/depois da mudança.

### P09-25 — D
**Medir distribuição de tamanho e tempo de leitura antes/depois.**

Ambos têm metadados de tabela; dimensione arquivos e estratégia de layout de acordo com grão, volume e filtros, considerando recursos do formato suportados. A evidência proposta é: Medir distribuição de tamanho e tempo de leitura antes/depois.

### P09-26 — D
**Comparar volume por partição e filtros representativos.**

Particionar por colunas de baixa cardinalidade relativa e relevantes ao filtro pode reduzir leituras em tabelas grandes; evite partições minúsculas e muitas chaves. A evidência proposta é: Comparar volume por partição e filtros representativos.

### P09-27 — D
**Medir bytes e arquivos por filtro antes/depois.**

Escolha chaves de clustering que reflitam padrões de filtros e relações, não por hábito. Teste read amplification e custo de manutenção. A evidência proposta é: Medir bytes e arquivos por filtro antes/depois.

### P09-28 — A
**Comparar tempo de consulta e correção após atualização.**

Materialized views persistem resultado de consulta e mantêm atualizações conforme configuração e capacidades. Úteis para agregados repetidos. A evidência proposta é: Comparar tempo de consulta e correção após atualização.

### P09-29 — C
**Comparar resultados em consumidores usando mesma definição.**

Unity Catalog Metric Views centralizam definição de métricas e dimensões governadas; use para semântica consistente, não confundir com materialização de resultado. A evidência proposta é: Comparar resultados em consumidores usando mesma definição.

### P09-30 — B
**Comparar o resultado com cálculo sobre os eventos originais.**

Razões, percentuais e médias muitas vezes devem ser recalculados no nível de agregação, não somados. Documente numerador e denominador. A evidência proposta é: Comparar o resultado com cálculo sobre os eventos originais.
