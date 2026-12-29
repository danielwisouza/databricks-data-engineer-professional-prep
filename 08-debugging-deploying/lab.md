# Laboratório 08 — Debugging and Deploying

Use apenas workspace de laboratório, catálogo/schema autorizados e dados sintéticos. Não habilite recursos pagos, publique, altere acesso ou execute exclusões em ambientes reais.

## Desafios
1. **Spark UI** — Identificar stage dominante e comparar bytes de shuffle.
2. **Driver e executor logs** — Localizar erro correspondente à tarefa e horário.
3. **Query profile** — Registrar baseline e comparação após ajuste.
4. **Job repair** — Simular falha em último step e confirmar execução reparada.
5. **Parameter overrides** — Testar janela isolada e verificar que dias vizinhos não mudaram.
6. **Pipeline diagnostics** — Reproduzir com registro sintético inválido e identificar regra.
7. **Bundle validation** — Validar bundle no target de desenvolvimento sem executar em produção.
8. **Targets e deployment** — Verificar resolução das variáveis para cada target.
9. **Git Folders e CI/CD** — Simular PR com teste falhando e confirmar bloqueio.
10. **Rollback e recuperação** — Em laboratório, reproduzir alteração, recuperar e reconciliar dados.

## Aceite
- Registre o comando e resultado observado.
- Documente qualquer recurso indisponível como não executado, com fonte oficial.
- Vincule notebooks/testes em project/ e registre a conclusão em docs/progress.md.
