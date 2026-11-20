"""
Compare repeated sample means across different sample sizes.

uv run 03_sample_size.py
"""

import pandas as pd
import numpy as np
from sampling_core.sampling import generate_sample_means


def load_data():
    return pd.read_csv("data/retail_transactions.csv")


def calculate_estimation_metrics(
    population_mean: float,
    sample_means: np.ndarray,
) -> dict[str, float]:
    errors = sample_means - population_mean

    return {
        "mean_of_sample_means": np.mean(sample_means),
        "empirical_standard_error": np.std(sample_means, ddof=1),
        "mean_absolute_error": np.mean(np.abs(errors)),
        "maximum_absolute_error": np.max(np.abs(errors)),
    }


def print_estimation_metrics(
    sample_size: int,
    sample_count: int,
    metrics: dict[str, float],
) -> None:
    print(f"\nSample size: {sample_size}")
    print(f"Sample means generated: {sample_count}")
    print(f"Mean of sample means: {metrics['mean_of_sample_means']:.2f}")
    print(
        f"Empirical standard error: {metrics['empirical_standard_error']:.2f}")
    print(
        f"Mean absolute estimation error: {metrics['mean_absolute_error']:.2f}")
    print(
        f"Maximum absolute estimation error: {metrics['maximum_absolute_error']:.2f}")


def main():
    population = load_data()
    population_mean = population["order_value"].mean()

    rng = np.random.default_rng(42)

    sample_sizes = [30, 100, 500]
    repetitions = 1_000

    print(f"Population mean order value: {population_mean:.2f}")

    for sample_size in sample_sizes:
        sample_means = generate_sample_means(
            population,
            sample_size,
            repetitions,
            rng,
        )

        metrics = calculate_estimation_metrics(
            population_mean,
            sample_means,
        )

        print_estimation_metrics(sample_size, len(sample_means), metrics)


if __name__ == "__main__":
    main()
