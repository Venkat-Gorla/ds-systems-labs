"""
uv run tests_manual/05_frequency_group_statistics_sample.py
"""

import pandas as pd

from utils import load_customer_sample
from retail_core.customer_metrics import (
    calculate_frequency_group_statistics,
)


DATA_PATH = "data/online_retail_sample.csv"


def validate_frequency_group_statistics(
    customer_df: pd.DataFrame,
    statistics: pd.DataFrame,
) -> None:
    assert set(statistics.index) == {"Low", "High"}
    assert list(statistics.columns) == ["count", "mean", "median"]

    assert statistics["count"].to_dict() == {
        "Low": 10,
        "High": 9,
    }

    expected = (
        customer_df
        .groupby("FrequencyGroup")["AverageTransactionValue"]
        .agg(["count", "mean", "median"])
    )

    pd.testing.assert_frame_equal(
        statistics.sort_index(),
        expected.sort_index(),
    )

    assert statistics[["mean", "median"]].notna().all().all()

    print("✓ Both frequency groups have statistics")
    print("✓ Customer counts are correct")
    print("✓ Mean values match customer-level data")
    print("✓ Median values match customer-level data")


def main() -> None:
    customer_df = load_customer_sample(DATA_PATH)
    print("Loaded and transformed sample dataset")

    statistics = calculate_frequency_group_statistics(customer_df)

    print("\nFrequency group statistics")
    print(statistics.round(2).to_string())
    print()

    validate_frequency_group_statistics(
        customer_df,
        statistics,
    )


if __name__ == "__main__":
    main()
