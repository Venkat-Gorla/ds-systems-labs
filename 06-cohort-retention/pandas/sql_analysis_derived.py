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


def get_cohort_sizes(connection: sqlite3.Connection) -> pd.Series:
    """Return the number of users assigned to each cohort month."""
    query = """
        SELECT
            cohort_month,
            COUNT(DISTINCT visitorid) AS user_count
        FROM user_monthly_activity
        GROUP BY cohort_month
        ORDER BY cohort_month
    """

    result = pd.read_sql_query(query, connection)
    return result.set_index("cohort_month")["user_count"]
