"""
uv run data/inspect_events.py
"""

import pandas as pd


def inspect_events(df):
    """
    Inspect the events dataset and print basic information.
    """
    print("Rows:", len(df))
    print("\nColumns:")
    print(df.columns.tolist())

    print("\nEvent types:")
    print(df["event"].value_counts(dropna=False))

    print("\nUnique users:")
    print(df["visitorid"].nunique())

    print("\nMissing values:")
    print(df.isna().sum())

    print("\nTimestamp range:")
    print(df["timestamp"].min(), "→", df["timestamp"].max())


def inspect_event_fields(df):
    print("Missing transaction IDs by event:")
    print(
        df.groupby("event")["transactionid"]
        .apply(lambda x: x.isna().sum())
    )

    print("\nUnique visitors by event:")
    print(
        df.groupby("event")["visitorid"]
        .nunique()
    )


def inspect_user_event_sequence(df, sample_size=3):
    sample_visitors = df["visitorid"].drop_duplicates().sample(
        n=sample_size,
        random_state=42,
    )

    sample = (
        df[df["visitorid"].isin(sample_visitors)]
        .sort_values(["visitorid", "timestamp"])
    )

    print("\nSample user event sequences:")
    print(sample[["visitorid", "timestamp", "event", "itemid", "transactionid"]])


if __name__ == "__main__":
    df = pd.read_csv("data/events.csv")

    print("\n" + "-" * 80)
    inspect_events(df)

    print("\n" + "-" * 80)
    inspect_event_fields(df)

    print("\n" + "-" * 80)
    inspect_user_event_sequence(df, sample_size=3)
