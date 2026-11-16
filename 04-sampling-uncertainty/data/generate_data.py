"""
uv run data/generate_data.py
"""

import numpy as np

NUM_TRANSACTIONS = 100_000


def generate_transaction_ids(count: int) -> np.ndarray:
    """Generate unique sequential transaction IDs."""
    return np.arange(1, count + 1)


def validate_transaction_ids(transaction_ids: np.ndarray) -> None:
    assert len(transaction_ids) == NUM_TRANSACTIONS
    assert np.array_equal(
        transaction_ids,
        np.arange(1, len(transaction_ids) + 1)
    )

    print(f"Transactions generated: {len(transaction_ids):,}")
    print("Transaction IDs: sequential and unique")


def generate_population() -> None:
    transaction_ids = generate_transaction_ids(NUM_TRANSACTIONS)
    validate_transaction_ids(transaction_ids)


if __name__ == "__main__":
    generate_population()
