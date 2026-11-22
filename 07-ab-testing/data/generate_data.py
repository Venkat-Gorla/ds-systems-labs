"""
uv run data/generate_data.py
"""

from pathlib import Path
import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).parent
OUTPUT_FILE = DATA_DIR / "checkout_experiment.csv"

SAMPLE_SIZE = 20_000
CONTROL_CONVERSION_RATE = 0.05
VARIANT_CONVERSION_RATE = 0.06
AVERAGE_ORDER_VALUE = 1000

SEED = 42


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


def generate_experiment_data(
    sample_size,
    control_conversion_rate,
    variant_conversion_rate,
    average_order_value,
    rng,
) -> pd.DataFrame:
    customer_ids = generate_customer_ids(sample_size)
    experiment_groups = generate_experiment_groups(sample_size, rng)

    order_values = generate_order_values(
        experiment_groups,
        control_conversion_rate,
        variant_conversion_rate,
        average_order_value,
        rng,
    )

    return pd.DataFrame({
        "customer_id": customer_ids,
        "experiment_group": experiment_groups,
        "order_value": order_values,
    })


def validate_order_statistics(
    order_values, experiment_groups
) -> None:
    assert np.isin(
        order_values,
        [0, AVERAGE_ORDER_VALUE]
    ).all()

    assert np.isin(
        experiment_groups,
        ["control", "variant"]
    ).all()

    control_orders = order_values[experiment_groups == "control"]
    variant_orders = order_values[experiment_groups == "variant"]

    assert len(control_orders) == SAMPLE_SIZE // 2
    assert len(variant_orders) == SAMPLE_SIZE // 2

    control_conversions = np.sum(control_orders > 0)
    variant_conversions = np.sum(variant_orders > 0)

    assert np.sum(control_orders) == control_conversions * AVERAGE_ORDER_VALUE
    assert np.sum(variant_orders) == variant_conversions * AVERAGE_ORDER_VALUE

    print("\nControl and variant group sizes: passed ✓")
    print("Control and variant total order values: passed ✓")

    print(f"\nControl attempts: {len(control_orders)}")
    print(f"Control conversions: {control_conversions}")
    print(
        f"Control conversion rate: {control_conversions / len(control_orders):.2%}")

    print(f"\nVariant attempts: {len(variant_orders)}")
    print(f"Variant conversions: {variant_conversions}")
    print(
        f"Variant conversion rate: {variant_conversions / len(variant_orders):.2%}")


def validate_experiment_data(experiment_data: pd.DataFrame) -> None:
    assert len(experiment_data) == SAMPLE_SIZE
    assert experiment_data.notna().all().all()

    customer_ids = experiment_data["customer_id"].to_numpy()

    expected_ids = np.array([
        f"C{i:05d}" for i in range(1, SAMPLE_SIZE + 1)
    ])

    assert np.array_equal(customer_ids, expected_ids)

    print("Experiment data validation: passed ✓")
    print("Null checks: passed ✓")
    print("Customer IDs sequential and unique: passed ✓")

    print(f"\nTotal customers: {len(experiment_data)}")
    validate_order_statistics(
        experiment_data["order_value"].to_numpy(),
        experiment_data["experiment_group"].to_numpy(),
    )


def save_data(experiment_data: pd.DataFrame) -> None:
    experiment_data.to_csv(OUTPUT_FILE, index=False)
    print(f"\nData saved: {OUTPUT_FILE}")


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)

    experiment_data = generate_experiment_data(
        SAMPLE_SIZE,
        CONTROL_CONVERSION_RATE,
        VARIANT_CONVERSION_RATE,
        AVERAGE_ORDER_VALUE,
        rng,
    )

    validate_experiment_data(experiment_data)
    save_data(experiment_data)
