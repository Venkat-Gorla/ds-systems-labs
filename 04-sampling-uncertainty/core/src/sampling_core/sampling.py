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
