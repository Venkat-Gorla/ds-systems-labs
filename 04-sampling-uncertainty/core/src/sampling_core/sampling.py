import numpy as np
import pandas as pd


def draw_sample(
    population: pd.DataFrame,
    sample_size: int,
    rng: np.random.Generator
) -> pd.DataFrame:
    """Draw a random sample without replacement."""
    if sample_size <= 0:
        raise ValueError("Sample size must be positive.")

    if sample_size > len(population):
        raise ValueError("Sample size cannot exceed population size.")

    indices = rng.choice(
        len(population),
        size=sample_size,
        replace=False
    )

    return population.iloc[indices].copy()


def generate_sample_means(
    population: pd.DataFrame,
    sample_size: int,
    repetitions: int,
    rng: np.random.Generator,
) -> np.ndarray:
    """Generate sample means from repeated random sampling."""
    sample_means = []

    for _ in range(repetitions):
        sample = draw_sample(population, sample_size, rng)
        sample_means.append(sample["order_value"].mean())

    return np.array(sample_means)
