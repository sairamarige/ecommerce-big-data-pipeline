# E-Commerce Big Data Analytics Pipeline

## Project Overview

This project implements an end-to-end Big Data analytics pipeline using Python and Apache PySpark. It processes synthetic e-commerce data through Bronze, Silver, and Gold layers to demonstrate data ingestion, cleaning, validation, transformation, and business analytics.

## Objectives

- Build a structured data processing pipeline.
- Implement the Medallion Architecture (Bronze, Silver, Gold).
- Handle duplicate and invalid records.
- Perform distributed data transformations using PySpark.
- Generate business insights using analytical aggregations.
- Validate data quality and test pipeline outputs.

## Technology Stack

- Python
- Apache Spark
- PySpark
- PySpark SQL
- Parquet
- Pytest
- Google Colab
- Git and GitHub

## Pipeline Architecture

```text
CSV / JSON Source Data
        |
        v
   Bronze Layer
   Raw Data Storage
        |
        v
   Silver Layer
   Data Cleaning
   Deduplication
   Data Validation
   Invalid Record Quarantine
        |
        v
    Gold Layer
    Business Aggregations
        |
        v
   Business Analytics
```                                                                                                                                                                                                     
flowchart TD
    A["Source Data<br/>orders.csv<br/>customers.json<br/>products.csv"]

    B["Data Ingestion<br/>Python + PySpark"]

    C["Bronze Layer<br/>Raw Data in Parquet"]

    D["Silver Layer<br/>Cleaning + Deduplication<br/>Validation + Quarantine"]

    E["Gold Layer<br/>Business Aggregations"]

    F["City-wise Sales"]
    G["Product Performance"]
    H["Customer Revenue"]
    I["Monthly Revenue"]

    J["Data Quality Checks<br/>PySpark + Pytest"]

    K["Business Insights<br/>Analytics and Reporting"]

    A --> B --> C --> D --> E
    D --> J
    E --> F
    E --> G
    E --> H
    E --> I
    F --> K
    G --> K
    H --> K
    I --> K


## Dataset

The project uses synthetic e-commerce data containing:

- Orders
- Customers
- Products

The dataset is created for learning and demonstration purposes and does not contain real customer information.

## Data Processing Results

| Metric | Result |
|---|---:|
| Raw order records | 11 |
| Deduplicated orders | 10 |
| Valid orders | 8 |
| Quarantined records | 2 |
| Total valid revenue | ₹215,000 |
| Average Order Value | ₹26,875 |

## Business Analytics

The Gold layer generates:

- Sales by city
- Sales by product
- Sales by customer
- Monthly revenue
- Order status analysis

### Key Insights

- Hyderabad generated the highest revenue: ₹105,000.
- Laptop was the highest-revenue product: ₹105,000.
- January generated ₹90,000 in revenue.
- Ravi was the highest-revenue customer: ₹65,000.

## Data Quality and Testing

The pipeline includes validation checks for:

- Duplicate order IDs
- Missing city values
- Negative order amounts
- Null order IDs
- Revenue reconciliation

Pytest is used for testing analytical functions, alongside PySpark DataFrame validation checks.

## How to Run

1. Open the notebook in Google Colab.
2. Install the required dependencies:

```python
!pip install -q pyspark==3.5.7 pytest
```

3. Run the notebook cells in order.
4. Review the Bronze, Silver, and Gold outputs.
5. Run the testing and validation sections.

## Project Limitations

- Uses synthetic data rather than live business data.
- Runs Spark locally through Google Colab.
- Does not currently use a multi-node production cluster.
- Does not include a deployed orchestration or streaming service.

## Future Improvements

- Integrate Apache Kafka for real-time ingestion.
- Add Apache Airflow for workflow orchestration.
- Move data storage to cloud object storage.
- Implement incremental processing.
- Add pipeline monitoring and logging.
- Build an interactive analytics dashboard.

## Author

**Sairam**

GitHub: https://github.com/sairamarige

---

*An educational Big Data Engineering project demonstrating an end-to-end PySpark analytics pipeline.*
