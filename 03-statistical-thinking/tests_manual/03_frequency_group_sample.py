"""
uv run tests_manual/03_frequency_group_sample.py
"""

import pandas as pd

from utils import load_customer_sample
from retail_core.customer_metrics import (
    assign_customer_frequency_group,
)


DATA_PATH = "data/online_retail_sample.csv"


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
    customer_df = load_customer_sample(DATA_PATH)
    print("Loaded and transformed sample dataset")

    customer_df = assign_customer_frequency_group(customer_df)
    group_counts = customer_df["FrequencyGroup"].value_counts()

    print("\nCustomer frequency groups")
    print(f"Low (1-2): {group_counts.get('Low', 0)}")
    print(f"High (3+): {group_counts.get('High', 0)}")
    print()

    validate_frequency_groups(customer_df)


if __name__ == "__main__":
    main()
