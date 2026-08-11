"""
uv run tests_manual/02_frequency_distribution_sample.py
"""

import pandas as pd


def main():
    df = pd.read_csv("data/online_retail_sample.csv")

    customer_transactions = (
        df[df["CustomerID"].notna()]
        .groupby("CustomerID")["InvoiceNo"]
        .nunique()
    )

    print("Loaded Lab 03 sample dataset")
    print("\nCustomer transaction frequency distribution")
    print()
    print(
        customer_transactions
        .value_counts()
        .sort_index()
        .rename_axis("Transactions")
        .to_string()
    )

    print(f"\nCustomers: {len(customer_transactions)}")
    print(
        f"Minimum transactions: "
        f"{customer_transactions.min()}"
    )
    print(
        f"Maximum transactions: "
        f"{customer_transactions.max()}"
    )

    low_frequency = (customer_transactions <= 2).sum()
    high_frequency = (customer_transactions >= 3).sum()

    print("\nFrequency groups")
    print(f"Low (1-2): {low_frequency}")
    print(f"High (3+): {high_frequency}")


if __name__ == "__main__":
    main()
