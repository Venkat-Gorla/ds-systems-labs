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


def calculate_sample_metrics(
    population_mean: float,
    sample: pd.DataFrame,
) -> dict[str, float]:
    sample_mean = sample["order_value"].mean()

    return {
        "sample_mean": sample_mean,
        "estimation_error": sample_mean - population_mean,
    }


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


def print_sample_metrics(
    random_metrics: dict[str, float],
    biased_metrics: dict[str, float],
) -> None:
    print("\nEstimation results")
    print(f"{'Metric':<30} {'Random sample':>16} {'Biased sample':>16}")
    print(
        f"{'Sample mean':<30} "
        f"{random_metrics['sample_mean']:>16.2f} "
        f"{biased_metrics['sample_mean']:>16.2f}"
    )
    print(
        f"{'Estimation error':<30} "
        f"{random_metrics['estimation_error']:>16.2f} "
        f"{biased_metrics['estimation_error']:>16.2f}"
    )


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
    print(f"Population mean order value: {population_mean:.2f}")
    print_sample_compositions([
        ("Random sample", random_sample),
        ("Biased sample", biased_sample),
    ])

    print_sample_metrics(random_metrics, biased_metrics)


if __name__ == "__main__":
    main()
