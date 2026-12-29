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
assert path.startswith("/Volumes/")
customers=spark.read.option("header",True).csv(path+"/customers.csv")
assert customers.groupBy("customer_id").count().filter("count>1").count()==0
silver=spark.table(table("silver"))
gold=silver.join(customers,"customer_id","left").groupBy("region").agg(F.sum("amount").alias("total_amount"),F.count("*").alias("orders"))
gold.write.format("delta").mode("overwrite").saveAsTable(table("gold"))
display(gold)
