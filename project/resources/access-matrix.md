# Matriz de acesso proposta (não implantada)
| Papel | Objeto | Acesso mínimo |
|---|---|---|
| Serviço de ingestão | Bronze | Escrita e leitura requeridas |
| Serviço de tratamento | Bronze/Silver/Gold | Leitura/escrita conforme tarefa |
| Analistas | Gold | USE CATALOG, USE SCHEMA, SELECT |
| Governança | Escopo autorizado | Gestão de tags/políticas conforme função |
Avalie ABAC, row filters, masks, auditoria e remoção de acesso. Não aplique grants sem autorização do proprietário.
