"""
Validate the funnel analysis sample.

uv run data/validate_funnel_sample.py
"""

import pandas as pd


if __name__ == "__main__":
    df = pd.read_csv("data/funnel_analysis_sample.csv")

    print("Unique users:", df["visitorid"].nunique())
    print("Event rows:", len(df))

    print("\nEvent counts:")
    print(df["event"].value_counts())

    print("\nUnique users per event type:")
    print(df.groupby("event")["visitorid"].nunique())
