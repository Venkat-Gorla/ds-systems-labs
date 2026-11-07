import sys
import boto3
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


SOURCE_PATH = "s3://ds-systems-funnel-vg/input/funnel_analysis_sample.csv"
TABLE_BUCKET = "ds-systems-funnel-tables-vg"
NAMESPACE = "funnel_analysis"
TABLE_NAME = "customer_events"
CATALOG_NAME = "s3tables"


def get_aws_context():
    session = boto3.session.Session()
    region = session.region_name
    if not region:
        raise RuntimeError(
            "AWS region was not available from the Glue runtime.")

    account_id = session.client(
        "sts", region_name=region).get_caller_identity()["Account"]
    table_bucket_arn = (
        f"arn:aws:s3tables:{region}:{account_id}:bucket/{TABLE_BUCKET}"
    )
    return region, table_bucket_arn


# Configure Spark to access Amazon S3 Tables through the Iceberg REST catalog.
def configure_iceberg_catalog(spark, region, table_bucket_arn):
    catalog_prefix = f"spark.sql.catalog.{CATALOG_NAME}"

    settings = {
        catalog_prefix: "org.apache.iceberg.spark.SparkCatalog",
        f"{catalog_prefix}.type": "rest",
        f"{catalog_prefix}.uri": f"https://s3tables.{region}.amazonaws.com/iceberg",
        f"{catalog_prefix}.warehouse": table_bucket_arn,
        f"{catalog_prefix}.rest.sigv4-enabled": "true",
        f"{catalog_prefix}.rest.signing-name": "s3tables",
        f"{catalog_prefix}.rest.signing-region": region,
        f"{catalog_prefix}.io-impl": "org.apache.iceberg.aws.s3.S3FileIO",
    }

    for key, value in settings.items():
        spark.conf.set(key, value)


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


def main():
    args = getResolvedOptions(sys.argv, ["JOB_NAME"])

    spark_context = SparkContext.getOrCreate()
    glue_context = GlueContext(spark_context)
    spark = glue_context.spark_session

    job = Job(glue_context)
    job.init(args["JOB_NAME"], args)

    # Use UTC for consistent timestamp conversion, independent of the runtime environment.
    spark.conf.set("spark.sql.session.timeZone", "UTC")

    region, table_bucket_arn = get_aws_context()
    configure_iceberg_catalog(spark, region, table_bucket_arn)

    events = read_source(spark)
    write_table(events)

    job.commit()


if __name__ == "__main__":
    main()
