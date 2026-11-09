# SQL Funnel Validation

Validated SQL funnel counts against an independent Python implementation using `data/funnel_analysis_sample.csv`.

**Funnel counts (distinct users)**

| Funnel stage  |   SQL | Python | Result |
| ------------- | ----: | -----: | ------ |
| Viewed        | 9,980 |  9,980 | Match  |
| Added to cart |   221 |    221 | Match  |
| Purchased     |    69 |     69 | Match  |

All three stages match.

**Note:** Events are ordered by timestamp. The dataset does not reliably establish event order when timestamps are identical. Results are based on the 10,000-user sample, not the full dataset.

**Re-run validation:**

```bash
uv run scripts/run_funnel_analysis.py validate
```
