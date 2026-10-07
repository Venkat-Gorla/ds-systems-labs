"""
uv run data/inspect_funnel.py
"""

import pandas as pd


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
    profile_user_event_combinations(df)
