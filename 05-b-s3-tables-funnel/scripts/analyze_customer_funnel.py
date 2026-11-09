from pyspark.sql.window import Window
from pyspark.sql import functions as F


def read_events(spark):
    """
    Read customer events from the Iceberg table.
    """
    return spark.table(
        "s3tables.funnel_analysis.customer_events"
    )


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
    Returns a Spark DataFrame containing visitorid and itemid for pairs 
    that satisfy the required event sequence.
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

    event_names = F.transform(
        F.col("ordered_events"),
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

    return (
        event_sequences
        .filter(matched_count == len(required_events))
        .select("visitorid", "itemid")
    )
