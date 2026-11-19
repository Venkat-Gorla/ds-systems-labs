# 01 — Population and Sampling

## Results

| Metric                     | Population | Sample |
| -------------------------- | ---------: | -----: |
| **Number of transactions** |    100,000 |    100 |
| **Mean order value**       |     793.61 | 736.52 |
| **Standard deviation**     |     666.24 | 612.58 |
| **Standard segment**       |     80.08% | 86.00% |
| **Premium segment**        |     19.92% | 14.00% |

| Estimation error metric | Result |
| ----------------------- | -----: |
| **Signed error**        | -57.09 |
| **Absolute error**      |  57.09 |
| **Relative error**      |  7.19% |

## Insights

- The sample mean is 7.19% below the population mean. A single random sample does not necessarily represent the population exactly.
- Premium transactions are under-represented in the sample (14% versus 19.92%). This composition difference may contribute to the lower sample mean.
- Sample standard deviation is lower than population standard deviation, illustrating that sample estimates of population characteristics can differ.
- These results describe one sample only; repeated sampling is needed to understand the extent of sampling variation.
