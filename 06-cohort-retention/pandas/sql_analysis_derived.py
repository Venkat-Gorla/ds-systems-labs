import sqlite3
import pandas as pd


def get_user_cohort_month(
    connection: sqlite3.Connection,
) -> pd.DataFrame:
    """Return each user's cohort month from the derived table."""
    query = """
        SELECT DISTINCT
            visitorid,
            cohort_month
        FROM user_monthly_activity
        ORDER BY visitorid
    """

    return pd.read_sql_query(query, connection)
