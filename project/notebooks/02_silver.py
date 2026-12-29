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

bronze=spark.table(table("bronze"))
valid=(F.col("order_id").isNotNull() & F.col("seq").isNotNull() & F.col("op").isin("I","U","D") & F.col("amount").isNotNull() & (F.col("amount")>=0))
valid=F.coalesce(valid,F.lit(False))
bronze.filter(~valid).write.format("delta").mode("overwrite").saveAsTable(table("quarantine"))
# Remove exact duplicate business events; if same key and sequence conflict, stop instead of choosing arbitrarily.
cols=["order_id","customer_id","event_ts","seq","op","amount","status"]
dedup=bronze.filter(valid).select(*cols).dropDuplicates(cols)
assert dedup.groupBy("order_id","seq").count().filter("count > 1").count()==0, "Conflicting sequence"
latest=dedup.withColumn("rn",F.row_number().over(Window.partitionBy("order_id").orderBy(F.desc("seq")))).filter("rn=1").drop("rn")
silver=latest.filter("op <> 'D'")
silver.write.format("delta").mode("overwrite").saveAsTable(table("silver"))
display(silver)
