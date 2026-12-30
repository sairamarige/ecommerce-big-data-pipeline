
import logging
import os

from pyspark.sql import SparkSession

from src.pipeline import (
    remove_duplicates,
    split_valid_and_invalid_orders,
    calculate_total_revenue
)


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def main():

    spark = None

    try:
        logger.info("Starting E-commerce Big Data Pipeline")

        spark = (
            SparkSession.builder
            .appName("EcommerceBigDataPipeline")
            .getOrCreate()
        )

        input_path = "data/orders.csv"

        if not os.path.exists(input_path):
            raise FileNotFoundError(
                f"Input file not found: {input_path}"
            )

        # Read source data
        logger.info("Reading source data")

        orders_df = spark.read.option(
            "header", True
        ).option(
            "inferSchema", True
        ).csv(input_path)

        raw_count = orders_df.count()
        logger.info("Raw records: %s", raw_count)

        # Remove duplicates
        unique_df = remove_duplicates(orders_df)

        unique_count = unique_df.count()
        logger.info("Records after deduplication: %s", unique_count)

        # Validate records
        valid_df, invalid_df = split_valid_and_invalid_orders(
            unique_df
        )

        valid_count = valid_df.count()
        invalid_count = invalid_df.count()

        logger.info("Valid records: %s", valid_count)
        logger.info("Invalid records: %s", invalid_count)

        # Calculate revenue
        revenue = calculate_total_revenue(valid_df)

        logger.info("Validated revenue: %s", revenue)

        # Save outputs
        valid_df.write.mode("overwrite").parquet(
            "output/silver/orders"
        )

        invalid_df.write.mode("overwrite").parquet(
            "output/quarantine/orders"
        )

        logger.info("Parquet outputs saved successfully")
        logger.info("Pipeline completed successfully")

    except Exception:
        logger.exception("Pipeline execution failed")
        raise

    finally:
        if spark is not None:
            spark.stop()
            logger.info("Spark session stopped")


if __name__ == "__main__":
    main()
