"""
uv run tests_manual/02_data_quality_sample.py
"""

import pandas as pd
from retail_core.data_quality import (
    get_cancellations,
    get_cancellation_mask,
    get_non_cancellation_negative_quantity,
)


def get_and_print_cancellations(df):
    print("Getting cancellation transactions\n")
    cancellations_df = get_cancellations(df)

    print("Cancellation rows:\n")
    print(cancellations_df)

    return cancellations_df


def validate_cancellation_behavior(df, cancellations_df):
    print("\nValidating cancellation behavior\n")
    print("Expected cancellation rows: 10")
    print(f"Actual cancellation rows:   {len(cancellations_df)}")

    cancellation_mask = get_cancellation_mask(df)

    assert len(cancellations_df) == 10
    assert len(cancellations_df) == cancellation_mask.sum()

    assert cancellations_df.index.equals(
        df.index[cancellation_mask]
    )

    assert (
        cancellations_df["Quantity"] < 0
    ).all()

    non_cancellation_mask = ~cancellation_mask
    assert cancellations_df.loc[non_cancellation_mask].empty

    print("\n✓ Cancellation row count is correct")
    print("✓ Returned rows match the cancellation mask")
    print("✓ All cancellation quantities are negative")
    print("✓ No non-cancellation row was included")


def validate_non_cancellation_negative_quantity(df):
    print("\nValidating non-cancellation negative-quantity behavior\n")

    negative_non_cancel_df = get_non_cancellation_negative_quantity(df)

    cancellation_mask = get_cancellation_mask(df)
    expected_mask = (
        (df["Quantity"] < 0)
        & ~cancellation_mask
    )

    assert len(negative_non_cancel_df) == expected_mask.sum()
    assert negative_non_cancel_df.index.equals(
        df.index[expected_mask]
    )

    assert (
        negative_non_cancel_df["Quantity"] < 0
    ).all()

    assert negative_non_cancel_df.loc[cancellation_mask].empty

    print("✓ Negative-quantity row count is correct")
    print("✓ Returned rows match the expected mask")
    print("✓ All returned quantities are negative")
    print("✓ No cancellation row was included")


def main():
    df = pd.read_csv("data/online_retail_sample.csv")

    print("Loaded sample dataset")
    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    cancellations_df = get_and_print_cancellations(df)

    print("\n" + "-" * 60)
    validate_cancellation_behavior(df, cancellations_df)

    print("\n" + "-" * 60)
    validate_non_cancellation_negative_quantity(df)


if __name__ == "__main__":
    main()
