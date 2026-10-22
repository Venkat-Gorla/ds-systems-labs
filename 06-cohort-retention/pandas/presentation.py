def display_user_cohort_sample(cohorts):
    print("\nUser Cohort Sample")
    print("-" * 30)
    print(cohorts.head())
    print(f"Users assigned to cohorts: {len(cohorts):,}")
