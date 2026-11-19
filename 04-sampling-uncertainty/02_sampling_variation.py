"""
uv run 02_sampling_variation.py
"""

import pandas as pd
import numpy as np
from sampling_core.sampling import generate_sample_means


def load_data():
    return pd.read_csv("data/retail_transactions.csv")


def main():
    population = load_data()

    rng = np.random.default_rng(42)

    sample_means = generate_sample_means(
        population=population,
        sample_size=100,
        repetitions=1_000,
        rng=rng,
    )

    print(f"Sample means generated: {len(sample_means)}")


if __name__ == "__main__":
    main()
