"""
uv run 02_sampling_variation.py
"""

import pandas as pd
import numpy as np
from sampling_core.sampling import generate_sample_means


def load_data():
    return pd.read_csv("data/retail_transactions.csv")


def calculate_sampling_variation_stats(sample_means):
    return {
        "mean": np.mean(sample_means),
        "std": np.std(sample_means, ddof=1),
        "min": np.min(sample_means),
        "max": np.max(sample_means),
    }


def calculate_mean_estimation_error(population_mean, sample_means_mean):
    return sample_means_mean - population_mean


def main():
    population = load_data()

    rng = np.random.default_rng(42)

    sample_means = generate_sample_means(
        population=population,
        sample_size=100,
        repetitions=1_000,
        rng=rng,
    )

    population_mean = population["order_value"].mean()
    stats = calculate_sampling_variation_stats(sample_means)

    estimation_error = calculate_mean_estimation_error(
        population_mean, stats["mean"]
    )

    print(f"Sample means generated: {len(sample_means)}")

    print(f"\nPopulation mean order value: {population_mean:.2f}")
    print(f"Mean of sample means:        {stats['mean']:.2f}")
    print(f"Empirical standard error:    {stats['std']:.2f}")
    print(f"Minimum sample mean:         {stats['min']:.2f}")
    print(f"Maximum sample mean:         {stats['max']:.2f}")
    print(f"Mean estimation error:       {estimation_error:.2f}")


if __name__ == "__main__":
    main()
