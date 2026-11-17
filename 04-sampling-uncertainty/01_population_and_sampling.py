"""
uv run 01_population_and_sampling.py
"""

from pathlib import Path
import pandas as pd
import numpy as np
from sampling_core.sampling import draw_sample

DATA_FILE = Path(__file__).parent / "data" / "retail_transactions.csv"


def load_data() -> pd.DataFrame:
    return pd.read_csv(DATA_FILE)


def calculate_population_stats(population: pd.DataFrame) -> dict:
    """Calculate reference statistics for the population."""
    order_values = population["order_value"]

    return {
        "count": len(population),
        "mean": order_values.mean(),
        "std": order_values.std(ddof=0)
    }


def calculate_sample_stats(sample: pd.DataFrame) -> dict:
    """Calculate statistics for a sample."""
    order_values = sample["order_value"]

    return {
        "count": len(sample),
        "mean": order_values.mean(),
        "std": order_values.std()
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

    print(f"Population mean order value: {population_stats['mean']:.2f}")
    print(f"Sample size:                 {sample_stats['count']:,}")
    print(f"Sample mean order value:     {sample_stats['mean']:.2f}")

    error_stats = calculate_estimation_error(
        population_stats["mean"],
        sample_stats["mean"]
    )

    print(f"Estimation error:           {error_stats['error']:.2f}")
    print(f"Absolute estimation error:  {error_stats['absolute_error']:.2f}")
    print(
        f"Relative estimation error:  {error_stats['relative_error_pct']:.2f}%")


if __name__ == "__main__":
    main()
