"""
Analyze cohort retention using Apache Spark and Iceberg.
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
          .orderBy("cohort_month")
    )


def add_cohort_columns(df, cohorts):
    return (
        df.join(cohorts, on="visitorid", how="left")
          .withColumn(
              "activity_month",
              F.date_format("event_ts", "yyyy-MM")
        )
    )


def get_monthly_active_users_by_cohort(
    df,
    cohorts,
):
    events = add_cohort_columns(df, cohorts)

    cohort_activity = (
        events.groupBy("cohort_month", "activity_month")
        .agg(F.countDistinct("visitorid").alias("visitor_count"))
    )

    cohort_matrix = (
        cohort_activity
        .groupBy("cohort_month")
        .pivot("activity_month")
        .agg(F.first("visitor_count"))
        .fillna(0)
    )

    return cohort_matrix.orderBy("cohort_month")


# Display functions for testing
def display_cohort_sizes(cohort_sizes):
    print("\nCohort Sizes")
    print("-" * 30)

    cohort_sizes.show()


def display_monthly_active_users(monthly_active_users):
    print("\nMonthly Active Users by Cohort")
    print("-" * 30)

    monthly_active_users.show()


def run_cohort_analysis(df):
    cohorts = get_user_cohort_month(df)

    cohort_sizes = get_cohort_sizes(cohorts)
    display_cohort_sizes(cohort_sizes)

    monthly_active_users = get_monthly_active_users_by_cohort(df, cohorts)
    display_monthly_active_users(monthly_active_users)


if __name__ == "__main__":
    spark, job = setup_spark(TABLE_BUCKET, CATALOG_NAME)

    df = read_events(spark)
    run_cohort_analysis(df)

    job.commit()
