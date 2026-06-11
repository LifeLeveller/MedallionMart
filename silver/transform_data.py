# Databricks notebook source
# MAGIC %md
# MAGIC # Silver Layer: Clean and Validate
# MAGIC Fix the data quality issues that came from bronze.

# COMMAND ----------

from pyspark.sql import functions as F
from pyspark.sql.window import Window

catalog = "ranjini"
bronze = "bronze"
silver = "silver"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{silver}")

# COMMAND ----------
# MAGIC %md ## Customers: dedupe by email, fill nulls, flag missing emails

customers = spark.table(f"{catalog}.{bronze}.customers_raw")

# Keep the earliest signup per email. Null emails are kept as-is, not merged.
w = Window.partitionBy("email").orderBy("customer_id")

customers_clean = (
    customers
    .withColumn("row_num", F.row_number().over(w))
    .filter((F.col("row_num") == 1) | (F.col("email").isNull()))
    .drop("row_num")
    .withColumn("country", F.coalesce(F.col("country"), F.lit("Unknown")))
    .withColumn("has_valid_email", F.col("email").isNotNull())
)

customers_clean.write.mode("overwrite").option("mergeSchema", "true") \
    .saveAsTable(f"{catalog}.{silver}.customers")

print(f"Customers: {customers.count()} raw -> {customers_clean.count()} clean")

# COMMAND ----------
# MAGIC %md ## Orders: flag orphan and null customers, fill null payment method

orders = spark.table(f"{catalog}.{bronze}.orders_raw")
valid_ids = customers_clean.select("customer_id").withColumn("is_valid_customer", F.lit(True))

orders_clean = (
    orders
    .join(valid_ids, on="customer_id", how="left")
    .withColumn("is_valid_customer", F.coalesce(F.col("is_valid_customer"), F.lit(False)))
    .withColumn("payment_method", F.coalesce(F.col("payment_method"), F.lit("unknown")))
)

orders_clean.write.mode("overwrite").option("mergeSchema", "true") \
    .saveAsTable(f"{catalog}.{silver}.orders")

orphans = orders_clean.filter(F.col("is_valid_customer") == False).count()
print(f"Orders: {orders.count()} total, {orphans} flagged as orphan or null customer")

# COMMAND ----------
# MAGIC %md ## Reference tables: pass through clean

for t in ["products", "order_items", "customer_activity", "returns"]:
    df = spark.table(f"{catalog}.{bronze}.{t}_raw")
    df.write.mode("overwrite").saveAsTable(f"{catalog}.{silver}.{t}")
    print(f"Passed through {t}")

# COMMAND ----------

spark.sql(f"SHOW TABLES IN {catalog}.{silver}").display()