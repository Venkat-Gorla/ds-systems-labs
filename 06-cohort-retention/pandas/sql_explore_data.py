"""
uv run pandas/sql_explore_data.py
"""

from pathlib import Path
import sqlite3
from sql_analysis import get_user_cohort_month


PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "sql" / "cohort_retention.db"


def main() -> None:
    """Explore cohort assignments calculated using SQL."""
    with sqlite3.connect(DB_PATH) as connection:
        cohorts = get_user_cohort_month(connection)

    print("\nUser Cohort Sample (SQL)")
    print("-" * 30)
    print(cohorts.head())
    print(f"\nUsers assigned to cohorts: {len(cohorts):,}")


if __name__ == "__main__":
    main()
