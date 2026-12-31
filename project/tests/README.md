# Testes
04_validate.py comprova invariantes do notebook. Acrescente testes unitários de schema, mesmas chaves após rerun, duplicata exata, sequência conflitante e integridade da dimensão. Use `assertDataFrameEqual` e `assertSchemaEqual` no runtime compatível. Registre teste esperado vs observado.

Teste de fixtures local (sem Databricks): `python -m unittest discover -s project/tests -v`. Isso não valida execução do Spark/Delta em workspace.
