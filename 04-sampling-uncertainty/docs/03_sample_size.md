# Sample Size and Estimation Precision

## Objective

Evaluate how increasing sample size affects the precision of estimates of the population mean.

## Results

**Population mean order value: 793.61**

| Metric                                | Sample size 30 | Sample size 100 | Sample size 500 |
| ------------------------------------- | -------------- | --------------- | --------------- |
| **Mean of sample means**              | 790.46         | 794.09          | 792.57          |
| **Empirical standard error**          | 116.76         | 63.99           | 28.80           |
| **Mean absolute estimation error**    | 91.66          | 50.71           | 22.80           |
| **Maximum absolute estimation error** | 408.41         | 237.77          | 93.42           |

Each sample size was evaluated using 1,000 repeated random samples.

## Insights

- The mean of sample means remains close to the population mean across all three sample sizes, consistent with unbiased random sampling.
- Larger sample sizes produce more precise estimates, reducing both the variability of sample means and their typical estimation error.
