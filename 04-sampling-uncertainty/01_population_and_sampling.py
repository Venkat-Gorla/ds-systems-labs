"""
uv run 01_population_and_sampling.py
"""

from pathlib import Path
import pandas as pd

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


def main() -> None:
    population = load_data()
    stats = calculate_population_stats(population)

    print(f"Population size: {stats['count']:,}")
    print(f"Population mean: {stats['mean']:.2f}")
    print(f"Population std:  {stats['std']:.2f}")


if __name__ == "__main__":
    main()
