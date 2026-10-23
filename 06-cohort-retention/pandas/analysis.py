import pandas as pd


def get_user_cohort_month(df: pd.DataFrame) -> pd.Series:
    """Return each user's cohort month based on their first observed activity."""
    first_activity = df.groupby("visitorid")["timestamp"].min()
    return first_activity.dt.to_period("M")


def get_cohort_sizes(cohorts: pd.Series) -> pd.Series:
    """Return the number of users assigned to each cohort month."""
    return cohorts.value_counts().sort_index()


def get_monthly_active_users_by_cohort(
    df: pd.DataFrame,
    cohorts: pd.Series,
) -> pd.DataFrame:
    """Count distinct active users by cohort month and activity month."""
    events = df.copy()
    events["cohort_month"] = events["visitorid"].map(cohorts)
    events["activity_month"] = events["timestamp"].dt.to_period("M")

    return (
        events.groupby(["cohort_month", "activity_month"])["visitorid"]
        .nunique()
        .unstack(fill_value=0)
    )


def get_retention_rates(
    monthly_active_users: pd.DataFrame,
    cohort_sizes: pd.Series,
) -> pd.DataFrame:
    """Calculate monthly retention percentages for each cohort."""
    retention_rates = monthly_active_users.div(cohort_sizes, axis=0).mul(100)

    for cohort_month in retention_rates.index:
        retention_rates.loc[
            cohort_month, retention_rates.columns < cohort_month
        ] = float("nan")

    return retention_rates
