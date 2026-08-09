"""
uv run tests_manual/05_correlation_analysis_sample.py
"""

import pandas as pd
from retail_core.correlation_analysis import calculate_correlation


def validate_quantity_unit_price_correlation(df):
    print("Validating Quantity vs UnitPrice correlation\n")

    result = calculate_correlation(
        df,
        "Quantity",
        "UnitPrice",
    )

    expected = df["Quantity"].corr(df["UnitPrice"])

    print(f"Quantity vs UnitPrice correlation: {result:.4f}")

    assert result == expected
    assert -1 <= result <= 1

    print("\n✓ Correlation matches Pandas calculation")
    print("✓ Correlation is within the valid range [-1, 1]")


def main():
    df = pd.read_csv("data/online_retail_sample.csv")
    print("Loaded sample dataset")

    print("\n" + "-" * 60)
    validate_quantity_unit_price_correlation(df)


if __name__ == "__main__":
    main()
