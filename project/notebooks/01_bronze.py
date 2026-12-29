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

dbutils.widgets.text("input_dir","")
path=dbutils.widgets.get("input_dir").rstrip("/")
assert path.startswith("/Volumes/"), "Informe caminho do volume de laboratório."
schema_input="order_id STRING, customer_id STRING, event_ts TIMESTAMP, seq INT, op STRING, amount DOUBLE, status STRING"
events=spark.read.schema(schema_input).json([path+"/orders_batch1.jsonl",path+"/orders_batch2.jsonl"])
bronze=events.withColumn("ingested_at",F.current_timestamp())
bronze.write.format("delta").mode("overwrite").saveAsTable(table("bronze"))
display(spark.table(table("bronze")))
