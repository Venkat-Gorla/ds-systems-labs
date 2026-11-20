# Sampling Bias

## Objective

Demonstrate how biased sample selection can produce misleading estimates, even when the sample size is large.

## Results

**Population mean order value: 793.61**

| Metric                      | Random sample | Biased sample |
| --------------------------- | ------------: | ------------: |
| **Sample size**             |         5,000 |         5,000 |
| **Standard segment**        |        79.92% |       100.00% |
| **Premium segment**         |        20.08% |         0.00% |
| **Sample mean order value** |        797.16 |        560.54 |
| **Estimation error**        |         +3.55 |       -233.08 |

## Key Finding

Excluding Premium transactions systematically underestimates the population mean, demonstrating that a large sample size cannot compensate for biased sample selection.
