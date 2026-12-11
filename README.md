# End-to-End Retail Data Engineering Project
### Azure Data Factory | Azure Data Lake Storage Gen2 | Apache Spark | Azure Synapse Analytics

## 1. Project Overview

This project demonstrates an end-to-end Azure Data Engineering solution for a retail business using the Medallion Architecture.

The solution extracts retail purchase data from a REST API, ingests the raw data into Azure Data Lake Storage Gen2 (ADLS Gen2), processes and transforms the data using Apache Spark, and generates daily purchase and revenue reports.

The final aggregated data is exposed through Azure Synapse Analytics Serverless SQL Pool using external tables, enabling clients and business teams to access daily business reports through SQL queries.

## 2. Business Requirements

The retail business requires a centralized data platform to analyze daily customer purchases and revenue.

The key business requirements are:

- Extract retail purchase data from a REST API.
- Store the original source data in the Bronze layer.
- Clean and transform purchase data in the Silver layer.
- Generate daily purchase and revenue aggregations in the Gold layer.
- Make the aggregated data accessible to clients through Synapse Serverless SQL Pool.
- Support daily reporting and business analysis.

### Expected Business Reports

The solution provides the following business metrics:

- Daily total purchase count.
- Daily total revenue.
- Purchase trends over different dates.
- Revenue trends over different reporting periods.

## 3. Solution Architecture

The project follows the Medallion Architecture, which organizes data into three layers: Bronze, Silver, and Gold.

**End-to-End Data Flow:**

REST API → Azure Data Factory → ADLS Gen2 (Bronze) → Apache Spark (Silver) → Apache Spark (Gold) → Synapse Serverless SQL Pool → Client Reporting

### Bronze Layer – Raw Data Ingestion

- Extract raw purchase data from the REST API using Azure Data Factory.
- Store the original API response in ADLS Gen2.
- Preserve source data without applying business transformations.
- Maintain raw data for auditing, traceability, and future reprocessing.

### Silver Layer – Data Cleansing and Transformation

- Read raw data from the Bronze layer.
- Perform data cleansing and validation using Apache Spark.
- Handle missing values and duplicate records.
- Standardize purchase dates and data formats.
- Apply appropriate data types to business columns.
- Create a clean and structured purchase dataset.
- Store the transformed data in Parquet format.

### Gold Layer – Business Aggregation

- Read the cleansed purchase data from the Silver layer.
- Perform business-level aggregations using Apache Spark.
- Calculate the total number of purchases for each day.
- Calculate total revenue for each day.
- Generate a business-ready daily retail report.
- Store the aggregated dataset in Parquet format in ADLS Gen2.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Azure Data Factory | REST API data ingestion and pipeline orchestration |
| Azure Data Lake Storage Gen2 | Storage for Bronze, Silver, and Gold layers |
| Apache Spark | Data cleansing, transformation, and aggregation |
| Azure Synapse Analytics | Data querying and analytics |
| Synapse Serverless SQL Pool | Exposing Gold data through external SQL tables |
| Parquet | Optimized columnar storage format |
| SQL | External table creation and business reporting |

## 5. Data Processing Workflow

The complete solution consists of the following stages:

1. **Source Extraction:** Retrieve retail purchase data from the REST API.
2. **Data Ingestion:** Use Azure Data Factory to copy the raw API response into ADLS Gen2.
3. **Bronze Storage:** Preserve the source data in its original structure.
4. **Silver Transformation:** Use Apache Spark to clean, validate, and standardize purchase records.
5. **Gold Aggregation:** Calculate daily purchase counts and revenue.
6. **Data Storage:** Store the final aggregated data in Parquet format.
7. **SQL Exposure:** Create external SQL tables in Synapse Serverless SQL Pool pointing to the Gold dataset.
8. **Client Reporting:** Allow clients and reporting teams to query daily purchase and revenue metrics.

## 6. Storage Layer Organization

The ADLS Gen2 storage follows a logical Medallion folder structure:

- **Bronze:** Stores raw REST API responses.
- **Silver:** Stores cleaned and transformed purchase datasets in Parquet format.
- **Gold:** Stores aggregated daily purchase and revenue reports in Parquet format.

This separation makes the data platform easier to maintain, troubleshoot, and extend.

## 7. Gold Layer – Expected Reporting Output

The Gold layer provides a daily aggregated report containing:

| Business Metric | Description |
|---|---|
| Purchase Date | Date on which purchases occurred |
| Total Purchases | Total number of unique purchases |
| Total Revenue | Total revenue generated on that date |

The aggregated data can be queried by clients through Synapse Serverless SQL Pool.

## 8. Data Accessibility and Reporting

Azure Synapse Analytics Serverless SQL Pool provides SQL-based access to the Gold-layer Parquet files.

External tables are created to expose the aggregated dataset without requiring the data to be physically loaded into a dedicated SQL table.

This enables clients and business teams to:

- Query daily purchase information.
- Analyze daily revenue.
- Compare business performance across dates.
- Integrate the aggregated data with downstream reporting tools.

## 9. Key Project Highlights

- Implemented an end-to-end Azure Data Engineering workflow.
- Integrated REST API data ingestion using Azure Data Factory.
- Designed a Medallion Architecture using ADLS Gen2.
- Performed data cleansing and transformations using Apache Spark.
- Implemented daily business aggregations for purchase count and revenue.
- Used Parquet format for optimized analytical storage.
- Exposed Gold-layer datasets through Synapse Serverless SQL Pool.
- Enabled SQL-based access to business-ready retail data.

## 10. Business Benefits

- Automated retail data ingestion and processing.
- Improved data quality and consistency.
- Centralized data storage and management.
- Simplified daily purchase and revenue reporting.
- Reduced dependency on manual data preparation.
- Enabled scalable analytical data access for retail clients.

## 11. Future Enhancements

- Implement incremental data ingestion.
- Introduce metadata-driven pipeline execution.
- Add automated pipeline monitoring and failure notifications.
- Integrate Power BI dashboards for interactive reporting.
- Implement data quality checks and reconciliation.
- Add historical trend analysis and customer-level analytics.

## 12. Conclusion

This project demonstrates how Azure Data Factory, ADLS Gen2, Apache Spark, and Azure Synapse Analytics can work together to build an end-to-end Retail Data Engineering solution.

By implementing the Medallion Architecture, the solution transforms raw REST API data into clean, structured, and business-ready datasets, enabling retail clients to analyze daily purchases and revenue efficiently.
