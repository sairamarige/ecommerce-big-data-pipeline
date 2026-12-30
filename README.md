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
## Project Architecture

![E-Commerce Big Data Pipeline Architecture](images/big-data-architecture.png)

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


## Installation

### 1. Clone the repository

```bash
git clone https://github.com/sairamarige/ecommerce-big-data-pipeline.git
cd ecommerce-big-data-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run automated tests

```bash
python -m pytest tests/ -v
```

### 5. Run the pipeline

```bash
python -m src.main
```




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
