"""
Compare repeated sample means across different sample sizes.

uv run 03_sample_size.py
"""

import pandas as pd
import numpy as np
from sampling_core.sampling import generate_sample_means


def load_data():
    return pd.read_csv("data/retail_transactions.csv")


def main():
    population = load_data()

    rng = np.random.default_rng(42)

    sample_sizes = [30, 100, 500]
    repetitions = 1_000

    for sample_size in sample_sizes:
        sample_means = generate_sample_means(
            population,
            sample_size,
            repetitions,
            rng,
        )

        print(
            f"Sample size: {sample_size:>3} | "
            f"Sample means generated: {len(sample_means)}"
        )


if __name__ == "__main__":
    main()
