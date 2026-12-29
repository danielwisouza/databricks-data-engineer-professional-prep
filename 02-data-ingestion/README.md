# Módulo 02 — Data Ingestion & Acquisition (12%)

## Objetivo
Praticar decisões de engenharia de dados em cenário produtivo. Use o guia e a documentação para verificar restrições específicas do runtime/edição.

- [Guia oficial Professional — 09/10/2026](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf)
- [Referência técnica](https://docs.databricks.com/aws/en/ingestion/)

## Teoria e situações de produção

### 1. Formatos de origem
CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.

**Decisão prática:** Uma fonte Parquet possui timestamps e decimais. Qual leitura evita conversões textuais desnecessárias? Ler no formato Parquet com schema compatível e validar tipos.

**Como comprovar:** Conferir tipos do DataFrame e amostras após ingestão.

### 2. Schema evolution
Mudanças de schema precisam de política explícita. Preserve campos inesperados em coluna de resgate quando configurado; analise antes de promover mudanças.

**Decisão prática:** Um produtor JSON acrescenta um campo e envia valores incompatíveis com campos existentes. Qual proteção? Configurar schema/coluna de resgate e validar evolução antes de promover.

**Como comprovar:** Inserir registro incompatível e conferir captura do dado resgatado.

### 3. Kafka e offsets
Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.

**Decisão prática:** Uma interrupção de dois dias ultrapassa a retenção do tópico. O que investigar primeiro? Offsets disponíveis, retenção e possibilidade de reconstruir dados da origem.

**Como comprovar:** Verificar offsets mais antigos disponíveis e estimar lacuna.

### 4. Append-only
Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.

**Decisão prática:** Uma origem de eventos de sensores é imutável e os eventos devem ser guardados para auditoria. Qual destino inicial? Tabela Delta append-only, com metadados de ingestão e controle de duplicatas quando necessário.

**Como comprovar:** Reprocessar lote e verificar comportamento de duplicatas conforme desenho.

### 5. CDC em Delta e Iceberg
O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.

**Decisão prática:** Uma carga precisa representar exclusões da origem operacional no destino. Qual requisito é decisivo? Uma captura de alterações com eventos de delete e chave estável.

**Como comprovar:** Gerar insert, update e delete de teste e comparar estado final.

### 6. Lakeflow Connect
Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.

**Decisão prática:** Uma fonte SQL Server deve replicar alterações sem manter scripts JDBC completos. Qual abordagem avaliar? Lakeflow Connect com conector gerenciado e requisitos CDC da fonte.

**Como comprovar:** Validar conectividade e captura de insert/update/delete no ambiente de teste.

### 7. OpenSharing D2D
Compartilhamento entre ambientes Databricks usa shares e recipients sob governança; não exige copiar arquivos manualmente para o consumidor.

**Decisão prática:** Duas organizações com Unity Catalog precisam compartilhar um conjunto de tabelas Delta governadas. Qual mecanismo? Databricks-to-Databricks sharing com share e recipient.

**Como comprovar:** Validar acesso do destinatário permitido e ausência de acesso a tabelas não compartilhadas.

### 8. OpenSharing aberto
Para consumidores fora do Databricks, o protocolo aberto permite acesso autorizado a dados compartilhados em clientes compatíveis; configure credenciais seguras e revogação.

**Decisão prática:** Um parceiro usa um cliente compatível fora de Databricks e precisa consultar dados aprovados. Qual opção? Databricks-to-Open sharing com recipient apropriado.

**Como comprovar:** Testar acesso ao compartilhamento e revogação controlada em laboratório.

### 9. Clean Rooms
Clean Rooms permitem colaboração sob regras, sem expor irrestritamente dados subjacentes entre organizações; analise permissões, código e resultados autorizados.

**Decisão prática:** Duas empresas precisam cruzar dados sensíveis e disponibilizar somente resultado permitido. Qual recurso avaliar? Clean Rooms com regras de colaboração e saída controlada.

**Como comprovar:** Conferir que só o resultado autorizado fica disponível aos participantes.

### 10. Lakehouse Federation
Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem.

**Decisão prática:** O time precisa explorar dados PostgreSQL raramente, sem replicação imediata. Qual alternativa? Lakehouse Federation com conexão e foreign catalog governados.

**Como comprovar:** Testar consulta limitada, permissões e impacto na fonte.

## Checklist
- [ ] Formatos de origem
- [ ] Schema evolution
- [ ] Kafka e offsets
- [ ] Append-only
- [ ] CDC em Delta e Iceberg
- [ ] Lakeflow Connect
- [ ] OpenSharing D2D
- [ ] OpenSharing aberto
- [ ] Clean Rooms
- [ ] Lakehouse Federation

## Estudo
- [PowerPoint editável](study-guide.pptx)
- [PDF do módulo](study-guide.pdf)
- [Laboratório](lab.md)
- [30 questões](quiz.md)
- [Gabarito comentado](answers.md)
- Registre erros e progresso em docs/ antes de avançar.
