"""
uv run data/inspect_events.py
"""

import pandas as pd

SAMPLE_SIZE = 3


def profile_event_dataset(df):
    """
    Profile the events dataset and print basic structural information.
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


def profile_events_by_type(df):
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


def inspect_user_event_sequence(df, min_events=5):
    event_counts = df.groupby("visitorid").size()

    eligible_visitors = event_counts[event_counts >= min_events].index

    sample_visitors = pd.Series(eligible_visitors).sample(
        n=SAMPLE_SIZE,
        random_state=42,
    )

    sample = (
        df[df["visitorid"].isin(sample_visitors)]
        .sort_values(["visitorid", "timestamp"])
        .copy()
    )

    sample["event_time"] = pd.to_datetime(
        sample["timestamp"],
        unit="ms",
    ).dt.floor("s")

    print("Sample user event sequences:")
    print(
        sample[
            [
                "visitorid",
                "event_time",
                "event",
                "itemid",
                "transactionid",
            ]
        ].to_string(index=False)
    )


def inspect_event_time_gaps(df):
    events = df.sort_values(["visitorid", "timestamp"]).copy()

    events["time_gap_seconds"] = (
        events.groupby("visitorid")["timestamp"]
        .diff()
        .div(1000)
    )

    print("Event time gaps (seconds):")
    print(events["time_gap_seconds"].describe())


def profile_user_event_combinations(df):
    """
    Profile which event type combinations each visitor experienced.
    """
    user_event_combinations = (
        df.groupby("visitorid")["event"]
        .agg(lambda events: " + ".join(sorted(events.unique())))
        .value_counts()
    )

    print("User event combinations:")
    print(user_event_combinations)


if __name__ == "__main__":
    df = pd.read_csv("data/events.csv")

    print("\n" + "-" * 80)
    profile_event_dataset(df)

    print("\n" + "-" * 80)
    profile_events_by_type(df)

    print("\n" + "-" * 80)
    inspect_user_event_sequence(df)

    print("\n" + "-" * 80)
    inspect_event_time_gaps(df)

    print("\n" + "-" * 80)
    profile_user_event_combinations(df)
