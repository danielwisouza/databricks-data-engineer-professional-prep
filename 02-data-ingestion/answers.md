# Gabarito comentado

### P02-01 — B
**Ler no formato Parquet com schema compatível e validar tipos.**

CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.

### P02-02 — D
**Configurar schema/coluna de resgate e validar evolução antes de promover.**

Mudanças de schema precisam de política explícita. Preserve campos inesperados em coluna de resgate quando configurado; analise antes de promover mudanças.

### P02-03 — D
**Offsets disponíveis, retenção e possibilidade de reconstruir dados da origem.**

Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.

### P02-04 — B
**Tabela Delta append-only, com metadados de ingestão e controle de duplicatas quando necessário.**

Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.

### P02-05 — D
**Uma captura de alterações com eventos de delete e chave estável.**

O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.

### P02-06 — C
**Lakeflow Connect com conector gerenciado e requisitos CDC da fonte.**

Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.

### P02-07 — B
**Databricks-to-Databricks sharing com share e recipient.**

Compartilhamento entre ambientes Databricks usa shares e recipients sob governança; não exige copiar arquivos manualmente para o consumidor.

### P02-08 — B
**Databricks-to-Open sharing com recipient apropriado.**

Para consumidores fora do Databricks, o protocolo aberto permite acesso autorizado a dados compartilhados em clientes compatíveis; configure credenciais seguras e revogação.

### P02-09 — A
**Clean Rooms com regras de colaboração e saída controlada.**

Clean Rooms permitem colaboração sob regras, sem expor irrestritamente dados subjacentes entre organizações; analise permissões, código e resultados autorizados.

### P02-10 — B
**Lakehouse Federation com conexão e foreign catalog governados.**

Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem.

### P02-11 — C
**CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.**

CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados.

### P02-12 — D
**Mudanças de schema precisam de política explícita. Preserve campos inesperados em coluna de resgate quando configurado; analise antes de promover mudanças.**

Mudanças de schema precisam de política explícita. Preserve campos inesperados em coluna de resgate quando configurado; analise antes de promover mudanças.

### P02-13 — B
**Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.**

Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas.

### P02-14 — B
**Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.**

Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores.

### P02-15 — A
**O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.**

O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas.

### P02-16 — C
**Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.**

Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem.

### P02-17 — D
**Compartilhamento entre ambientes Databricks usa shares e recipients sob governança; não exige copiar arquivos manualmente para o consumidor.**

Compartilhamento entre ambientes Databricks usa shares e recipients sob governança; não exige copiar arquivos manualmente para o consumidor.

### P02-18 — A
**Para consumidores fora do Databricks, o protocolo aberto permite acesso autorizado a dados compartilhados em clientes compatíveis; configure credenciais seguras e revogação.**

Para consumidores fora do Databricks, o protocolo aberto permite acesso autorizado a dados compartilhados em clientes compatíveis; configure credenciais seguras e revogação.

### P02-19 — A
**Clean Rooms permitem colaboração sob regras, sem expor irrestritamente dados subjacentes entre organizações; analise permissões, código e resultados autorizados.**

Clean Rooms permitem colaboração sob regras, sem expor irrestritamente dados subjacentes entre organizações; analise permissões, código e resultados autorizados.

### P02-20 — C
**Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem.**

Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem.

### P02-21 — D
**Conferir tipos do DataFrame e amostras após ingestão.**

CSV e JSON exigem cuidado com tipos, delimitadores e schema; Parquet e Delta preservam tipos; formatos de tabela como Iceberg e Delta possuem metadados de tabela que não devem ser ignorados. A evidência proposta é: Conferir tipos do DataFrame e amostras após ingestão.

### P02-22 — D
**Inserir registro incompatível e conferir captura do dado resgatado.**

Mudanças de schema precisam de política explícita. Preserve campos inesperados em coluna de resgate quando configurado; analise antes de promover mudanças. A evidência proposta é: Inserir registro incompatível e conferir captura do dado resgatado.

### P02-23 — D
**Verificar offsets mais antigos disponíveis e estimar lacuna.**

Streams de mensagens usam partições, offsets e retenção do broker. Checkpoint registra progresso do consumidor; planeje retenção para recuperação de falhas. A evidência proposta é: Verificar offsets mais antigos disponíveis e estimar lacuna.

### P02-24 — B
**Reprocessar lote e verificar comportamento de duplicatas conforme desenho.**

Um fluxo append-only mantém eventos sem sobrescrevê-los. Alterações de estado exigem CDC ou merge explicitamente; append de updates não substitui registros anteriores. A evidência proposta é: Reprocessar lote e verificar comportamento de duplicatas conforme desenho.

### P02-25 — C
**Gerar insert, update e delete de teste e comparar estado final.**

O objetivo de CDC é aplicar inserts, updates e deletes em ordem lógica. Confirme suporte de cada formato e operação na versão e edição escolhidas. A evidência proposta é: Gerar insert, update e delete de teste e comparar estado final.

### P02-26 — C
**Validar conectividade e captura de insert/update/delete no ambiente de teste.**

Conectores gerenciados podem capturar mudanças de bancos relacionais suportados e exigem configuração de identidade, rede, permissões e pré-requisitos da origem. A evidência proposta é: Validar conectividade e captura de insert/update/delete no ambiente de teste.

### P02-27 — D
**Validar acesso do destinatário permitido e ausência de acesso a tabelas não compartilhadas.**

Compartilhamento entre ambientes Databricks usa shares e recipients sob governança; não exige copiar arquivos manualmente para o consumidor. A evidência proposta é: Validar acesso do destinatário permitido e ausência de acesso a tabelas não compartilhadas.

### P02-28 — C
**Testar acesso ao compartilhamento e revogação controlada em laboratório.**

Para consumidores fora do Databricks, o protocolo aberto permite acesso autorizado a dados compartilhados em clientes compatíveis; configure credenciais seguras e revogação. A evidência proposta é: Testar acesso ao compartilhamento e revogação controlada em laboratório.

### P02-29 — C
**Conferir que só o resultado autorizado fica disponível aos participantes.**

Clean Rooms permitem colaboração sob regras, sem expor irrestritamente dados subjacentes entre organizações; analise permissões, código e resultados autorizados. A evidência proposta é: Conferir que só o resultado autorizado fica disponível aos participantes.

### P02-30 — D
**Testar consulta limitada, permissões e impacto na fonte.**

Uma conexão gerenciada e catálogo estrangeiro permitem consultar fontes sem replicar tudo; governança UC e credenciais controlam acesso. Considere latência e impacto na origem. A evidência proposta é: Testar consulta limitada, permissões e impacto na fonte.
