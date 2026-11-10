# Cohort Retention

## Approaches Implemented

1. **Pandas analysis** — Calculate user cohorts, cohort sizes, monthly active users, and retention rates using pandas.
2. **SQL on the events table** — Derive cohort assignments and monthly activity directly from the raw events table.
3. **SQL on a derived table** — Precompute user-month activity and cohort assignments in `user_monthly_activity`, simplifying the retention analysis queries.

## Results

All three approaches produced identical cohort sizes, monthly active-user counts, and retention rates on the sample dataset.

The outputs are preserved in `explore_data.txt` and `sql_explore_data.txt` for reference. The derived-table output was also verified against the original SQL results.

## Data Integrity and Testing

- Unit tests cover the core pandas cohort analysis and retention calculations.
- Database validation checks table schemas, the composite primary key, and cohort-month consistency.
- The derived table enforces one row per user per activity month.

## Key Learning

The derived table separates data preparation from analysis. By storing each user's activity month and cohort month, it reduces repeated calculations and simplifies the SQL required for cohort retention analysis.
