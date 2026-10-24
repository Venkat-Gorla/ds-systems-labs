"""
uv run sql/create_database.py
"""

from pathlib import Path
import pandas as pd
import sqlite3
from data_preparation import create_user_monthly_activity

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = (
    PROJECT_DIR.parent
    / "05-funnel-breakdown"
    / "data"
    / "funnel_analysis_sample.csv"
)
DB_PATH = PROJECT_DIR / "sql" / "cohort_retention.db"


def create_database() -> None:
    """Load the sample event data into a SQLite database."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Sample CSV not found: {DATA_PATH}")

    events = pd.read_csv(DATA_PATH)

    events["activity_month"] = pd.to_datetime(
        events["timestamp"], unit="ms"
    ).dt.strftime("%Y-%m")

    user_monthly_activity = create_user_monthly_activity(events)

    with sqlite3.connect(DB_PATH) as connection:
        events.to_sql("events", connection, if_exists="replace", index=False)

        user_monthly_activity.to_sql(
            "user_monthly_activity", connection, if_exists="replace", index=False
        )

    print(f"Database created: {DB_PATH.name}")
    print(f"Rows loaded: {len(events):,}")


if __name__ == "__main__":
    create_database()
