# Testes do Retail Sales Lakehouse

Execute os comandos na raiz do repositório.

## Referência em Python

```bash
python -m unittest discover -s project/tests -v
```

O teste de referência usa apenas a biblioteca padrão. Ele calcula o estado final dos dois lotes sem executar o notebook. São esperados dois pedidos ativos, total de 150 e um evento inválido.

## Notebook Silver em Spark local

Use Python 3.11 e Java 17. Em um ambiente virtual, execute:

```bash
python -m pip install pyspark==3.5.5
python project/tests/spark_silver.py -v
```

O teste executa `02_silver.py` com DataFrames reais. Ele simula os widgets, a leitura da Bronze no catálogo, a gravação de tabelas e a exibição dos resultados.

| Cenário | Resultado esperado |
| --- | --- |
| Dois lotes originais | O001 na sequência 3 com valor 110 e O004 na sequência 1 com valor 40. O002 foi excluído e O003 vai para a quarentena. |
| Lotes repetidos em ordem diferente | Mesmo esquema e mesmos pedidos na Silver. A quarentena preserva as duas ocorrências inválidas. |
| Mesma chave e sequência com valores diferentes | O notebook interrompe a execução antes de gravar a Silver. |
| Campos obrigatórios nulos, operação desconhecida ou valor negativo | Seis eventos na quarentena e nenhum pedido ativo. |

O workflow **Retail Silver CDC** roda as duas suítes em pull requests e em pushes na main que alterem o projeto, os dados de exemplo ou o próprio workflow.

## Validação no Databricks

Execute `04_validate.py` no ambiente de laboratório para verificar as tabelas materializadas. A suíte local não testa persistência Delta, permissões do Unity Catalog nem integridade da dimensão no workspace.
