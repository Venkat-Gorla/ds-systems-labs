"""
Inspect the SQLite events table schema.

uv run python scripts/inspect_schema.py
"""

import sqlite3
from pathlib import Path

DATABASE_PATH = Path("data/funnel_analysis.db")


def inspect_schema() -> None:
    with sqlite3.connect(DATABASE_PATH) as connection:
        columns = connection.execute(
            "PRAGMA table_info(events)"
        ).fetchall()

    for column in columns:
        print(column)


if __name__ == "__main__":
    inspect_schema()
