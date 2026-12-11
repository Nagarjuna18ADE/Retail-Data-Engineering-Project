CREATE DATABASE RetailServerless;

CREATE EXTERNAL DATA SOURCE ds_retail
WITH (
    LOCATION = 'https://stsynapxfhirdev01.dfs.core.windows.net/retail'
);


CREATE EXTERNAL FILE FORMAT ParquetFormat
WITH (
    FORMAT_TYPE = PARQUET
);

CREATE EXTERNAL TABLE DailyRevenue (
    event_date DATE,
    daily_revenue FLOAT,
    total_purchases INT
)
WITH (
    LOCATION = '/gold/',  -- Important: folder path only
    DATA_SOURCE = ds_retail,
    FILE_FORMAT = ParquetFormat
);



select * from DailyRevenue
