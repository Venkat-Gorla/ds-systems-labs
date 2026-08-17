"""
uv run tests_manual/08_mean_difference_confidence_interval_sample.py
"""

from retail_core.statistical_analysis import (
    calculate_mean_difference,
    calculate_mean_difference_confidence_interval,
)

from utils import load_customer_sample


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

    mean_difference = calculate_mean_difference(low_values, high_values,)

    lower, upper = calculate_mean_difference_confidence_interval(
        low_values,
        high_values,
    )

    assert lower < upper

    print(f"\nObserved mean difference: {mean_difference:.2f}")
    print(
        f"95% confidence interval: "
        f"{lower:.2f} to {upper:.2f}"
    )
    print("✓ Confidence interval calculated correctly")


if __name__ == "__main__":
    main()
