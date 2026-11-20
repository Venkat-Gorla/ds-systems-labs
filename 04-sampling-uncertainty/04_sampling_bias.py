"""
Compare random and biased sampling.

uv run 04_sampling_bias.py
"""

import pandas as pd
import numpy as np
from sampling_core.sampling import draw_sample


def load_data():
    return pd.read_csv("data/retail_transactions.csv")


def get_biased_sample(population, sample_size, rng) -> pd.DataFrame:
    standard_population = population[
        population["customer_segment"] == "Standard"
    ]

    return draw_sample(standard_population, sample_size, rng)


def print_sample_compositions(
    samples: list[tuple[str, pd.DataFrame]],
) -> None:
    for name, sample in samples:
        print(f"\n{name}")
        print(f"Sample size: {len(sample)}")
        print(
            sample["customer_segment"]
            .value_counts(normalize=True)
            .mul(100)
            .round(2)
            .to_string()
        )


def calculate_sample_metrics(
    population_mean: float,
    sample: pd.DataFrame,
) -> dict[str, float]:
    sample_mean = sample["order_value"].mean()

    return {
        "sample_mean": sample_mean,
        "estimation_error": sample_mean - population_mean,
    }


def main():
    population = load_data()
    population_mean = population["order_value"].mean()

    sample_size = 5_000
    rng = np.random.default_rng(42)

    random_sample = draw_sample(population, sample_size, rng)
    biased_sample = get_biased_sample(population, sample_size, rng)

    random_metrics = calculate_sample_metrics(
        population_mean, random_sample
    )

    biased_metrics = calculate_sample_metrics(
        population_mean, biased_sample
    )

    print(f"Population size: {len(population)}")
    print_sample_compositions([
        ("Random sample", random_sample),
        ("Biased sample", biased_sample),
    ])


if __name__ == "__main__":
    main()
