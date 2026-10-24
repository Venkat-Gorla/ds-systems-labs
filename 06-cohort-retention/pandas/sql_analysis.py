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


def get_cohort_sizes(connection: sqlite3.Connection) -> pd.Series:
    """Return the number of users assigned to each cohort month."""
    query = """
        SELECT
            cohort_month,
            COUNT(*) AS user_count
        FROM (
            SELECT
                visitorid,
                strftime(
                    '%Y-%m',
                    MIN(timestamp) / 1000.0,
                    'unixepoch'
                ) AS cohort_month
            FROM events
            GROUP BY visitorid
        )
        GROUP BY cohort_month
        ORDER BY cohort_month
    """

    result = pd.read_sql_query(query, connection)
    return result.set_index("cohort_month")["user_count"]


def get_monthly_active_users_by_cohort(
    connection: sqlite3.Connection,
) -> pd.DataFrame:
    """Count distinct active users by cohort month and activity month."""
    query = """
        WITH user_cohorts AS (
            SELECT
                visitorid,
                strftime(
                    '%Y-%m',
                    MIN(timestamp) / 1000.0,
                    'unixepoch'
                ) AS cohort_month
            FROM events
            GROUP BY visitorid
        ),
        user_activity AS (
            SELECT DISTINCT
                visitorid,
                strftime(
                    '%Y-%m',
                    timestamp / 1000.0,
                    'unixepoch'
                ) AS activity_month
            FROM events
        )
        SELECT
            uc.cohort_month,
            ua.activity_month,
            COUNT(DISTINCT ua.visitorid) AS active_users
        FROM user_cohorts AS uc
        JOIN user_activity AS ua
            ON uc.visitorid = ua.visitorid
        GROUP BY uc.cohort_month, ua.activity_month
        ORDER BY uc.cohort_month, ua.activity_month
    """

    result = pd.read_sql_query(query, connection)

    return result.pivot(
        index="cohort_month",
        columns="activity_month",
        values="active_users",
    ).fillna(0).astype(int)
