"""
uv run tests_manual/07_mean_difference_sample.py
"""

from utils import load_customer_sample
from retail_core.statistical_analysis import calculate_mean_difference

DATA_PATH = "data/online_retail_sample.csv"


def main() -> None:
    customer_df = load_customer_sample(DATA_PATH)
    print("Loaded and transformed sample dataset")

    low_values = customer_df.loc[
        customer_df["FrequencyGroup"] == "Low",
        "AverageTransactionValue",
    ]

    high_values = customer_df.loc[
        customer_df["FrequencyGroup"] == "High",
        "AverageTransactionValue",
    ]

    mean_difference = calculate_mean_difference(
        low_values,
        high_values,
    )

    expected_difference = low_values.mean() - high_values.mean()

    assert mean_difference == expected_difference

    print(
        f"\nObserved difference in mean transaction value: {mean_difference:.2f}")
    print("✓ Mean difference calculated correctly")


if __name__ == "__main__":
    main()
