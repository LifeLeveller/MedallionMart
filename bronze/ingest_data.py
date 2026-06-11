# Databricks notebook source

# MAGIC %md
# MAGIC # Bronze Layer: Shopify Data Ingestion
# MAGIC Load raw Shopify data into bronze tables in Unity Catalog

# COMMAND

# Configuration
catalog_name = "main"  # Use default catalog on free tier
schema_name = "bronze"
data_path = "/Users/ranjini/Documents/LifeLeveller/MedallionMart/data/shopify/"

# COMMAND

# Create schema if it doesn't exist
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog_name}.{schema_name}")

# COMMAND

# Load Customers
customers_df = spark.read.csv(f"{data_path}/customers.csv", header=True, inferSchema=True)
customers_df.write.mode("overwrite").option("mergeSchema", "true").saveAsTable(f"{catalog_name}.{schema_name}.customers_raw")

print(f"Loaded {customers_df.count()} customers")

# COMMAND

# Load Products
products_df = spark.read.csv(f"{data_path}/products.csv", header=True, inferSchema=True)
products_df.write.mode("overwrite").option("mergeSchema", "true").saveAsTable(f"{catalog_name}.{schema_name}.products_raw")

print(f"Loaded {products_df.count()} products")

# COMMAND

# Load Orders
orders_df = spark.read.csv(f"{data_path}/orders.csv", header=True, inferSchema=True)
orders_df.write.mode("overwrite").option("mergeSchema", "true").saveAsTable(f"{catalog_name}.{schema_name}.orders_raw")

print(f"Loaded {orders_df.count()} orders")

# COMMAND

# Load Order Items
order_items_df = spark.read.csv(f"{data_path}/order_items.csv", header=True, inferSchema=True)
order_items_df.write.mode("overwrite").option("mergeSchema", "true").saveAsTable(f"{catalog_name}.{schema_name}.order_items_raw")

print(f"Loaded {order_items_df.count()} order items")

# COMMAND

# Verify all tables are created
spark.sql(f"SHOW TABLES IN {catalog_name}.{schema_name}").display()