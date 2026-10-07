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


if __name__ == "__main__":
    df = pd.read_csv("data/events.csv")

    user_buckets = assign_user_event_buckets(df)

    print("User event buckets:")
    print(pd.Series(user_buckets).value_counts())
