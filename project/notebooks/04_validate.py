# Databricks notebook source
# MAGIC %md
# MAGIC Use somente catálogo, schema e volume de estudo autorizados. Este notebook cria ou sobrescreve apenas tabelas com prefixo professional_lab_ no schema informado.
# COMMAND ----------
import re
from pyspark.sql import functions as F, Window
dbutils.widgets.text("catalog","")
dbutils.widgets.text("schema","")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")
assert all(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", x) for x in [catalog,schema]), "Informe catalog/schema de laboratório válidos."
def table(name): return f"{catalog}.{schema}.professional_lab_{name}"

silver=spark.table(table("silver"))
assert silver.count()==2
assert {r.order_id for r in silver.select("order_id").collect()}=={"O001","O004"}
assert silver.agg(F.sum("amount")).first()[0]==150.0
assert spark.table(table("quarantine")).filter("order_id='O003'").count()==1
assert spark.table(table("gold")).agg(F.sum("total_amount")).first()[0]==150.0
print("Expected invariants passed.")
