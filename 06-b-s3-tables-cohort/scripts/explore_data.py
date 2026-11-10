"""
"""

from pyspark.sql import functions as F
from aws_spark_config import (
    setup_spark,
)

TABLE_BUCKET = "ds-systems-funnel-tables-vg"
CATALOG_NAME = "s3tables"
NAMESPACE = "funnel_analysis"
TABLE_NAME = "customer_events"
TABLE_IDENTIFIER = f"{CATALOG_NAME}.{NAMESPACE}.{TABLE_NAME}"


def read_events(spark):
    return spark.table(TABLE_IDENTIFIER)


def get_user_cohort_month(df):
    first_activity = (
        df.groupBy("visitorid")
          .agg(F.min("event_ts").alias("first_activity"))
    )

    return (
        first_activity
        .withColumn(
            "cohort_month",
            F.date_format("first_activity", "yyyy-MM")
        )
        .drop("first_activity")
    )


def get_cohort_sizes(df):
    return (
        df.groupBy("cohort_month")
          .agg(F.count("visitorid").alias("visitor_count"))
    )


# Display functions for testing
def display_user_cohort_sample(cohorts):
    print("\nUser Cohort Sample")
    print("-" * 30)

    cohorts.show(5)


def display_cohort_sizes(cohort_sizes):
    print("\nCohort Sizes")
    print("-" * 30)

    cohort_sizes.show()


def run_cohort_analysis(df):
    cohorts = get_user_cohort_month(df)
    display_user_cohort_sample(cohorts)

    cohort_sizes = get_cohort_sizes(cohorts)
    display_cohort_sizes(cohort_sizes)


if __name__ == "__main__":
    spark, job = setup_spark(TABLE_BUCKET, CATALOG_NAME)

    df = read_events(spark)
    run_cohort_analysis(df)

    job.commit()
