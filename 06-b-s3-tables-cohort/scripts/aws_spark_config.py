import sys
import boto3
from awsglue.utils import getResolvedOptions
from pyspark import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job


def get_aws_context(table_bucket):
    session = boto3.session.Session()
    region = session.region_name

    if not region:
        raise RuntimeError(
            "AWS region was not available from the Glue runtime."
        )

    account_id = session.client(
        "sts", region_name=region
    ).get_caller_identity()["Account"]

    table_bucket_arn = (
        f"arn:aws:s3tables:{region}:{account_id}:bucket/{table_bucket}"
    )

    return region, table_bucket_arn


# Configure Spark to access Amazon S3 Tables through the Iceberg REST catalog.
def configure_iceberg_catalog(spark, region, table_bucket_arn, catalog_name):
    catalog_prefix = f"spark.sql.catalog.{catalog_name}"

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


def setup_spark(table_bucket, catalog_name):
    args = getResolvedOptions(sys.argv, ["JOB_NAME"])

    spark_context = SparkContext.getOrCreate()
    glue_context = GlueContext(spark_context)
    spark = glue_context.spark_session

    job = Job(glue_context)
    job.init(args["JOB_NAME"], args)

    # Use UTC for consistent timestamp conversion, independent of the runtime environment.
    spark.conf.set("spark.sql.session.timeZone", "UTC")

    region, table_bucket_arn = get_aws_context(table_bucket)
    configure_iceberg_catalog(
        spark, region, table_bucket_arn, catalog_name
    )

    return spark, job
