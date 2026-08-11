"""
uv run tests_manual/03_frequency_group_sample.py
"""

import pandas as pd

from retail_core.customer_metrics import (
    add_total_price,
    get_customer_transactions,
    add_customer_metrics,
    assign_customer_frequency_group,
)


def validate_frequency_groups(customer_df: pd.DataFrame) -> None:
    assert "FrequencyGroup" in customer_df.columns
    assert customer_df["FrequencyGroup"].notna().all()
    assert customer_df["FrequencyGroup"].isin({"Low", "High"}).all()

    group_counts = customer_df["FrequencyGroup"].value_counts()

    assert group_counts["Low"] == 10
    assert group_counts["High"] == 9

    assert (
        customer_df.loc[
            customer_df["TransactionFrequency"] == 2,
            "FrequencyGroup",
        ]
        == "Low"
    ).all()

    assert (
        customer_df.loc[
            customer_df["TransactionFrequency"] == 3,
            "FrequencyGroup",
        ]
        == "High"
    ).all()

    assert customer_df.index.is_unique

    print("✓ Frequency groups assigned correctly")
    print("✓ 2 transactions → Low")
    print("✓ 3 transactions → High")
    print("✓ Each customer has one frequency group")


def main() -> None:
    df = pd.read_csv("data/online_retail_sample.csv")
    df = add_total_price(df)
    print("Loaded and transformed sample dataset")

    customer_df = get_customer_transactions(df)
    customer_df = add_customer_metrics(customer_df)
    customer_df = assign_customer_frequency_group(customer_df)

    group_counts = customer_df["FrequencyGroup"].value_counts()

    print("\nCustomer frequency groups")
    print(f"\nLow (1-2): {group_counts.get('Low', 0)}")
    print(f"High (3+): {group_counts.get('High', 0)}")
    print()

    validate_frequency_groups(customer_df)


if __name__ == "__main__":
    main()
