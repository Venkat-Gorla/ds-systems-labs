"""
uv run pandas/sql_explore_data_derived.py
"""

from pathlib import Path
import pandas as pd
import sqlite3
from sql_analysis_derived import (
    get_user_cohort_month,
    get_cohort_sizes,
    get_monthly_active_users_by_cohort,
)
from analysis import (
    get_retention_rates,
)
from presentation import (
    display_cohort_sizes,
    display_monthly_active_users,
    display_retention_rates,
)


PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "sql" / "cohort_retention.db"


def display_user_cohort_sample(user_cohorts: pd.DataFrame) -> None:
    print("\nUser Cohort Sample (Derived Table)")
    print("-" * 30)
    print(user_cohorts.head())
    print(f"\nUsers assigned to cohorts: {len(user_cohorts):,}")


def main() -> None:
    """Analyze cohort retention using the derived SQL table."""
    with sqlite3.connect(DB_PATH) as connection:
        user_cohorts = get_user_cohort_month(connection)
        cohort_sizes = get_cohort_sizes(connection)
        monthly_active_users = get_monthly_active_users_by_cohort(connection)

    display_user_cohort_sample(user_cohorts)
    display_cohort_sizes(cohort_sizes)
    display_monthly_active_users(monthly_active_users)

    retention_rates = get_retention_rates(monthly_active_users, cohort_sizes)
    display_retention_rates(retention_rates)


if __name__ == "__main__":
    main()
