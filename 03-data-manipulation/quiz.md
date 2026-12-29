# Questões originais — módulo 03

30 questões de múltipla escolha (10 casos, 10 conceitos, 10 validações). Responda antes de abrir o gabarito.

### P03-01
É necessário escolher o pedido mais recente por cliente, com desempate estável. Qual estratégia?
- A. GROUP BY sem selecionar linha representativa.
- B. dropDuplicates sem critério temporal.
- C. row_number particionada por cliente e ordenada por timestamp e ID.
- D. orderBy em todo dataset sem particionar.

### P03-02
Após juntar vendas com dimensão de produto, receita duplicou. Qual investigação?
- A. Trocar o tipo para CROSS JOIN.
- B. Aplicar DISTINCT sem investigar.
- C. Verificar unicidade da chave da dimensão e cardinalidade do join.
- D. Aumentar número de executores e repetir.

### P03-03
Filiais têm volumes muito diferentes e o KPI exige ticket médio global. Qual cálculo?
- A. Somar tickets médios.
- B. Média simples dos tickets médios de filiais.
- C. Contar apenas filiais.
- D. SUM(valor) dividido por COUNT de pedidos válidos.

### P03-04
Eventos possuem payloads distintos; o consumidor precisa extrair campos específicos de JSON. Qual solução?
- A. parse_json para VARIANT e variant_get com tipo esperado.
- B. Forçar schema fixo descartando todos os campos extras.
- C. Regex para todos os campos estruturados.
- D. Tratar tudo como número.

### P03-05
O time quer classificar descrições de chamados com modelo de linguagem no pipeline. Qual desenho?
- A. Rodar inferência repetida a cada dashboard sem controle.
- B. Assumir toda saída do modelo como correta.
- C. Enviar PII irrestritamente a um endpoint desconhecido.
- D. Aplicar ai_query em dados permitidos, persistir resultado e validar amostra com referência.

### P03-06
Uma regra nova precisa observar falhas sem interromper carga nem descartar registros. Qual comportamento?
- A. Fail update em qualquer violação.
- B. Drop automático de todas as linhas.
- C. Excluir tabela inteira.
- D. Expectation com manutenção dos registros e métricas de violações.

### P03-07
A camada Silver deve rejeitar quantidade negativa, mas a equipe precisa auditar a origem. Qual desenho?
- A. Apenas contar linhas sem filtrar.
- B. Separar inválidos para quarentena e aplicar regra de exclusão na saída válida.
- C. Transformar quantidade negativa em positiva sem regra.
- D. Excluir registros da fonte Bronze.

### P03-08
Uma chave obrigatória faltante torna todos os relatórios financeiros inconsistentes. Qual política?
- A. Aceitar chaves nulas em qualquer tabela Gold.
- B. Fail update na condição crítica e investigar a falha.
- C. Ignorar a regra sempre.
- D. Gerar IDs aleatórios para todas as linhas.

### P03-09
Um sistema envia várias versões do mesmo evento com sequência. Qual transformação preserva a versão correta?
- A. Remover linhas repetidas por todas as colunas sem olhar versão.
- B. Selecionar linha aleatória por chave.
- C. Deduplicar por chave ordenando pela sequência válida.
- D. Usar MAX de cada atributo independentemente.

### P03-10
Uma carga de pedidos possui produtos que não existem na dimensão. Qual teste identifica essas chaves?
- A. Left anti join de pedidos contra dimensão por chave de produto.
- B. Inner join e manter apenas correspondentes.
- C. Cross join das tabelas.
- D. GROUP BY no ID sem usar dimensão.

### P03-11
Qual descrição técnica corresponde melhor a Window functions?
- A. Funções de janela mantêm granularidade por linha e calculam ranking, acumulados e diferenças com partição e ordenação determinísticas.
- B. Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.
- C. VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação.
- D. Left anti join localiza chaves da esquerda sem correspondência. É útil para qualidade referencial e investigação de fontes faltantes.

### P03-12
Qual descrição técnica corresponde melhor a Joins?
- A. Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.
- B. VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação.
- C. Left anti join localiza chaves da esquerda sem correspondência. É útil para qualidade referencial e investigação de fontes faltantes.
- D. O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.

### P03-13
Qual descrição técnica corresponde melhor a Agregações?
- A. Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.
- B. Falhar a atualização é adequado quando uma violação inviabiliza a confiabilidade do resultado. Use diagnóstico e resposta operacional.
- C. Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.
- D. O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.

### P03-14
Qual descrição técnica corresponde melhor a VARIANT?
- A. VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação.
- B. O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.
- C. Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.
- D. Funções de janela mantêm granularidade por linha e calculam ranking, acumulados e diferenças com partição e ordenação determinísticas.

### P03-15
Qual descrição técnica corresponde melhor a AI functions?
- A. Deduplicação precisa de chave de negócio e critério de desempate; em streaming, considere watermark e estado. Não confunda duplicata com versão legítima.
- B. O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.
- C. Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.
- D. Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.

### P03-16
Qual descrição técnica corresponde melhor a Expectations warn?
- A. Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.
- B. Funções de janela mantêm granularidade por linha e calculam ranking, acumulados e diferenças com partição e ordenação determinísticas.
- C. Expectations registram regras de qualidade e podem manter, descartar ou falhar conforme política. Em modo warn, registros inválidos permanecem e métricas ajudam investigação.
- D. VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação.

### P03-17
Qual descrição técnica corresponde melhor a Expectations drop?
- A. O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.
- B. Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.
- C. Drop remove registros inválidos da saída daquela regra; não equivale automaticamente a quarentena. Preserve fonte e roteie inválidos separadamente se necessário.
- D. Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.

### P03-18
Qual descrição técnica corresponde melhor a Expectations fail?
- A. O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.
- B. Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.
- C. Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.
- D. Falhar a atualização é adequado quando uma violação inviabiliza a confiabilidade do resultado. Use diagnóstico e resposta operacional.

### P03-19
Qual descrição técnica corresponde melhor a Deduplicação?
- A. Left anti join localiza chaves da esquerda sem correspondência. É útil para qualidade referencial e investigação de fontes faltantes.
- B. O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.
- C. VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação.
- D. Deduplicação precisa de chave de negócio e critério de desempate; em streaming, considere watermark e estado. Não confunda duplicata com versão legítima.

### P03-20
Qual descrição técnica corresponde melhor a Anti join e reconciliacão?
- A. Falhar a atualização é adequado quando uma violação inviabiliza a confiabilidade do resultado. Use diagnóstico e resposta operacional.
- B. Left anti join localiza chaves da esquerda sem correspondência. É útil para qualidade referencial e investigação de fontes faltantes.
- C. Expectations registram regras de qualidade e podem manter, descartar ou falhar conforme política. Em modo warn, registros inválidos permanecem e métricas ajudam investigação.
- D. Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.

### P03-21
Qual evidência de laboratório é mais diretamente adequada para validar Window functions?
- A. Inserir payloads de estruturas diferentes e verificar extração e nulos.
- B. Contar e listar chaves órfãs com dados conhecidos.
- C. Criar dois pedidos no mesmo horário e confirmar desempate.
- D. Comparar soma e contagem por chave antes e depois do join.

### P03-22
Qual evidência de laboratório é mais diretamente adequada para validar Joins?
- A. Criar dois pedidos no mesmo horário e confirmar desempate.
- B. Comparar cálculo com dados detalhados de uma filial pequena e uma grande.
- C. Inserir payloads de estruturas diferentes e verificar extração e nulos.
- D. Comparar soma e contagem por chave antes e depois do join.

### P03-23
Qual evidência de laboratório é mais diretamente adequada para validar Agregações?
- A. Criar dois pedidos no mesmo horário e confirmar desempate.
- B. Comparar cálculo com dados detalhados de uma filial pequena e uma grande.
- C. Comparar soma e contagem por chave antes e depois do join.
- D. Comparar amostra rotulada com saída e medir erro/custo.

### P03-24
Qual evidência de laboratório é mais diretamente adequada para validar VARIANT?
- A. Contar e listar chaves órfãs com dados conhecidos.
- B. Inserir nulo em ambiente de teste e confirmar falha esperada.
- C. Inserir payloads de estruturas diferentes e verificar extração e nulos.
- D. Criar dois pedidos no mesmo horário e confirmar desempate.

### P03-25
Qual evidência de laboratório é mais diretamente adequada para validar AI functions?
- A. Comparar a versão escolhida contra a sequência mais recente esperada.
- B. Comparar soma e contagem por chave antes e depois do join.
- C. Comparar amostra rotulada com saída e medir erro/custo.
- D. Comparar cálculo com dados detalhados de uma filial pequena e uma grande.

### P03-26
Qual evidência de laboratório é mais diretamente adequada para validar Expectations warn?
- A. Comparar amostra rotulada com saída e medir erro/custo.
- B. Inserir nulo em ambiente de teste e confirmar falha esperada.
- C. Criar dois pedidos no mesmo horário e confirmar desempate.
- D. Inserir dado ruim e conferir métrica e presença no destino.

### P03-27
Qual evidência de laboratório é mais diretamente adequada para validar Expectations drop?
- A. Conferir partição entre válidos e quarentena e total reconciliado.
- B. Comparar amostra rotulada com saída e medir erro/custo.
- C. Comparar cálculo com dados detalhados de uma filial pequena e uma grande.
- D. Inserir nulo em ambiente de teste e confirmar falha esperada.

### P03-28
Qual evidência de laboratório é mais diretamente adequada para validar Expectations fail?
- A. Inserir nulo em ambiente de teste e confirmar falha esperada.
- B. Comparar cálculo com dados detalhados de uma filial pequena e uma grande.
- C. Comparar a versão escolhida contra a sequência mais recente esperada.
- D. Conferir partição entre válidos e quarentena e total reconciliado.

### P03-29
Qual evidência de laboratório é mais diretamente adequada para validar Deduplicação?
- A. Comparar a versão escolhida contra a sequência mais recente esperada.
- B. Criar dois pedidos no mesmo horário e confirmar desempate.
- C. Comparar soma e contagem por chave antes e depois do join.
- D. Conferir partição entre válidos e quarentena e total reconciliado.

### P03-30
Qual evidência de laboratório é mais diretamente adequada para validar Anti join e reconciliacão?
- A. Criar dois pedidos no mesmo horário e confirmar desempate.
- B. Comparar a versão escolhida contra a sequência mais recente esperada.
- C. Comparar cálculo com dados detalhados de uma filial pequena e uma grande.
- D. Contar e listar chaves órfãs com dados conhecidos.
