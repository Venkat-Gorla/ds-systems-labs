# Lab 03 Statistical Inference

## Question

Do Low- and High-frequency customers differ in average transaction value?

## Setup

Low = 1–2 transactions

High = 3+ transactions

Metric = customer-level AverageTransactionValue

## Analysis

| Analysis            | Purpose                        | Status |
| ------------------- | ------------------------------ | :----: |
| Mean difference     | Quantify observed difference   |   ✅   |
| Confidence interval | Quantify uncertainty           |   ✅   |
| Hypothesis test     | Evaluate statistical evidence  |   ✅   |
| Effect size         | Measure standardized magnitude |   ✅   |

## Results

| Metric                   |            Result |
| ------------------------ | ----------------: |
| Observed mean difference |             17.97 |
| 95% confidence interval  |   -32.64 to 68.59 |
| p-value                  |            0.4639 |
| Decision                 | Fail to reject H₀ |
| Cohen's d                |              0.34 |

## Interpretation

- The Low-frequency group has a higher observed mean transaction value by 17.97.
- The confidence interval is wide and includes zero, indicating substantial uncertainty around the observed difference.
- The hypothesis test does not provide sufficient evidence of a population difference.
- Cohen's d of 0.34 indicates a modest standardized difference.

## Key Learnings

- A sample difference does not necessarily represent a population difference.
- A p-value measures how unusual the observed result would be if the null hypothesis were true; it does not prove the null hypothesis.
- Statistical conclusions depend on the population definition, sample size, variation, and analytical assumptions.
