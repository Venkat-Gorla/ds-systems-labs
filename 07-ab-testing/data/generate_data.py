"""

"""

import numpy as np


def generate_customer_ids(sample_size: int) -> np.ndarray:
    return np.array([
        f"C{i:05d}" for i in range(1, sample_size + 1)
    ])


def generate_experiment_groups(sample_size: int, rng) -> np.ndarray:
    groups = np.array(["control"] * (sample_size // 2) +
                      ["variant"] * (sample_size // 2))

    rng.shuffle(groups)

    return groups


def generate_order_values(
    experiment_groups: np.ndarray,
    control_conversion_rate: float,
    variant_conversion_rate: float,
    average_order_value: float,
    rng: np.random.Generator,
) -> np.ndarray:
    conversion_rates = np.where(
        experiment_groups == "control",
        control_conversion_rate,
        variant_conversion_rate,
    )

    random_values = rng.random(len(experiment_groups))
    conversions = random_values < conversion_rates

    return np.where(conversions, average_order_value, 0.0)
