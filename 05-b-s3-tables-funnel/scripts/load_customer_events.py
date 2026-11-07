"""
- Load customer event data from CSV into an Apache Iceberg table in 
  Amazon S3 Tables using AWS Glue and PySpark.
"""

import sys
from awsglue.utils import getResolvedOptions
from pyspark import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql import functions as F
from pyspark.sql.types import (
    StructType,
    StructField,
    LongType,
    StringType,
)
from aws_spark_config import (
    get_aws_context,
    configure_iceberg_catalog,
)

SOURCE_PATH = "s3://ds-systems-funnel-vg/input/funnel_analysis_sample.csv"
TABLE_BUCKET = "ds-systems-funnel-tables-vg"
NAMESPACE = "funnel_analysis"
TABLE_NAME = "customer_events"
CATALOG_NAME = "s3tables"


def read_source(spark):
    schema = StructType([
        StructField("timestamp", LongType(), True),
        StructField("visitorid", LongType(), True),
        StructField("event", StringType(), True),
        StructField("itemid", LongType(), True),
        StructField("transactionid", LongType(), True),
    ])

    events = (
        spark.read
        .option("header", "true")
        .option("mode", "PERMISSIVE")
        .schema(schema)
        .csv(SOURCE_PATH)
    )

    return events.withColumn(
        "event_ts",
        F.to_timestamp(
            F.from_unixtime((F.col("timestamp") / F.lit(1000)).cast("long"))
        ),
    )


def write_table(events):
    table_identifier = f"{CATALOG_NAME}.{NAMESPACE}.{TABLE_NAME}"
    events.writeTo(table_identifier).overwrite(F.lit(True))
    print(f"Overwrote table data in {table_identifier}")


def setup_spark():
    args = getResolvedOptions(sys.argv, ["JOB_NAME"])

    spark_context = SparkContext.getOrCreate()
    glue_context = GlueContext(spark_context)
    spark = glue_context.spark_session

    job = Job(glue_context)
    job.init(args["JOB_NAME"], args)

    # Use UTC for consistent timestamp conversion, independent of the runtime environment.
    spark.conf.set("spark.sql.session.timeZone", "UTC")

    region, table_bucket_arn = get_aws_context(TABLE_BUCKET)

    configure_iceberg_catalog(
        spark, region, table_bucket_arn, CATALOG_NAME
    )

    return spark, job


def main():
    spark, job = setup_spark()

    events = read_source(spark)
    write_table(events)

    job.commit()


if __name__ == "__main__":
    main()
