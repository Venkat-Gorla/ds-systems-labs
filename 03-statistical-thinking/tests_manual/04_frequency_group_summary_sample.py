"""
uv run tests_manual/04_frequency_group_summary_sample.py
"""

import pandas as pd
from utils import load_customer_sample
from retail_core.customer_metrics import (
    calculate_frequency_group_summary,
)


DATA_PATH = "data/online_retail_sample.csv"


def validate_frequency_group_summary(
    customer_df: pd.DataFrame,
    group_summary: pd.Series,
) -> None:
    assert set(group_summary.index) == {"Low", "High"}
    assert group_summary.notna().all()

    expected_summary = (
        customer_df
        .groupby("FrequencyGroup")["AverageTransactionValue"]
        .mean()
    )

    pd.testing.assert_series_equal(
        group_summary.sort_index(),
        expected_summary.sort_index(),
        check_names=True,
    )

    print("✓ Both frequency groups have summary values")
    print("✓ Group averages match customer-level data")


def main() -> None:
    customer_df = load_customer_sample(DATA_PATH)
    print("Loaded and transformed sample dataset")

    group_summary = calculate_frequency_group_summary(customer_df)

    print("\nAverage transaction value by frequency group")
    print(group_summary.round(2).to_string())
    print()

    validate_frequency_group_summary(customer_df, group_summary)


if __name__ == "__main__":
    main()
