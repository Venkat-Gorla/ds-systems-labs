"""
uv run data/generate_data.py
"""

from pathlib import Path
import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).parent
OUTPUT_FILE = DATA_DIR / "retail_transactions.csv"

NUM_TRANSACTIONS = 100_000
NUM_CUSTOMERS = 20_000
START_DATE = np.datetime64("2025-01-01")
NUM_DAYS = 365

SEED = 42


def generate_transaction_ids(count: int) -> np.ndarray:
    """Generate unique sequential transaction IDs."""
    return np.arange(1, count + 1)


def generate_customer_segments(
    count: int,
    rng: np.random.Generator
) -> np.ndarray:
    """Assign each transaction a customer segment.

    Each transaction has an 80% probability of being Standard
    and a 20% probability of being Premium.
    """
    return rng.choice(
        ["Standard", "Premium"],
        size=count,
        p=[0.8, 0.2]
    )


def generate_order_values(
    customer_segments: np.ndarray,
    rng: np.random.Generator
) -> np.ndarray:
    """Generate order values based on customer segment."""
    order_values = np.empty(len(customer_segments))

    standard_mask = customer_segments == "Standard"
    premium_mask = customer_segments == "Premium"

    order_values[standard_mask] = rng.lognormal(
        mean=np.log(500),
        sigma=0.5,
        size=standard_mask.sum()
    )

    order_values[premium_mask] = rng.lognormal(
        mean=np.log(1500),
        sigma=0.5,
        size=premium_mask.sum()
    )

    return order_values


def generate_customer_ids(
    count: int,
    rng: np.random.Generator
) -> np.ndarray:
    """Assign each transaction to a randomly selected customer."""
    return rng.integers(
        low=1,
        high=NUM_CUSTOMERS + 1,
        size=count
    )


def generate_transaction_dates(
    count: int,
    rng: np.random.Generator
) -> np.ndarray:
    """Assign each transaction a random date within the year."""
    day_offsets = rng.integers(
        low=0,
        high=NUM_DAYS,
        size=count
    )

    return START_DATE + day_offsets.astype("timedelta64[D]")


def generate_population() -> pd.DataFrame:
    rng = np.random.default_rng(SEED)

    transaction_ids = generate_transaction_ids(NUM_TRANSACTIONS)
    customer_segments = generate_customer_segments(NUM_TRANSACTIONS, rng)
    order_values = generate_order_values(customer_segments, rng)
    customer_ids = generate_customer_ids(NUM_TRANSACTIONS, rng)
    transaction_dates = generate_transaction_dates(NUM_TRANSACTIONS, rng)

    return pd.DataFrame({
        "transaction_id": transaction_ids,
        "customer_id": customer_ids,
        "customer_segment": customer_segments,
        "order_value": order_values,
        "transaction_date": transaction_dates
    })


def validate_population(population: pd.DataFrame) -> None:
    assert len(population) == NUM_TRANSACTIONS
    assert population.notna().all().all()

    transaction_ids = population["transaction_id"].to_numpy()

    assert np.array_equal(
        transaction_ids,
        np.arange(1, len(population) + 1)
    )

    print("Population validation: passed")
    print("Null checks: passed")
    print("Transaction IDs sequential and unique: passed")

    print(f"\nTransactions generated: {len(population):,}")
    print(f"Minimum order value: {population['order_value'].min():.2f}")
    print(f"Maximum order value: {population['order_value'].max():.2f}")

    print(f"Unique customers: {population['customer_id'].nunique():,}")

    print(
        f"Date range: {population['transaction_date'].min()} "
        f"to {population['transaction_date'].max()}"
    )


def save_data(data: pd.DataFrame) -> None:
    data.to_csv(OUTPUT_FILE, index=False)
    print(f"\nData saved: {OUTPUT_FILE}")


if __name__ == "__main__":
    population = generate_population()
    validate_population(population)
    save_data(population)
