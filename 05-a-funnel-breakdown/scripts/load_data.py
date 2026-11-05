
"""
Load the funnel analysis sample into a persistent SQLite database.

uv run python scripts/load_data.py
"""

from pathlib import Path
import pandas as pd
import sqlite3


DATA_PATH = Path("data/funnel_analysis_sample.csv")
DATABASE_PATH = Path("data/funnel_analysis.db")
TABLE_NAME = "events"


def load_data() -> None:
    events = pd.read_csv(DATA_PATH)

    with sqlite3.connect(DATABASE_PATH) as connection:
        events.to_sql(
            TABLE_NAME,
            connection,
            if_exists="replace",
            index=False,
        )

    print(f"Loaded {len(events)} event records into {DATABASE_PATH}")


if __name__ == "__main__":
    load_data()
