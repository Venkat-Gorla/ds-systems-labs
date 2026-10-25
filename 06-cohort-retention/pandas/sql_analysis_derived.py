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


def get_monthly_active_users_by_cohort(
    connection: sqlite3.Connection,
) -> pd.DataFrame:
    """Count active users by cohort month and activity month."""
    query = """
        SELECT
            cohort_month,
            activity_month,
            COUNT(*) AS active_users
        FROM user_monthly_activity
        GROUP BY cohort_month, activity_month
        ORDER BY cohort_month, activity_month
    """

    result = pd.read_sql_query(query, connection)

    return result.pivot(
        index="cohort_month",
        columns="activity_month",
        values="active_users",
    ).fillna(0).astype(int)
