import pandas as pd


def get_user_cohort_month(df: pd.DataFrame) -> pd.Series:
    """Return each user's cohort month based on their first observed activity."""
    first_activity = df.groupby("visitorid")["timestamp"].min()
    return first_activity.dt.to_period("M")
