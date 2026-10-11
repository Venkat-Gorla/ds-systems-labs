"""
Run a named funnel analysis query.

uv run scripts/run_funnel_analysis.py viewed_users
uv run scripts/run_funnel_analysis.py added_to_cart_users
"""

import sqlite3
import sys
from pathlib import Path

DATABASE_PATH = Path("data/funnel_analysis.db")
SQL_PATH = Path("sql/analyze_funnel.sql")


def load_query(query_name: str) -> str:
    sql_text = SQL_PATH.read_text(encoding="utf-8")
    queries = sql_text.split("-- query:")

    for query in queries:
        lines = query.strip().splitlines()
        if lines and lines[0].strip() == query_name:
            return "\n".join(lines[1:]).strip()

    raise ValueError(f"Query not found: {query_name}")


def run_query(query_name: str) -> None:
    sql = load_query(query_name)

    with sqlite3.connect(DATABASE_PATH) as connection:
        cursor = connection.execute(sql)
        column_names = [column[0] for column in cursor.description]
        rows = cursor.fetchall()

    print(f"Query: {query_name}")
    print(" | ".join(column_names))

    for row in rows:
        print(" | ".join(str(value) for value in row))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(
            "Usage: uv run scripts/run_funnel_analysis.py <query_name>"
        )

    run_query(sys.argv[1])
