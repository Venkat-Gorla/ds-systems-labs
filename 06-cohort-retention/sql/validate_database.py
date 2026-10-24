"""
uv run sql/validate_database.py
"""

from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).resolve().parent / "cohort_retention.db"


def validate_database() -> None:
    """Check the events table row count and schema."""
    with sqlite3.connect(DB_PATH) as connection:
        events_row_count = connection.execute(
            "SELECT COUNT(*) FROM events"
        ).fetchone()[0]

        events_columns = connection.execute(
            "PRAGMA table_info(events)"
        ).fetchall()

    print(f"Rows in events table: {events_row_count:,}")
    print("Columns:", [column[1] for column in events_columns])

    assert events_row_count == 18_845, "Unexpected row count"

    expected_columns = [
        "timestamp",
        "visitorid",
        "event",
        "itemid",
        "transactionid",
        "activity_month",
    ]
    actual_columns = [column[1] for column in events_columns]
    assert actual_columns == expected_columns, "Unexpected table schema"

    print("✓ Database validation passed.")


if __name__ == "__main__":
    validate_database()
