"""
uv run tests_manual/03_distribution_analysis_sample.py
"""

import pandas as pd
from retail_core.distribution_analysis import add_total_price


def validate_total_price(df):
    print("Validating TotalPrice calculation\n")

    result = add_total_price(df)

    print("Sample rows:\n")
    print(
        result[
            [
                "Quantity",
                "UnitPrice",
                "TotalPrice",
            ]
        ].head()
    )

    expected_total_price = (
        result["Quantity"] * result["UnitPrice"]
    )

    assert result["TotalPrice"].equals(expected_total_price)

    print("\n✓ TotalPrice is correctly calculated")


def main():
    df = pd.read_csv("data/online_retail_sample.csv")
    print("Loaded sample dataset")

    print("\n" + "-" * 60)
    validate_total_price(df)


if __name__ == "__main__":
    main()
