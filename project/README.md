# Retail Sales Lakehouse — Professional extension

Este laboratório estende o case do Associate: ingestão incremental, CDC com ordenação, qualidade, Gold, segurança, monitoramento e deployment.

## Arquitetura
```mermaid
flowchart LR
 A[JSONL / CDC] --> B[Bronze append]
 B --> Q[Quarentena]
 B --> S[Silver latest state]
 S --> G[Gold KPIs]
 G --> V[Metric View / relatório]
 O[Jobs + event logs] --> B
 O --> S
 U[Unity Catalog / access] --> S
 U --> G
```

## Como executar
1. Crie ou selecione catálogo/schema isolado, autorizados para escrita, no Databricks. Não use ambiente de empresa.
2. Faça upload dos 2 JSONL e do CSV para um volume autorizado. Forneça o caminho via widgets.
3. Importe notebooks Python como source no Databricks. Rode 01, 02, 03, 04 nessa ordem. Os exemplos são **batch de laboratório** com processamento determinístico completo dos arquivos; não são implementação de streaming produção. O exercício 05 contém um caminho incremental Auto Loader e requisitos.
4. Valide resultado 150, chaves O001 e O004, ausência O002 e registro O003 na quarentena. Reexecute e compare. Execute testes.
5. Desenhe variantes com Lakeflow Connect/AUTO CDC, controle de acesso/ABAC, system tables, CDF, LCs e metric views quando seu ambiente permitir.
6. Faça commit das evidências próprias e resultados observados. Este kit foi validado estaticamente; não foi executado em um workspace Databricks real.

## Entregas
- Bronze preserva eventos, sequência e metadados.
- Silver aplica validações, deduplicação e CDC; Gold usa grão consistente.
- Runbook e qualidade, plano de acesso mínimo, comparação de desempenho.
- Bundle dev como exemplo de estrutura, validar previamente no CLI. Sem deployment automático.
