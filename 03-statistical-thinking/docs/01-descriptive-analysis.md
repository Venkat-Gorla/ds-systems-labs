# Lab 03 Experiments

## Dataset

- Lab 03 uses a dedicated sample of the Online Retail dataset.
- Cancellations and transactions without `CustomerID` are excluded.
- Final analytical population: **19 customers**.

## Experiments

| Experiment         | Purpose                                   | Status |
| ------------------ | ----------------------------------------- | ------ |
| Customer metrics   | Establish customer-level behavior         | ✅     |
| Frequency grouping | Compare low- and high-frequency customers | ✅     |
| Mean vs median     | Understand typical customer behavior      | ✅     |
| Group variation    | Measure within-group spread               | ✅     |
| Validation         | Verify each analytical result             | ✅     |

## Results

| Metric                   | Low (1–2) | High (3+) |
| ------------------------ | --------: | --------: |
| Customers                |        10 |         9 |
| Mean transaction value   |     39.31 |     21.33 |
| Median transaction value |     17.20 |      0.00 |
| Standard deviation       |     56.87 |     47.59 |

## Key Learnings

- Customer-level metrics and group-level statistics answer different questions.
- Mean can be misleading; median gives a better view of typical behavior when values are uneven.
- Standard deviation reveals variation within a group.
- Analytical results depend on the defined population, transformations, and reliable validation.
