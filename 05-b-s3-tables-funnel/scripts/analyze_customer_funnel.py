"""
Analyze customer funnel conversion and drop-off using Apache Spark and Iceberg.
"""

from pyspark.sql.window import Window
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
    """
    Read customer events from the Iceberg table.
    """
    return spark.table(TABLE_IDENTIFIER)


def get_time_ordered_user_item_events(events):
    """
    Order events chronologically for each visitor-item pair
    and add an event_order column with the sequence number.
    """
    window = (
        Window
        .partitionBy("visitorid", "itemid")
        .orderBy("timestamp")
    )

    return events.withColumn(
        "event_order",
        F.row_number().over(window)
    )


def contains_required_events(ordered_events, required_events):
    """
    Check whether an ordered event Spark Column expression contains the required
    event sequence.

    Returns a Spark Column expression evaluating to True or False
    for each row, rather than a Python boolean.
    """
    event_names = F.transform(
        ordered_events,
        lambda x: x["event"]
    )

    required_events_expr = F.array(
        *[F.lit(event) for event in required_events]
    )

    matched_count = F.aggregate(
        event_names,
        F.lit(0),
        lambda position, event: F.when(
            (position < len(required_events)) &
            (event == F.element_at(required_events_expr, position + 1)),
            position + 1
        ).otherwise(position)
    )

    return matched_count == len(required_events)


def get_qualifying_user_item_pairs(events, required_events):
    """
    Return a Spark DataFrame containing visitorid and itemid
    for pairs that satisfy the required event sequence.
    """
    event_sequences = (
        events
        .groupBy("visitorid", "itemid")
        .agg(
            F.sort_array(
                F.collect_list(
                    F.struct("event_order", "event")
                )
            ).alias("ordered_events")
        )
    )

    return (
        event_sequences
        .filter(
            contains_required_events(
                F.col("ordered_events"),
                required_events
            )
        )
        .select("visitorid", "itemid")
    )


def count_users_at_funnel_stage(events, required_events):
    """
    Count distinct visitors who satisfy the required event sequence
    for at least one item.
    """
    qualifying_pairs = get_qualifying_user_item_pairs(
        events,
        required_events
    )

    return (
        qualifying_pairs
        .select("visitorid")
        .distinct()
        .count()
    )


def get_funnel_counts(ordered_events):
    """
    Calculate distinct visitor counts at each funnel stage.
    """
    stages = [
        ("Viewed", ["view"]),
        ("Added to cart", ["view", "addtocart"]),
        ("Purchased", ["view", "addtocart", "transaction"]),
    ]

    stage_counts = {}

    for stage_name, required_events in stages:
        stage_counts[stage_name] = count_users_at_funnel_stage(
            ordered_events,
            required_events
        )

    return stage_counts


def run_funnel_analysis(stage_counts):
    """
    Print funnel stage counts and calculate user drop-off.
    """
    print("Funnel results")

    previous_users = None

    for stage_name, users in stage_counts.items():
        print(f"{stage_name}: {users:,} users")

        if previous_users is not None:
            users_lost = previous_users - users
            dropoff = (
                users_lost / previous_users * 100
                if previous_users else 0
            )

            print(f"  Lost: {users_lost:,} users ({dropoff:.2f}%)")

        previous_users = users


if __name__ == "__main__":
    spark, job = setup_spark(TABLE_BUCKET, CATALOG_NAME)

    events = read_events(spark)
    ordered_events = get_time_ordered_user_item_events(events)

    stage_counts = get_funnel_counts(ordered_events)
    run_funnel_analysis(stage_counts)

    job.commit()
