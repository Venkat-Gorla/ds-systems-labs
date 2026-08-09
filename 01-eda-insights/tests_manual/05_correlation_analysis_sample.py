"""
uv run tests_manual/05_correlation_analysis_sample.py
"""

import pandas as pd
from retail_core.correlation_analysis import calculate_correlation
from retail_core.distribution_analysis import (
    get_customer_transactions,
)


def validate_quantity_unit_price_correlation(df, message):
    print(f"Validating Quantity vs UnitPrice correlation: {message}\n")

    result = calculate_correlation(
        df,
        "Quantity",
        "UnitPrice",
    )

    print(f"Quantity vs UnitPrice correlation: {result:.4f}")

    expected = df["Quantity"].corr(df["UnitPrice"])
    assert result == expected
    assert -1 <= result <= 1

    print("\n✓ Correlation matches Pandas calculation")
    print("✓ Correlation is within the valid range [-1, 1]")


def main():
    df = pd.read_csv("data/online_retail_sample.csv")
    print("Loaded sample dataset")

    print("\n" + "-" * 60)
    validate_quantity_unit_price_correlation(
        df,
        "all transactions",
    )

    customer_df = get_customer_transactions(df)

    print("\n" + "-" * 60)
    validate_quantity_unit_price_correlation(
        customer_df,
        "customer transactions",
    )


if __name__ == "__main__":
    main()
