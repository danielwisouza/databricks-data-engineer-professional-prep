# Questões originais — módulo 02

30 questões de múltipla escolha (10 casos, 10 conceitos, 10 validações). Responda antes de abrir o gabarito.

### P02-01
Uma fonte Parquet possui timestamps e decimais. Qual leitura evita conversões textuais desnecessárias?
- A. Forçar todos os campos para inteiro.
- B. Ler no formato Parquet com schema compatível e validar tipos.
- C. Converter todos os dados para CSV primeiro.
- D. Ler o arquivo como texto sem parsing.

### P02-02
Um produtor JSON acrescenta um campo e envia valores incompatíveis com campos existentes. Qual proteção?
- A. Ignorar novos campos silenciosamente em qualquer situação.
- B. Substituir permanentemente a fonte.
- C. Desligar toda validação.
- D. Configurar schema/coluna de resgate e validar evolução antes de promover.

### P02-03
Uma interrupção de dois dias ultrapassa a retenção do tópico. O que investigar primeiro?
- A. A cor da interface do broker.
- B. Somente tamanho dos arquivos Delta.
- C. Vacuum das tabelas Gold.
- D. Offsets disponíveis, retenção e possibilidade de reconstruir dados da origem.

### P02-04
Uma origem de eventos de sensores é imutável e os eventos devem ser guardados para auditoria. Qual destino inicial?
- A. SCD2 para cada métrica sem chave.
- B. Tabela Delta append-only, com metadados de ingestão e controle de duplicatas quando necessário.
- C. Overwrite a cada evento.
- D. DELETE do histórico ao processar.

### P02-05
Uma carga precisa representar exclusões da origem operacional no destino. Qual requisito é decisivo?
- A. Somente carimbo da hora da última carga.
- B. Uma agregação por mês antes de aplicar mudanças.
- C. Uma leitura diária de arquivos sem identificador.
- D. Uma captura de alterações com eventos de delete e chave estável.

### P02-06
Uma fonte SQL Server deve replicar alterações sem manter scripts JDBC completos. Qual abordagem avaliar?
- A. COPY INTO de uma tabela relacional sem arquivos.
- B. Delta Sharing como protocolo para ler diretamente qualquer log SQL Server.
- C. Lakeflow Connect com conector gerenciado e requisitos CDC da fonte.
- D. Exportar planilha manual diariamente.

### P02-07
Duas organizações com Unity Catalog precisam compartilhar um conjunto de tabelas Delta governadas. Qual mecanismo?
- A. Enviar cópia dos dados por e-mail.
- B. Databricks-to-Databricks sharing com share e recipient.
- C. Dar ao parceiro credenciais do armazenamento de origem.
- D. Montar manualmente catálogo em cada notebook.

### P02-08
Um parceiro usa um cliente compatível fora de Databricks e precisa consultar dados aprovados. Qual opção?
- A. Atribuir acesso irrestrito ao cloud storage.
- B. Databricks-to-Open sharing com recipient apropriado.
- C. Publicar o token em um repositório.
- D. Transferir o catálogo de produção inteiro.

### P02-09
Duas empresas precisam cruzar dados sensíveis e disponibilizar somente resultado permitido. Qual recurso avaliar?
- A. Clean Rooms com regras de colaboração e saída controlada.
- B. Compartilhar senha do banco.
- C. Copiar toda a PII para CSV.
- D. GRANT SELECT irrestrito das tabelas pessoais para todos.

### P02-10
O time precisa explorar dados PostgreSQL raramente, sem replicação imediata. Qual alternativa?
- A. Colocar credenciais em notebooks públicos.
- B. Lakehouse Federation com conexão e foreign catalog governados.
- C. Converter todos os registros em JSON manualmente.
- D. Ingestão integral obrigatória de todo banco a cada minuto.

### P02-11
Qual descrição técnica corresponde melhor a Formatos de origem?
- A. Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.
- B. Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.
- C. CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.
- D. Compartilhamento entre ambientes Databricks usa shares e recipients sob governança; não exige copiar arquivos manualmente para o consumidor.

### P02-12
Qual descrição técnica corresponde melhor a Schema evolution?
- A. Clean Rooms permitem colaboração sob regras, sem expor irrestritamente dados subjacentes entre organizações; analise permissões, código e resultados autorizados.
- B. O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.
- C. CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.
- D. Mudanças de schema precisam de política explícita. Preserve campos inesperados em coluna de resgate quando configurado; analise antes de promover mudanças.

### P02-13
Qual descrição técnica corresponde melhor a Kafka e offsets?
- A. Mudanças de schema precisam de política explícita. Preserve campos inesperados em coluna de resgate quando configurado; analise antes de promover mudanças.
- B. Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.
- C. Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.
- D. Compartilhamento entre ambientes Databricks usa shares e recipients sob governança; não exige copiar arquivos manualmente para o consumidor.

### P02-14
Qual descrição técnica corresponde melhor a Append-only?
- A. Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.
- B. Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.
- C. O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.
- D. Para consumidores fora do Databricks, o protocolo aberto permite acesso autorizado a dados compartilhados em clientes compatíveis; configure credenciais seguras e revogação.

### P02-15
Qual descrição técnica corresponde melhor a CDC em Delta e Iceberg?
- A. O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.
- B. Mudanças de schema precisam de política explícita. Preserve campos inesperados em coluna de resgate quando configurado; analise antes de promover mudanças.
- C. Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.
- D. CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.

### P02-16
Qual descrição técnica corresponde melhor a Lakeflow Connect?
- A. CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.
- B. Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem.
- C. Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.
- D. Clean Rooms permitem colaboração sob regras, sem expor irrestritamente dados subjacentes entre organizações; analise permissões, código e resultados autorizados.

### P02-17
Qual descrição técnica corresponde melhor a OpenSharing D2D?
- A. CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.
- B. Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.
- C. Clean Rooms permitem colaboração sob regras, sem expor irrestritamente dados subjacentes entre organizações; analise permissões, código e resultados autorizados.
- D. Compartilhamento entre ambientes Databricks usa shares e recipients sob governança; não exige copiar arquivos manualmente para o consumidor.

### P02-18
Qual descrição técnica corresponde melhor a OpenSharing aberto?
- A. Para consumidores fora do Databricks, o protocolo aberto permite acesso autorizado a dados compartilhados em clientes compatíveis; configure credenciais seguras e revogação.
- B. CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.
- C. Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.
- D. Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.

### P02-19
Qual descrição técnica corresponde melhor a Clean Rooms?
- A. Clean Rooms permitem colaboração sob regras, sem expor irrestritamente dados subjacentes entre organizações; analise permissões, código e resultados autorizados.
- B. Compartilhamento entre ambientes Databricks usa shares e recipients sob governança; não exige copiar arquivos manualmente para o consumidor.
- C. Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem.
- D. CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.

### P02-20
Qual descrição técnica corresponde melhor a Lakehouse Federation?
- A. Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.
- B. Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.
- C. Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem.
- D. O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.

### P02-21
Qual evidência de laboratório é mais diretamente adequada para validar Formatos de origem?
- A. Verificar offsets mais antigos disponíveis e estimar lacuna.
- B. Testar acesso ao compartilhamento e revogação controlada em laboratório.
- C. Inserir registro incompatível e conferir captura do dado resgatado.
- D. Conferir tipos do DataFrame e amostras após ingestão.

### P02-22
Qual evidência de laboratório é mais diretamente adequada para validar Schema evolution?
- A. Conferir tipos do DataFrame e amostras após ingestão.
- B. Testar acesso ao compartilhamento e revogação controlada em laboratório.
- C. Validar conectividade e captura de insert/update/delete no ambiente de teste.
- D. Inserir registro incompatível e conferir captura do dado resgatado.

### P02-23
Qual evidência de laboratório é mais diretamente adequada para validar Kafka e offsets?
- A. Testar consulta limitada, permissões e impacto na fonte.
- B. Inserir registro incompatível e conferir captura do dado resgatado.
- C. Validar conectividade e captura de insert/update/delete no ambiente de teste.
- D. Verificar offsets mais antigos disponíveis e estimar lacuna.

### P02-24
Qual evidência de laboratório é mais diretamente adequada para validar Append-only?
- A. Conferir que só o resultado autorizado fica disponível aos participantes.
- B. Reprocessar lote e verificar comportamento de duplicatas conforme desenho.
- C. Validar acesso do destinatário permitido e ausência de acesso a tabelas não compartilhadas.
- D. Conferir tipos do DataFrame e amostras após ingestão.

### P02-25
Qual evidência de laboratório é mais diretamente adequada para validar CDC em Delta e Iceberg?
- A. Testar acesso ao compartilhamento e revogação controlada em laboratório.
- B. Testar consulta limitada, permissões e impacto na fonte.
- C. Gerar insert, update e delete de teste e comparar estado final.
- D. Inserir registro incompatível e conferir captura do dado resgatado.

### P02-26
Qual evidência de laboratório é mais diretamente adequada para validar Lakeflow Connect?
- A. Testar acesso ao compartilhamento e revogação controlada em laboratório.
- B. Testar consulta limitada, permissões e impacto na fonte.
- C. Validar conectividade e captura de insert/update/delete no ambiente de teste.
- D. Inserir registro incompatível e conferir captura do dado resgatado.

### P02-27
Qual evidência de laboratório é mais diretamente adequada para validar OpenSharing D2D?
- A. Testar consulta limitada, permissões e impacto na fonte.
- B. Verificar offsets mais antigos disponíveis e estimar lacuna.
- C. Inserir registro incompatível e conferir captura do dado resgatado.
- D. Validar acesso do destinatário permitido e ausência de acesso a tabelas não compartilhadas.

### P02-28
Qual evidência de laboratório é mais diretamente adequada para validar OpenSharing aberto?
- A. Gerar insert, update e delete de teste e comparar estado final.
- B. Inserir registro incompatível e conferir captura do dado resgatado.
- C. Testar acesso ao compartilhamento e revogação controlada em laboratório.
- D. Reprocessar lote e verificar comportamento de duplicatas conforme desenho.

### P02-29
Qual evidência de laboratório é mais diretamente adequada para validar Clean Rooms?
- A. Validar conectividade e captura de insert/update/delete no ambiente de teste.
- B. Testar consulta limitada, permissões e impacto na fonte.
- C. Conferir que só o resultado autorizado fica disponível aos participantes.
- D. Testar acesso ao compartilhamento e revogação controlada em laboratório.

### P02-30
Qual evidência de laboratório é mais diretamente adequada para validar Lakehouse Federation?
- A. Reprocessar lote e verificar comportamento de duplicatas conforme desenho.
- B. Conferir que só o resultado autorizado fica disponível aos participantes.
- C. Inserir registro incompatível e conferir captura do dado resgatado.
- D. Testar consulta limitada, permissões e impacto na fonte.
