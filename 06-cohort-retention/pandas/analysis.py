def get_user_cohort_month(df):
    first_activity = df.groupby("visitorid")["timestamp"].min()
    return first_activity.dt.to_period("M")
