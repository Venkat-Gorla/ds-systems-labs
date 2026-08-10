"""
uv run tests_manual/01_customer_metrics_sample.py
"""

import pandas as pd
from retail_core.customer_metrics import (
    get_customer_transactions,
    calculate_customer_transaction_frequency,
)


def print_customer_transaction_frequency_summary(transaction_frequency):
    print(
        f"\nCustomers analyzed: {len(transaction_frequency)}"
    )
    print(
        f"Minimum transactions per customer: "
        f"{transaction_frequency.min()}"
    )
    print(
        f"Maximum transactions per customer: "
        f"{transaction_frequency.max()}"
    )
    print(
        f"Customers with multiple transactions: "
        f"{(transaction_frequency > 1).sum()}"
    )


def validate_customer_transaction_frequency(df):
    print("Validating customer transaction frequency")
    customer_df = get_customer_transactions(df)

    transaction_frequency = calculate_customer_transaction_frequency(
        customer_df
    )

    expected_frequency = (
        customer_df
        .groupby("CustomerID")["InvoiceNo"]
        .nunique()
    )

    assert transaction_frequency.equals(expected_frequency)
    assert transaction_frequency.index.is_unique

    print_customer_transaction_frequency_summary(transaction_frequency)

    print("\n✓ Customer transaction frequency is correct")
    print("✓ Each customer appears only once")


def main():
    df = pd.read_csv("data/online_retail_sample.csv")
    print("Loaded sample dataset")

    print("\n" + "-" * 60)
    validate_customer_transaction_frequency(df)


if __name__ == "__main__":
    main()
