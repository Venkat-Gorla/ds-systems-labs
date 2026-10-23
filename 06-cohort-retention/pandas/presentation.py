import pandas as pd


def summarize_sample_data(df):
    print("\nSample Data Summary")
    print("-" * 30)
    print(f"{'Rows':<20} {len(df):>10,}")
    print(f"{'Unique users':<20} {df['visitorid'].nunique():>10,}")
    print(f"{'Start date':<20} {df['timestamp'].min():%Y-%m-%d}")
    print(f"{'End date':<20} {df['timestamp'].max():%Y-%m-%d}")


def display_user_cohort_sample(cohorts):
    print("\nUser Cohort Sample")
    print("-" * 30)
    print(cohorts.head())
    print(f"Users assigned to cohorts: {len(cohorts):,}")


def display_cohort_sizes(cohort_sizes):
    print("\nCohort Sizes")
    print("-" * 30)
    print(cohort_sizes.to_string())


def display_monthly_active_users(monthly_active_users):
    """Display monthly active users by cohort and activity month."""
    print("\nMonthly Active Users by Cohort")
    print("-" * 30)
    print(monthly_active_users.to_string())


def display_retention_rates(retention_rates: pd.DataFrame) -> None:
    """Display monthly cohort retention rates to two decimal places."""
    print("\nRetention Rates (%)")
    print("-" * 30)
    print(retention_rates.to_string(float_format=lambda value: f"{value:.2f}"))
