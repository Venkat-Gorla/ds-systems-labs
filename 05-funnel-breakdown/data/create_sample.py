"""
uv run data/create_sample.py
"""

import pandas as pd

EVENT_COMBINATION_BUCKETS = {
    "view_only": {"view"},
    "view_addtocart": {"view", "addtocart"},
    "view_addtocart_transaction": {"view", "addtocart", "transaction"},
    "view_transaction": {"view", "transaction"},
    "addtocart_only": {"addtocart"},
    "addtocart_transaction": {"addtocart", "transaction"},
    "transaction_only": {"transaction"},
}


def assign_user_event_buckets(df):
    """
    Assign each visitor to an event-combination bucket.
    """
    user_events = (
        df.groupby("visitorid")["event"]
        .agg(lambda events: set(events.unique()))
    )

    user_buckets = {}

    for visitorid, events in user_events.items():
        for bucket_name, bucket_events in EVENT_COMBINATION_BUCKETS.items():
            if events == bucket_events:
                user_buckets[visitorid] = bucket_name
                break

    return user_buckets


def profile_bucket_event_counts(df, user_buckets):
    """
    Profile event counts per user within each event-combination bucket.
    """
    event_counts = df.groupby("visitorid").size()

    bucket_event_counts = pd.DataFrame(
        {
            "bucket": pd.Series(user_buckets),
            "event_count": event_counts,
        }
    )

    summary = (
        bucket_event_counts
        .groupby("bucket")["event_count"]
        .agg(["count", "median", "mean", "min", "max"])
        .sort_values("median")
    )

    print("Events per user by bucket:")
    print(summary)


def has_ordered_funnel(time_ordered_user_item_events):
    """
    Check whether time-ordered events for one user-item pair contain
    view → addtocart → transaction.
    """
    required_events = ["view", "addtocart", "transaction"]

    position = 0

    for event in time_ordered_user_item_events:
        if event == required_events[position]:
            position += 1

            if position == len(required_events):
                return True

    return False


# if __name__ == "__main__":
#     df = pd.read_csv("data/events.csv")

#     user_buckets = assign_user_event_buckets(df)

#     print("User event buckets:")
#     print(pd.Series(user_buckets).value_counts())

#     print("\n" + "-" * 80)
#     profile_bucket_event_counts(df, user_buckets)

if __name__ == "__main__":
    test_sequences = [
        ["view", "view", "addtocart", "transaction"],
        ["view", "addtocart", "view", "transaction"],
        ["transaction", "view", "addtocart"],
        ["view", "transaction", "addtocart"],
        ["view", "addtocart"],
    ]

    print("Ordered funnel tests:")

    for sequence in test_sequences:
        print(
            sequence,
            "→",
            has_ordered_funnel(sequence),
        )
