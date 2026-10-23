import sqlite3
import pandas as pd


def get_user_cohort_month(
    connection: sqlite3.Connection,
) -> pd.DataFrame:
    """Return each user's cohort month based on first observed activity."""
    query = """
        SELECT
            visitorid,
            strftime(
                '%Y-%m',
                MIN(timestamp) / 1000.0,
                'unixepoch'
            ) AS cohort_month
        FROM events
        GROUP BY visitorid
        ORDER BY visitorid
    """

    return pd.read_sql_query(query, connection)
