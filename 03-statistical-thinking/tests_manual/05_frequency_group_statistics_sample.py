"""
uv run tests_manual/05_frequency_group_statistics_sample.py
"""

import pandas as pd

from retail_core.customer_metrics import (
    add_total_price,
    get_customer_transactions,
    add_customer_metrics,
    assign_customer_frequency_group,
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
    raw_df = pd.read_csv(DATA_PATH)
    raw_df = add_total_price(raw_df)
    print("Loaded and transformed sample dataset")

    customer_df = get_customer_transactions(raw_df)
    customer_df = add_customer_metrics(customer_df)
    customer_df = assign_customer_frequency_group(customer_df)

    statistics = calculate_frequency_group_statistics(customer_df)

    print("\nFrequency group statistics")
    print(
        statistics.round(2).to_string()
    )
    print()

    validate_frequency_group_statistics(
        customer_df,
        statistics,
    )


if __name__ == "__main__":
    main()
