import pandas as pd


def create_user_monthly_activity(events: pd.DataFrame) -> pd.DataFrame:
    """Return one row per user and activity month, including cohort month."""
    user_cohorts = (
        events.groupby("visitorid")["timestamp"]
        .min()
        .reset_index()
    )

    user_cohorts["cohort_month"] = pd.to_datetime(
        user_cohorts["timestamp"], unit="ms"
    ).dt.to_period("M").astype(str)

    user_monthly_activity = events[
        ["visitorid", "activity_month"]
    ].drop_duplicates()

    user_monthly_activity = user_monthly_activity.merge(
        user_cohorts[["visitorid", "cohort_month"]],
        on="visitorid",
        how="left",
    )

    return user_monthly_activity[
        ["visitorid", "cohort_month", "activity_month"]
    ].sort_values(
        ["visitorid", "activity_month"]
    ).reset_index(drop=True)
