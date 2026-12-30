
from pyspark.sql import SparkSession

from src.pipeline import (
    remove_duplicates,
    split_valid_and_invalid_orders,
    calculate_total_revenue
)


def main():

    spark = (
        SparkSession.builder
        .appName("EcommerceBigDataPipeline")
        .getOrCreate()
    )

    # Read source data
    orders_df = spark.read.option(
        "header", True
    ).option(
        "inferSchema", True
    ).csv("data/orders.csv")

    print("Raw record count:", orders_df.count())

    # Remove duplicate orders
    unique_df = remove_duplicates(orders_df)

    print("Records after deduplication:", unique_df.count())

    # Separate valid and invalid records
    valid_df, invalid_df = split_valid_and_invalid_orders(
        unique_df
    )

    print("Valid records:", valid_df.count())
    print("Invalid records:", invalid_df.count())

    # Calculate revenue
    revenue = calculate_total_revenue(valid_df)

    print("Validated revenue:", revenue)

    # Save outputs
    valid_df.write.mode("overwrite").parquet(
        "output/silver/orders"
    )

    invalid_df.write.mode("overwrite").parquet(
        "output/quarantine/orders"
    )

    print("Pipeline completed successfully!")

    spark.stop()


if __name__ == "__main__":
    main()
