# Gabarito comentado

### P03-01 — C
**row_number particionada por cliente e ordenada por timestamp e ID.**

Funções de janela mantêm granularidade por linha e calculam ranking, acumulados e diferenças com partição e ordenação determinísticas.

### P03-02 — C
**Verificar unicidade da chave da dimensão e cardinalidade do join.**

O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.

### P03-03 — D
**SUM(valor) dividido por COUNT de pedidos válidos.**

Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.

### P03-04 — A
**parse_json para VARIANT e variant_get com tipo esperado.**

VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação.

### P03-05 — D
**Aplicar ai_query em dados permitidos, persistir resultado e validar amostra com referência.**

Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.

### P03-06 — D
**Expectation com manutenção dos registros e métricas de violações.**

Expectations registram regras de qualidade e podem manter, descartar ou falhar conforme política. Em modo warn, registros inválidos permanecem e métricas ajudam investigação.

### P03-07 — B
**Separar inválidos para quarentena e aplicar regra de exclusão na saída válida.**

Drop remove registros inválidos da saída daquela regra; não equivale automaticamente a quarentena. Preserve fonte e roteie inválidos separadamente se necessário.

### P03-08 — B
**Fail update na condição crítica e investigar a falha.**

Falhar a atualização é adequado quando uma violação inviabiliza a confiabilidade do resultado. Use diagnóstico e resposta operacional.

### P03-09 — C
**Deduplicar por chave ordenando pela sequência válida.**

Deduplicação precisa de chave de negócio e critério de desempate; em streaming, considere watermark e estado. Não confunda duplicata com versão legítima.

### P03-10 — A
**Left anti join de pedidos contra dimensão por chave de produto.**

Left anti join localiza chaves da esquerda sem correspondência. É útil para qualidade referencial e investigação de fontes faltantes.

### P03-11 — A
**Funções de janela mantêm granularidade por linha e calculam ranking, acumulados e diferenças com partição e ordenação determinísticas.**

Funções de janela mantêm granularidade por linha e calculam ranking, acumulados e diferenças com partição e ordenação determinísticas.

### P03-12 — D
**O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.**

O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.

### P03-13 — A
**Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.**

Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.

### P03-14 — A
**VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação.**

VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação.

### P03-15 — D
**Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.**

Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.

### P03-16 — C
**Expectations registram regras de qualidade e podem manter, descartar ou falhar conforme política. Em modo warn, registros inválidos permanecem e métricas ajudam investigação.**

Expectations registram regras de qualidade e podem manter, descartar ou falhar conforme política. Em modo warn, registros inválidos permanecem e métricas ajudam investigação.

### P03-17 — C
**Drop remove registros inválidos da saída daquela regra; não equivale automaticamente a quarentena. Preserve fonte e roteie inválidos separadamente se necessário.**

Drop remove registros inválidos da saída daquela regra; não equivale automaticamente a quarentena. Preserve fonte e roteie inválidos separadamente se necessário.

### P03-18 — D
**Falhar a atualização é adequado quando uma violação inviabiliza a confiabilidade do resultado. Use diagnóstico e resposta operacional.**

Falhar a atualização é adequado quando uma violação inviabiliza a confiabilidade do resultado. Use diagnóstico e resposta operacional.

### P03-19 — D
**Deduplicação precisa de chave de negócio e critério de desempate; em streaming, considere watermark e estado. Não confunda duplicata com versão legítima.**

Deduplicação precisa de chave de negócio e critério de desempate; em streaming, considere watermark e estado. Não confunda duplicata com versão legítima.

### P03-20 — B
**Left anti join localiza chaves da esquerda sem correspondência. É útil para qualidade referencial e investigação de fontes faltantes.**

Left anti join localiza chaves da esquerda sem correspondência. É útil para qualidade referencial e investigação de fontes faltantes.

### P03-21 — C
**Criar dois pedidos no mesmo horário e confirmar desempate.**

Funções de janela mantêm granularidade por linha e calculam ranking, acumulados e diferenças com partição e ordenação determinísticas. A evidência proposta é: Criar dois pedidos no mesmo horário e confirmar desempate.

### P03-22 — D
**Comparar soma e contagem por chave antes e depois do join.**

O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida. A evidência proposta é: Comparar soma e contagem por chave antes e depois do join.

### P03-23 — B
**Comparar cálculo com dados detalhados de uma filial pequena e uma grande.**

Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos. A evidência proposta é: Comparar cálculo com dados detalhados de uma filial pequena e uma grande.

### P03-24 — C
**Inserir payloads de estruturas diferentes e verificar extração e nulos.**

VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação. A evidência proposta é: Inserir payloads de estruturas diferentes e verificar extração e nulos.

### P03-25 — C
**Comparar amostra rotulada com saída e medir erro/custo.**

Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas. A evidência proposta é: Comparar amostra rotulada com saída e medir erro/custo.

### P03-26 — D
**Inserir dado ruim e conferir métrica e presença no destino.**

Expectations registram regras de qualidade e podem manter, descartar ou falhar conforme política. Em modo warn, registros inválidos permanecem e métricas ajudam investigação. A evidência proposta é: Inserir dado ruim e conferir métrica e presença no destino.

### P03-27 — A
**Conferir partição entre válidos e quarentena e total reconciliado.**

Drop remove registros inválidos da saída daquela regra; não equivale automaticamente a quarentena. Preserve fonte e roteie inválidos separadamente se necessário. A evidência proposta é: Conferir partição entre válidos e quarentena e total reconciliado.

### P03-28 — A
**Inserir nulo em ambiente de teste e confirmar falha esperada.**

Falhar a atualização é adequado quando uma violação inviabiliza a confiabilidade do resultado. Use diagnóstico e resposta operacional. A evidência proposta é: Inserir nulo em ambiente de teste e confirmar falha esperada.

### P03-29 — A
**Comparar a versão escolhida contra a sequência mais recente esperada.**

Deduplicação precisa de chave de negócio e critério de desempate; em streaming, considere watermark e estado. Não confunda duplicata com versão legítima. A evidência proposta é: Comparar a versão escolhida contra a sequência mais recente esperada.

### P03-30 — D
**Contar e listar chaves órfãs com dados conhecidos.**

Left anti join localiza chaves da esquerda sem correspondência. É útil para qualidade referencial e investigação de fontes faltantes. A evidência proposta é: Contar e listar chaves órfãs com dados conhecidos.
