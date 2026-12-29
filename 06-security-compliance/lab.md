# Laboratório 06 — Data Security & Compliance

Use apenas workspace de laboratório, catálogo/schema autorizados e dados sintéticos. Não habilite recursos pagos, publique, altere acesso ou execute exclusões em ambientes reais.

## Desafios
1. **Least privilege** — Testar SELECT autorizado e tentativa de alteração negada.
2. **ACL de workspace** — Testar acesso de leitura e ausência de permissão de gerenciamento.
3. **ABAC** — Testar acesso de principal autorizado e não autorizado em objetos tagueados.
4. **Row filters** — Testar duas identidades com regiões diferentes.
5. **Column masks** — Verificar valor mascarado para usuário restrito e integral para autorizado.
6. **Pseudonimização** — Verificar consistência de token e que não revela diretamente o valor original.
7. **PII em batch e streaming** — Testar amostras sintéticas e inspecionar saídas e logs autorizados.
8. **Retenção e purge** — Confirmar ausência do dado nas superfícies previstas após o ciclo aprovado.
9. **Identidade de execução** — Validar execução sob identidade de serviço em ambiente não produtivo.
10. **Secrets** — Verificar que código, logs e artefatos não contêm o valor do segredo.

## Aceite
- Registre o comando e resultado observado.
- Documente qualquer recurso indisponível como não executado, com fonte oficial.
- Vincule notebooks/testes em project/ e registre a conclusão em docs/progress.md.
