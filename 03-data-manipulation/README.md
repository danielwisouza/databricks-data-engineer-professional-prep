# Módulo 03 — Data Manipulation (12%)

## Objetivo
Praticar decisões de engenharia de dados em cenário produtivo. Use o guia e a documentação para verificar restrições específicas do runtime/edição.

- [Guia oficial Professional — 09/10/2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf)
- [Referência técnica](https://docs.databricks.com/aws/en/ldp/)

## Teoria e situações de produção

### 1. Window functions
Funções de janela mantêm granularidade por linha e calculam ranking, acumulados e diferenças com partição e ordenação determinísticas.

**Decisão prática:** É necessário escolher o pedido mais recente por cliente, com desempate estável. Qual estratégia? row_number particionada por cliente e ordenada por timestamp e ID.

**Como comprovar:** Criar dois pedidos no mesmo horário e confirmar desempate.

### 2. Joins
O tipo de join e cardinalidade determinam linhas resultantes. Valide unicidade, nulos e não correspondências; evitar multiplicação indevida.

**Decisão prática:** Após juntar vendas com dimensão de produto, receita duplicou. Qual investigação? Verificar unicidade da chave da dimensão e cardinalidade do join.

**Como comprovar:** Comparar soma e contagem por chave antes e depois do join.

### 3. Agregações
Agrupe no grão requerido, trate nulos intencionalmente e use métrica aditiva correta. Evite calcular médias de médias sem pesos.

**Decisão prática:** Filiais têm volumes muito diferentes e o KPI exige ticket médio global. Qual cálculo? SUM(valor) dividido por COUNT de pedidos válidos.

**Como comprovar:** Comparar cálculo com dados detalhados de uma filial pequena e uma grande.

### 4. VARIANT
VARIANT armazena JSON sem schema fixo; parse_json converte texto JSON e variant_get extrai valores tipados. Não elimina necessidade de validação.

**Decisão prática:** Eventos possuem payloads distintos; o consumidor precisa extrair campos específicos de JSON. Qual solução? parse_json para VARIANT e variant_get com tipo esperado.

**Como comprovar:** Inserir payloads de estruturas diferentes e verificar extração e nulos.

### 5. AI functions
Funções como ai_query podem enriquecer ou classificar dados com endpoints/modelos suportados. Controle custo, acesso, entradas sensíveis, validação e falhas.

**Decisão prática:** O time quer classificar descrições de chamados com modelo de linguagem no pipeline. Qual desenho? Aplicar ai_query em dados permitidos, persistir resultado e validar amostra com referência.

**Como comprovar:** Comparar amostra rotulada com saída e medir erro/custo.

### 6. Expectations warn
Expectations registram regras de qualidade e podem manter, descartar ou falhar conforme política. Em modo warn, registros inválidos permanecem e métricas ajudam investigação.

**Decisão prática:** Uma regra nova precisa observar falhas sem interromper carga nem descartar registros. Qual comportamento? Expectation com manutenção dos registros e métricas de violações.

**Como comprovar:** Inserir dado ruim e conferir métrica e presença no destino.

### 7. Expectations drop
Drop remove registros inválidos da saída daquela regra; não equivale automaticamente a quarentena. Preserve fonte e roteie inválidos separadamente se necessário.

**Decisão prática:** A camada Silver deve rejeitar quantidade negativa, mas a equipe precisa auditar a origem. Qual desenho? Separar inválidos para quarentena e aplicar regra de exclusão na saída válida.

**Como comprovar:** Conferir partição entre válidos e quarentena e total reconciliado.

### 8. Expectations fail
Falhar a atualização é adequado quando uma violação inviabiliza a confiabilidade do resultado. Use diagnóstico e resposta operacional.

**Decisão prática:** Uma chave obrigatória faltante torna todos os relatórios financeiros inconsistentes. Qual política? Fail update na condição crítica e investigar a falha.

**Como comprovar:** Inserir nulo em ambiente de teste e confirmar falha esperada.

### 9. Deduplicação
Deduplicação precisa de chave de negócio e critério de desempate; em streaming, considere watermark e estado. Não confunda duplicata com versão legítima.

**Decisão prática:** Um sistema envia várias versões do mesmo evento com sequência. Qual transformação preserva a versão correta? Deduplicar por chave ordenando pela sequência válida.

**Como comprovar:** Comparar a versão escolhida contra a sequência mais recente esperada.

### 10. Anti join e reconciliacão
Left anti join localiza chaves da esquerda sem correspondência. É útil para qualidade referencial e investigação de fontes faltantes.

**Decisão prática:** Uma carga de pedidos possui produtos que não existem na dimensão. Qual teste identifica essas chaves? Left anti join de pedidos contra dimensão por chave de produto.

**Como comprovar:** Contar e listar chaves órfãs com dados conhecidos.

## Checklist
- [ ] Window functions
- [ ] Joins
- [ ] Agregações
- [ ] VARIANT
- [ ] AI functions
- [ ] Expectations warn
- [ ] Expectations drop
- [ ] Expectations fail
- [ ] Deduplicação
- [ ] Anti join e reconciliacão

## Estudo
- [PowerPoint editável](study-guide.pptx)
- [PDF do módulo](study-guide.pdf)
- [Laboratório](lab.md)
- [30 questões](quiz.md)
- [Gabarito comentado](answers.md)
- Registre erros e progresso em docs/ antes de avançar.
