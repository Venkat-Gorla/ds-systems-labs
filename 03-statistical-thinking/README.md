# Statistical Thinking

## Problem

This lab explores how statistical methods can help determine whether an observed difference between groups is meaningful or could be explained by random variation.

## Goal

Evaluate differences between groups using statistical evidence and quantify uncertainty around the results.

> Detailed experiment results and metrics are tracked in `docs/`

## Analytical Questions

Customers are grouped by transaction frequency:

- **Low:** 1–2 transactions
- **High:** 3+ transactions

The primary metric is **customer-level AverageTransactionValue**.

| Perspective      | Question                                                 | Metric / Method                    |
| ---------------- | -------------------------------------------------------- | ---------------------------------- |
| Difference       | How large is the observed difference?                    | Difference in group means          |
| Uncertainty      | How much could the estimate vary?                        | 95% confidence interval            |
| Evidence         | Is there sufficient evidence of a population difference? | Welch's two-sample hypothesis test |
| Practical impact | How large is the difference relative to variation?       | Cohen's d / effect size            |

## Success Criteria

| Check                                    | Status |
| ---------------------------------------- | :----: |
| Group comparison completed               |   ✅   |
| Statistical uncertainty quantified       |   ✅   |
| Statistical evidence evaluated           |   ✅   |
| Results interpreted for practical impact |   ✅   |
