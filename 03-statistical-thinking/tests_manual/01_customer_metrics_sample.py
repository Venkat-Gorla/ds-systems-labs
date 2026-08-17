"""
uv run tests_manual/01_customer_metrics_sample.py
"""

from utils import load_customer_sample


DATA_PATH = "data/online_retail_sample.csv"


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
    customer_df = load_customer_sample(DATA_PATH)
    print("Loaded and transformed sample dataset")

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
