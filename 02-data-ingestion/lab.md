# Laboratório 02 — Data Ingestion & Acquisition

Use apenas workspace de laboratório, catálogo/schema autorizados e dados sintéticos. Não habilite recursos pagos, publique, altere acesso ou execute exclusões em ambientes reais.

## Desafios
1. **Formatos de origem** — Conferir tipos do DataFrame e amostras após ingestão.
2. **Schema evolution** — Inserir registro incompatível e conferir captura do dado resgatado.
3. **Kafka e offsets** — Verificar offsets mais antigos disponíveis e estimar lacuna.
4. **Append-only** — Reprocessar lote e verificar comportamento de duplicatas conforme desenho.
5. **CDC em Delta e Iceberg** — Gerar insert, update e delete de teste e comparar estado final.
6. **Lakeflow Connect** — Validar conectividade e captura de insert/update/delete no ambiente de teste.
7. **OpenSharing D2D** — Validar acesso do destinatário permitido e ausência de acesso a tabelas não compartilhadas.
8. **OpenSharing aberto** — Testar acesso ao compartilhamento e revogação controlada em laboratório.
9. **Clean Rooms** — Conferir que só o resultado autorizado fica disponível aos participantes.
10. **Lakehouse Federation** — Testar consulta limitada, permissões e impacto na fonte.

## Aceite
- Registre o comando e resultado observado.
- Documente qualquer recurso indisponível como não executado, com fonte oficial.
- Vincule notebooks/testes em project/ e registre a conclusão em docs/progress.md.
