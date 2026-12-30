
import pytest
from pyspark.sql import SparkSession

from src.pipeline import (
    remove_duplicates,
    split_valid_and_invalid_orders,
    calculate_total_revenue
)


@pytest.fixture(scope="module")
def spark():
    session = (
        SparkSession.builder
        .master("local[2]")
        .appName("PipelineTests")
        .getOrCreate()
    )

    yield session
    session.stop()


@pytest.fixture
def sample_orders(spark):
    data = [
        (101, "Ravi", "Hyderabad", 300),
        (102, "Priya", "Chennai", 200),
        (103, "Rahul", None, 100),
        (104, "Anu", "Mumbai", -50),
        (101, "Ravi", "Hyderabad", 300)
    ]

    columns = ["order_id", "customer", "city", "amount"]

    return spark.createDataFrame(data, columns)


def test_remove_duplicates(sample_orders):
    result = remove_duplicates(sample_orders)

    assert result.count() == 4


def test_split_valid_and_invalid_orders(sample_orders):
    unique_orders = remove_duplicates(sample_orders)

    valid_df, invalid_df = split_valid_and_invalid_orders(
        unique_orders
    )

    assert valid_df.count() == 2
    assert invalid_df.count() == 2


def test_calculate_total_revenue(sample_orders):
    unique_orders = remove_duplicates(sample_orders)

    valid_df, _ = split_valid_and_invalid_orders(
        unique_orders
    )

    revenue = calculate_total_revenue(valid_df)

    assert revenue == 500
