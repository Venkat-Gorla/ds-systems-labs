"""
uv run pandas/sql_explore_data.py
"""

from pathlib import Path
import pandas as pd
import sqlite3
from sql_analysis import (
    get_user_cohort_month,
    get_cohort_sizes,
    get_monthly_active_users_by_cohort,
)
from presentation import (
    display_cohort_sizes,
    display_monthly_active_users,
)


PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "sql" / "cohort_retention.db"


def display_user_cohort_sample(user_cohorts: pd.DataFrame) -> None:
    print("\nUser Cohort Sample (SQL)")
    print("-" * 30)
    print(user_cohorts.head())
    print(f"\nUsers assigned to cohorts: {len(user_cohorts):,}")


def main() -> None:
    """Explore cohort assignments calculated using SQL."""
    with sqlite3.connect(DB_PATH) as connection:
        user_cohorts = get_user_cohort_month(connection)
        cohort_sizes = get_cohort_sizes(connection)
        monthly_active_users = get_monthly_active_users_by_cohort(connection)

    display_user_cohort_sample(user_cohorts)
    display_cohort_sizes(cohort_sizes)
    display_monthly_active_users(monthly_active_users)


if __name__ == "__main__":
    main()
