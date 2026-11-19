"""
uv run 01_population_and_sampling.py
"""

from pathlib import Path
import pandas as pd
import numpy as np
from sampling_core.sampling import draw_sample
from reporting import (
    print_sampling_comparison,
)

DATA_FILE = Path(__file__).parent / "data" / "retail_transactions.csv"


def load_data() -> pd.DataFrame:
    return pd.read_csv(DATA_FILE)


def calculate_population_stats(population: pd.DataFrame) -> dict:
    """Calculate reference statistics for the population."""
    order_values = population["order_value"]

    return {
        "count": len(population),
        "mean": order_values.mean(),
        "std": order_values.std(ddof=0),
        "segment_proportions": (
            population["customer_segment"].value_counts(
                normalize=True).to_dict()
        ),
    }


def calculate_sample_stats(sample: pd.DataFrame) -> dict:
    """Calculate statistics for a sample."""
    order_values = sample["order_value"]

    return {
        "count": len(sample),
        "mean": order_values.mean(),
        "std": order_values.std(),
        "segment_proportions": (
            sample["customer_segment"].value_counts(
                normalize=True).to_dict()
        ),
    }


def calculate_estimation_error(
    population_mean: float,
    sample_mean: float
) -> dict:
    """Calculate the difference between sample and population means."""
    error = sample_mean - population_mean

    return {
        "error": error,
        "absolute_error": abs(error),
        "relative_error_pct": abs(error) / population_mean * 100
    }


def main() -> None:
    population = load_data()
    population_stats = calculate_population_stats(population)

    rng = np.random.default_rng(42)
    sample = draw_sample(population, 100, rng)
    sample_stats = calculate_sample_stats(sample)

    error_stats = calculate_estimation_error(
        population_stats["mean"],
        sample_stats["mean"]
    )

    print_sampling_comparison(population_stats, sample_stats, error_stats)


if __name__ == "__main__":
    main()
