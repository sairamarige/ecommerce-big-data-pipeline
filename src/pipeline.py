
from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    trim,
    when,
    lit
)


def remove_duplicates(df: DataFrame) -> DataFrame:
    """
    Remove duplicate orders using order_id.
    """
    return df.dropDuplicates(["order_id"])


def split_valid_and_invalid_orders(
    df: DataFrame
) -> tuple[DataFrame, DataFrame]:
    """
    Separate valid and invalid orders.

    Invalid records:
    - Missing or empty city
    - Missing order amount
    - Negative order amount
    """

    checked_df = df.withColumn(
        "validation_reason",
        when(
            col("city").isNull() | (trim(col("city")) == ""),
            lit("Missing city")
        ).when(
            col("amount").isNull(),
            lit("Missing amount")
        ).when(
            col("amount") < 0,
            lit("Negative amount")
        ).otherwise(lit(None))
    )

    valid_df = checked_df.filter(
        col("validation_reason").isNull()
    ).drop("validation_reason")

    invalid_df = checked_df.filter(
        col("validation_reason").isNotNull()
    )

    return valid_df, invalid_df


def calculate_total_revenue(df: DataFrame) -> int:
    """
    Calculate total order revenue.
    """
    result = df.agg({"amount": "sum"}).first()[0]
    return int(result or 0)
