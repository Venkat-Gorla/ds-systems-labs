"""
uv run tests_manual/01_customer_metrics_sample.py
"""

import pandas as pd
from retail_core.customer_metrics import (
    get_customer_transactions,
    calculate_customer_transaction_frequency,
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

    print("\nCustomer transaction frequency:\n")
    print(transaction_frequency)

    assert transaction_frequency.equals(expected_frequency)
    assert transaction_frequency.index.is_unique

    print("\n✓ Customer transaction frequency is correct")
    print("✓ Each customer appears only once")


def main():
    df = pd.read_csv("data/online_retail_sample.csv")
    print("Loaded sample dataset")

    print("\n" + "-" * 60)
    validate_customer_transaction_frequency(df)


if __name__ == "__main__":
    main()
