"""
uv run tests_manual/09_mean_difference_hypothesis_test_sample.py
"""

from scipy import stats

from utils import load_customer_sample
from retail_core.statistical_analysis import (
    calculate_mean_difference,
    calculate_mean_difference_p_value,
)


DATA_PATH = "data/online_retail_sample.csv"
SIGNIFICANCE_LEVEL = 0.05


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

    p_value = calculate_mean_difference_p_value(
        low_values,
        high_values,
    )

    expected_p_value = stats.ttest_ind(
        low_values,
        high_values,
        equal_var=False,
    ).pvalue

    assert 0 <= p_value <= 1
    assert p_value == expected_p_value

    decision = (
        "Reject H₀"
        if p_value < SIGNIFICANCE_LEVEL
        else "Fail to reject H₀"
    )

    print(f"\nObserved mean difference: {mean_difference:.2f}")
    print(f"p-value: {p_value:.4f}")
    print(f"Decision at α={SIGNIFICANCE_LEVEL:.2f}: {decision}")
    print("✓ Hypothesis test calculated correctly")


if __name__ == "__main__":
    main()
