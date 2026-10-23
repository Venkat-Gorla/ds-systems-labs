"""
uv run pandas/explore_data.py
"""

from pathlib import Path
import pandas as pd
from analysis import (
    get_user_cohort_month,
    get_cohort_sizes,
    get_monthly_active_users_by_cohort,
    get_retention_rates,
)
from presentation import (
    summarize_sample_data,
    display_user_cohort_sample,
    display_cohort_sizes,
    display_monthly_active_users,
)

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


def main():
    check_sample_data_exists()
    df = load_and_transform_data()

    summarize_sample_data(df)

    cohorts = get_user_cohort_month(df)
    display_user_cohort_sample(cohorts)

    cohort_sizes = get_cohort_sizes(cohorts)
    display_cohort_sizes(cohort_sizes)

    monthly_active_users = get_monthly_active_users_by_cohort(df, cohorts)
    display_monthly_active_users(monthly_active_users)

    retention_rates = get_retention_rates(monthly_active_users, cohort_sizes)

    print("\nRetention Rates (%):")
    print("-" * 30)
    print(retention_rates)


if __name__ == "__main__":
    main()
