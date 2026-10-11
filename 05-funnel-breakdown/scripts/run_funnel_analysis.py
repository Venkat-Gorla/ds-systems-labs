"""
Run the complete funnel and calculate drop-off
uv run scripts/run_funnel_analysis.py funnel

Run an individual query
uv run scripts/run_funnel_analysis.py viewed_users
uv run scripts/run_funnel_analysis.py added_to_cart_users
uv run scripts/run_funnel_analysis.py purchased_users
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


def get_funnel_counts() -> dict[str, int]:
    stage_queries = [
        ("Viewed", "viewed_users"),
        ("Added to cart", "added_to_cart_users"),
        ("Purchased", "purchased_users"),
    ]

    stage_counts = {}

    with sqlite3.connect(DATABASE_PATH) as connection:
        for stage_name, query_name in stage_queries:
            sql = load_query(query_name)
            users = connection.execute(sql).fetchone()[0]
            stage_counts[stage_name] = users

    return stage_counts


def run_funnel_analysis() -> None:
    stage_counts = get_funnel_counts()

    print("Funnel results")

    previous_users = None
    for stage_name, users in stage_counts.items():
        print(f"{stage_name}: {users:,} users")

        if previous_users is not None:
            users_lost = previous_users - users
            dropoff = users_lost / previous_users * 100 if previous_users else 0

            print(f"  Lost: {users_lost:,} users ({dropoff:.2f}%)")

        previous_users = users


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(
            "Usage: uv run scripts/run_funnel_analysis.py <query_name|funnel>"
        )

    if sys.argv[1] == "funnel":
        run_funnel_analysis()
    else:
        run_query(sys.argv[1])
