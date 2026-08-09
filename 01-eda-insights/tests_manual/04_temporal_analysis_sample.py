"""
uv run tests_manual/04_temporal_analysis_sample.py
"""

import pandas as pd
from pandas.api.types import is_datetime64_any_dtype
from retail_core.temporal_analysis import add_monthly_aggregation_feature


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


def main():
    df = pd.read_csv("data/online_retail_sample.csv")
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    print("Loaded and transformed sample dataset")

    print("\n" + "-" * 60)
    validate_invoice_date_type(df)

    print("\n" + "-" * 60)
    validate_monthly_aggregation(df)


if __name__ == "__main__":
    main()
