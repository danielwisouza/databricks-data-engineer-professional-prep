# Laboratório 09 — Data Modeling

Use apenas workspace de laboratório, catálogo/schema autorizados e dados sintéticos. Não habilite recursos pagos, publique, altere acesso ou execute exclusões em ambientes reais.

## Desafios
1. **Grão da fato** — Conferir unicidade no grão definido.
2. **Modelo estrela** — Comparar resultado do modelo estrela com consulta detalhada.
3. **SCD Type 1** — Aplicar correção e verificar uma versão atual por chave.
4. **SCD Type 2** — Alterar categoria e validar dois eventos antes/depois da mudança.
5. **Delta e Iceberg layout** — Medir distribuição de tamanho e tempo de leitura antes/depois.
6. **Particionamento** — Comparar volume por partição e filtros representativos.
7. **Clustering para relações** — Medir bytes e arquivos por filtro antes/depois.
8. **Materialized views** — Comparar tempo de consulta e correção após atualização.
9. **Metric Views** — Comparar resultados em consumidores usando mesma definição.
10. **Medidas não aditivas** — Comparar o resultado com cálculo sobre os eventos originais.

## Aceite
- Registre o comando e resultado observado.
- Documente qualquer recurso indisponível como não executado, com fonte oficial.
- Vincule notebooks/testes em project/ e registre a conclusão em docs/progress.md.
