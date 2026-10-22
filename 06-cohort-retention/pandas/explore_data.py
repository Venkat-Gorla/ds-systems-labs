"""
uv run pandas/explore_data.py
"""

from pathlib import Path
import pandas as pd
from analysis import get_user_cohort_month
from presentation import display_user_cohort_sample

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = (
    REPO_ROOT
    / "05-funnel-breakdown"
    / "data"
    / "funnel_analysis_sample.csv"
)


def check_sample_data_exists():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Sample CSV not found: {DATA_PATH}")

    print(f"CSV found: {DATA_PATH.name}")
    print(f"File size: {DATA_PATH.stat().st_size:,} bytes")


def load_and_transform_data():
    df = pd.read_csv(DATA_PATH)
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
    return df


def summarize_sample_data(df):
    print("\nSample Data Summary")
    print("-" * 30)
    print(f"{'Rows':<20} {len(df):>10,}")
    print(f"{'Unique users':<20} {df['visitorid'].nunique():>10,}")
    print(f"{'Start date':<20} {df['timestamp'].min():%Y-%m-%d}")
    print(f"{'End date':<20} {df['timestamp'].max():%Y-%m-%d}")


def main():
    check_sample_data_exists()
    df = load_and_transform_data()

    summarize_sample_data(df)

    cohorts = get_user_cohort_month(df)
    display_user_cohort_sample(cohorts)


if __name__ == "__main__":
    main()
