"""
uv run data/analyze_funnel_journeys.py
"""

import pandas as pd
from funnel_analysis.create_sample import count_ordered_funnels_per_user


def print_journey_concentration_summary(
    funnel_counts: pd.Series,
) -> None:
    """
    Print a summary of how qualifying journeys are distributed across users.
    """
    print("Journey concentration:")
    print("Users with 1 journey:", (funnel_counts == 1).sum())
    print("Users with 2+ journeys:", (funnel_counts >= 2).sum())
    print("Users with 10+ journeys:", (funnel_counts >= 10).sum())
    print("Users with 100+ journeys:", (funnel_counts >= 100).sum())
    print("Total qualifying user-item journeys:", funnel_counts.sum())


if __name__ == "__main__":
    df = pd.read_csv("data/ordered_funnel_user_events.csv")

    user_funnel_counts = count_ordered_funnels_per_user(df)
    funnel_counts = pd.Series(user_funnel_counts, name="journey_count")

    print("Users with valid funnel journeys:", len(funnel_counts))

    print("\n" + "-" * 80)
    print("Journey count summary:")
    print(funnel_counts.describe())

    # Frequency distribution
    print("\n" + "-" * 80)
    print("Users by number of qualifying journeys:")
    print(funnel_counts.value_counts().sort_index())

    print("\n" + "-" * 80)
    print_journey_concentration_summary(funnel_counts)
