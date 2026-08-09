"""
uv run tests_manual/04_temporal_analysis_sample.py
"""

import pandas as pd
from pandas.api.types import is_datetime64_any_dtype
from retail_core.distribution_analysis import (
    add_total_price,
)
from retail_core.temporal_analysis import (
    add_monthly_aggregation_feature,
    calculate_monthly_revenue
)


def validate_invoice_date_type(df):
    print("Validating InvoiceDate data type\n")
    print(f"InvoiceDate dtype: {df['InvoiceDate'].dtype}")

    assert is_datetime64_any_dtype(df["InvoiceDate"])

    print("\n✓ InvoiceDate is a datetime column")


def validate_monthly_aggregation(df):
    print("Validating monthly aggregation feature\n")

    result = add_monthly_aggregation_feature(df)

    print("Sample YearMonth values:\n")
    print(
        result[
            [
                "InvoiceDate",
                "YearMonth",
            ]
        ].head()
    )

    assert "YearMonth" in result.columns
    assert len(result) == len(df)
    assert result["YearMonth"].equals(
        result["InvoiceDate"].dt.to_period("M")
    )

    print("\n✓ YearMonth feature was created")
    print("✓ Row count is unchanged")
    print("✓ YearMonth values match InvoiceDate")


def validate_monthly_revenue(df):
    print("Validating monthly revenue aggregation\n")

    monthly_revenue = calculate_monthly_revenue(df)

    print("Monthly revenue:\n")
    print(monthly_revenue)

    expected_revenue = (
        df.groupby("YearMonth")["TotalPrice"]
        .sum()
    )

    assert monthly_revenue.equals(expected_revenue)

    expected_months = df["YearMonth"].nunique()

    assert len(monthly_revenue) == expected_months
    assert monthly_revenue.index.is_unique
    assert monthly_revenue.index.is_monotonic_increasing

    print("\n✓ Monthly revenue aggregation is correct")
    print("✓ All expected months are represented")
    print("✓ Each month appears only once")
    print("✓ Months are sorted in ascending order")


def main():
    df = pd.read_csv("data/online_retail_sample.csv")
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df = add_total_price(df)
    print("Loaded and transformed sample dataset")

    print("\n" + "-" * 60)
    validate_invoice_date_type(df)

    print("\n" + "-" * 60)
    validate_monthly_aggregation(df)

    print("\n" + "-" * 60)
    validate_monthly_revenue(df)


if __name__ == "__main__":
    main()
