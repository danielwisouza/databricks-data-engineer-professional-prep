# Databricks notebook source
# MAGIC %md
# MAGIC **Exercício opcional**. Use diretório de chegada separado, checkpoint e schemaLocation exclusivos para cada fluxo. Não aponte para arquivos já processados por outro fluxo. Leia documentação Auto Loader na sua edição. Configure nomes/paths abaixo em laboratório; não rode automaticamente.
# COMMAND ----------
# Example: spark.readStream.format("cloudFiles")...
# bronze = (spark.readStream.format("cloudFiles")
#   .option("cloudFiles.format", "json")
#   .option("cloudFiles.schemaLocation", schema_location)
#   .load(source_path))
# query = (bronze.writeStream.format("delta")
#   .option("checkpointLocation", checkpoint_path)
#   .trigger(availableNow=True)
#   .toTable(target_table))
# query.awaitTermination()
# COMMAND ----------
# MAGIC %md
# MAGIC Para CDC avançado, configure um Lakeflow Pipeline com AUTO CDC: chaves, sequência, delete e SCD Type 1/2. Documente por que a hora de chegada não é suficiente. Valide com os dois lotes sintéticos; não apague o checkpoint para fingir recuperação.
