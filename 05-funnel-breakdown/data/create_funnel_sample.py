"""
Create a smaller user-level sample for funnel analysis.

uv run data/create_funnel_sample.py
"""

import pandas as pd
from funnel_analysis.create_sample import sample_user_events


if __name__ == "__main__":
    df = pd.read_csv("data/events.csv")

    sample = sample_user_events(df)

    output_path = "data/funnel_analysis_sample.csv"
    sample.to_csv(output_path, index=False)

    print("Unique users:", sample["visitorid"].nunique())
    print("Event rows:", len(sample))
    print("Saved to:", output_path)
