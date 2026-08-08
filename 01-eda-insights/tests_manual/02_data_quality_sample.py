"""
uv run tests_manual/02_data_quality_sample.py
"""

import pandas as pd
from retail_core.data_quality import get_cancellations


def get_and_print_cancellations(df):
    print("Getting cancellation transactions\n")
    cancellations_df = get_cancellations(df)

    print("Cancellation rows:\n")
    print(cancellations_df)

    return cancellations_df


def validate_cancellation_behavior(df, cancellations_df):
    print("\nValidating cancellation behavior\n")

    cancellation_mask = (
        df["InvoiceNo"].astype(str).str.startswith("C")
    )

    print("Expected cancellation rows: 10")
    print(f"Actual cancellation rows:   {len(cancellations_df)}")

    assert len(cancellations_df) == 10
    assert cancellations_df["InvoiceNo"].astype(str).str.startswith("C").all()

    assert (
        cancellations_df["Quantity"] < 0
    ).all()

    assert not (
        df.loc[~cancellation_mask, "InvoiceNo"]
        .astype(str)
        .str.startswith("C")
    ).any()

    print("\n✓ Cancellation row count is correct")
    print("✓ All cancellation InvoiceNo values start with 'C'")
    print("✓ All cancellation quantities are negative")
    print("✓ No non-cancellation row was included")


def main():
    df = pd.read_csv("data/online_retail_sample.csv")

    print("Loaded sample dataset")
    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    cancellations_df = get_and_print_cancellations(df)

    print("\n" + "-" * 60)
    validate_cancellation_behavior(
        df,
        cancellations_df,
    )


if __name__ == "__main__":
    main()
