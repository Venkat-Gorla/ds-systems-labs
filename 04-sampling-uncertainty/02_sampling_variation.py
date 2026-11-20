"""
uv run 02_sampling_variation.py
"""

from pathlib import Path
import pandas as pd
import numpy as np
from sampling_core.sampling import generate_sample_means
from reporting import (
    print_sampling_variation_results,
    plot_sampling_distribution,
)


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

    print_sampling_variation_results(
        len(sample_means),
        population_mean,
        stats,
        estimation_error,
    )

    output_path = Path("plots/02_sampling_variation.png")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plot_sampling_distribution(
        sample_means,
        population_mean,
        output_path,
    )
    print(f"\nHistogram saved: {output_path}")


if __name__ == "__main__":
    main()
