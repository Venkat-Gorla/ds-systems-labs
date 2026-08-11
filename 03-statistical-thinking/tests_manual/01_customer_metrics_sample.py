"""
uv run tests_manual/01_customer_metrics_sample.py
"""

import pandas as pd

from retail_core.customer_metrics import (
    add_total_price,
    get_customer_transactions,
    add_customer_metrics,
)


def validate_customer_metrics(customer_df):
    required_columns = {
        "TransactionFrequency",
        "AverageTransactionValue",
    }

    assert required_columns.issubset(customer_df.columns)
    print("\n✓ Required columns present")

    assert customer_df.index.is_unique
    print("✓ One row per customer")

    assert customer_df[
        ["TransactionFrequency", "AverageTransactionValue"]
    ].notna().all().all()
    print("✓ No missing customer metrics")

    assert (customer_df["TransactionFrequency"] > 0).all()
    print("✓ Frequency values are positive")


def main():
    df = pd.read_csv("data/online_retail_sample.csv")
    df = add_total_price(df)
    print("Loaded and transformed sample dataset")

    customer_df = get_customer_transactions(df)
    customer_df = add_customer_metrics(customer_df)

    print("\nCustomer metrics:")
    print(
        customer_df[
            [
                "TransactionFrequency",
                "AverageTransactionValue",
            ]
        ]
        .reset_index()
        .head()
        .to_string(index=False)
    )

    print(f"\nCustomers: {customer_df.index.nunique()}")
    validate_customer_metrics(customer_df)


if __name__ == "__main__":
    main()
