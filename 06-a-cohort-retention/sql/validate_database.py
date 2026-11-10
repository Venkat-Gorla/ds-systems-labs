"""
uv run sql/validate_database.py
"""

from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).resolve().parent / "cohort_retention.db"


def validate_events_columns(events_column_names: list[str]) -> None:
    expected_columns = [
        "timestamp",
        "visitorid",
        "event",
        "itemid",
        "transactionid",
        "activity_month",
    ]
    assert events_column_names == expected_columns, "Unexpected events table schema"
    print("Events table columns validation passed.")


def get_user_monthly_activity_info(
    connection: sqlite3.Connection,
) -> tuple[int, list[tuple], int]:
    """Return the row count, schema, and cohort mismatch count."""
    user_activity_row_count = connection.execute(
        "SELECT COUNT(*) FROM user_monthly_activity"
    ).fetchone()[0]

    user_activity_columns = connection.execute(
        "PRAGMA table_info(user_monthly_activity)"
    ).fetchall()

    cohort_mismatch_count = connection.execute(
        """
        SELECT COUNT(*)
        FROM (
            SELECT visitorid
            FROM user_monthly_activity
            GROUP BY visitorid
            HAVING MIN(activity_month) != MIN(cohort_month)
                OR MIN(cohort_month) != MAX(cohort_month)
        )
        """
    ).fetchone()[0]

    return (
        user_activity_row_count,
        user_activity_columns,
        cohort_mismatch_count,
    )


def validate_user_monthly_activity_columns(
    column_names: list[str],
) -> None:
    """Validate the derived table's column names and order."""
    expected_columns = [
        "visitorid",
        "activity_month",
        "cohort_month",
    ]
    assert column_names == expected_columns, (
        "Unexpected user_monthly_activity table schema"
    )
    print("User monthly activity columns validation passed.")


def validate_user_monthly_activity_primary_key(
    user_activity_columns: list[tuple],
) -> None:
    """Validate the composite primary key of the derived table."""
    primary_key = {
        column[1]: column[5]
        for column in user_activity_columns
        if column[5] > 0
    }

    expected_primary_key = {
        "visitorid": 1,
        "activity_month": 2,
    }

    assert primary_key == expected_primary_key, (
        "Unexpected user_monthly_activity primary key"
    )
    print("User monthly activity primary key validation passed.")


def validate_database() -> None:
    with sqlite3.connect(DB_PATH) as connection:
        events_row_count = connection.execute(
            "SELECT COUNT(*) FROM events"
        ).fetchone()[0]

        events_columns = connection.execute(
            "PRAGMA table_info(events)"
        ).fetchall()

        events_column_names = [column[1] for column in events_columns]

        (
            user_activity_row_count,
            user_activity_columns,
            cohort_mismatch_count,
        ) = get_user_monthly_activity_info(connection)

        user_activity_column_names = [
            column[1] for column in user_activity_columns
        ]

    print(f"Rows in events table: {events_row_count:,}")
    print("Columns:", events_column_names)

    print(
        f"\nRows in user_monthly_activity table: "
        f"{user_activity_row_count:,}"
    )
    print(
        "User monthly activity columns:",
        user_activity_column_names,
    )

    assert events_row_count == 18_845, "Unexpected events row count"

    print()
    validate_events_columns(events_column_names)

    print()
    validate_user_monthly_activity_columns(user_activity_column_names)
    validate_user_monthly_activity_primary_key(user_activity_columns)

    assert cohort_mismatch_count == 0, (
        f"Found {cohort_mismatch_count} users with inconsistent cohort months"
    )
    print("User cohort consistency validation passed.")

    print("\n✓ Database validation passed.")


if __name__ == "__main__":
    validate_database()
