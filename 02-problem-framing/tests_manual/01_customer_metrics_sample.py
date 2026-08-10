"""
uv run tests_manual/01_customer_metrics_sample.py
"""

import pandas as pd
from retail_core.customer_metrics import (
    add_total_price,
    get_customer_transactions,
    calculate_revenue_by_customer,
    calculate_customer_transaction_frequency,
    calculate_customer_average_transaction_value,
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


def validate_customer_transaction_frequency(customer_df):
    print("Validating customer transaction frequency")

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


def validate_customer_average_transaction_value(customer_df):
    print("Validating customer average transaction value")

    average_transaction_value = (
        calculate_customer_average_transaction_value(customer_df)
    )

    customer_revenue = calculate_revenue_by_customer(customer_df)
    transaction_frequency = calculate_customer_transaction_frequency(
        customer_df
    )

    expected_average_transaction_value = (
        customer_revenue / transaction_frequency
    )

    assert average_transaction_value.equals(
        expected_average_transaction_value
    )
    assert average_transaction_value.index.is_unique

    print(
        "\nAverage transaction value range: "
        f"{average_transaction_value.min():.2f} - "
        f"{average_transaction_value.max():.2f}"
    )

    print("\n✓ Customer average transaction value is correct")
    print("✓ Each customer appears only once")


def main():
    df = pd.read_csv("data/online_retail_sample.csv")
    df = add_total_price(df)
    print("Loaded and transformed sample dataset")

    customer_df = get_customer_transactions(df)

    print("\n" + "-" * 60)
    validate_customer_transaction_frequency(customer_df)

    print("\n" + "-" * 60)
    validate_customer_average_transaction_value(customer_df)


if __name__ == "__main__":
    main()
