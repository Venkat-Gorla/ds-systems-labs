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


def has_ordered_events(events, required_events):
    """
    Return visitor-item pairs containing the required ordered event sequence.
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
        .withColumn(
            "event_names",
            F.transform("ordered_events", lambda x: x["event"])
        )
    )

    required_event_array = F.array(
        *[F.lit(event) for event in required_events]
    )

    matched_count = F.aggregate(
        F.col("event_names"),
        F.lit(0),
        lambda position, event: F.when(
            (position < len(required_events)) &
            (event == F.element_at(required_event_array, position + 1)),
            position + 1
        ).otherwise(position)
    )

    return (
        event_sequences
        .filter(matched_count == len(required_events))
        .select("visitorid", "itemid")
    )
