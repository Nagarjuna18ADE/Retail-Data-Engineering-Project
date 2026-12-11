from pyspark.sql.functions import *
from pyspark.sql.types import *

# Read Silver Data
df_silver = spark.read.parquet("abfss://retail@stsynapxfhirdev01.dfs.core.windows.net/silver/")
df_silver.show()

# Gold Bussiness Trasfomation
df_daily_revenue = (
    df_silver.groupBy("event_date")
    .agg(round(sum("amount"),2).alias("daily_revenue"), count("*").alias("total_purchases"))
)

df_daily_revenue.write.mode("overwrite").parquet("abfss://retail@stsynapxfhirdev01.dfs.core.windows.net/gold/")

