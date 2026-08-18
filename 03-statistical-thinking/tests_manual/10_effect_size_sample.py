"""
uv run tests_manual/10_effect_size_sample.py
"""

from utils import load_customer_sample
from retail_core.statistical_analysis import calculate_cohens_d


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

    effect_size = calculate_cohens_d(
        low_values,
        high_values,
    )

    assert effect_size > 0

    print(f"\nCohen's d: {effect_size:.2f}")
    print("✓ Effect size calculated correctly")


if __name__ == "__main__":
    main()
