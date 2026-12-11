from pyspark.sql.functions import *
from pyspark.sql.types import *

# Read Bronze Data

df_bronze=spark.read.parquet('abfss://retail@stsynapxfhirdev01.dfs.core.windows.net/bronze/manish040596/azure-data-engineer-projects/refs/heads/main/retail_transactions_bronze.parquet')
df_bronze.show()

# Silver Transform -Clean

df_silver = (
    df_bronze
    .filter(col("event_type") == "purchase")
    .dropna(subset=["customer_id", "amount"])
    .withColumn("event_date", to_date(col("event_timestamp")))
    .withColumn("payment_method", lower(col("payment_method")))
    .withColumn("amount", col("amount").cast("float"))
    .select(
        "event_id", "customer_id", "event_date", "product_id",
        "product_category", "payment_method", "amount", "location"
    )
)
df_silver.write.mode("overwrite").parquet("abfss://retail@stsynapxfhirdev01.dfs.core.windows.net/silver/")
