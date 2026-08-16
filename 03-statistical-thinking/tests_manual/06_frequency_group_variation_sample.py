"""
uv run tests_manual/06_frequency_group_variation_sample.py
"""

import pandas as pd

from retail_core.customer_metrics import (
    add_total_price,
    get_customer_transactions,
    add_customer_metrics,
    assign_customer_frequency_group,
    calculate_frequency_group_standard_deviation,
)


DATA_PATH = "data/online_retail_sample.csv"


def validate_frequency_group_variation(
    customer_df: pd.DataFrame,
    variation: pd.Series,
) -> None:
    assert set(variation.index) == {"Low", "High"}
    assert variation.notna().all()
    assert (variation >= 0).all()

    expected = (
        customer_df
        .groupby("FrequencyGroup")["AverageTransactionValue"]
        .std()
    )

    pd.testing.assert_series_equal(
        variation.sort_index(),
        expected.sort_index(),
    )

    print("✓ Both frequency groups have variation values")
    print("✓ Standard deviations are non-negative")
    print("✓ Variation values match customer-level data")


def main() -> None:
    raw_df = pd.read_csv(DATA_PATH)
    raw_df = add_total_price(raw_df)
    print("Loaded and transformed sample dataset")

    customer_df = get_customer_transactions(raw_df)
    customer_df = add_customer_metrics(customer_df)
    customer_df = assign_customer_frequency_group(customer_df)

    variation = calculate_frequency_group_standard_deviation(customer_df)

    print("\nFrequency group variation")
    print(variation.round(2).to_string())
    print()

    validate_frequency_group_variation(
        customer_df,
        variation,
    )


if __name__ == "__main__":
    main()
