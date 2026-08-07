"""
uv run src/04_temporal_analysis.py
"""

import pandas as pd
from pandas.api.types import is_datetime64_any_dtype


def add_total_price(df):
    print("Creating transaction-level monetary value feature\n")
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]
    return df


def inspect_dataset_time_range(df):
    print("\nInspecting dataset time range:")
    print(f"Earliest transaction : {df['InvoiceDate'].min()}")
    print(f"Latest transaction   : {df['InvoiceDate'].max()}")


def add_monthly_aggregation_feature(df):
    print("Creating monthly aggregation feature")
    df["YearMonth"] = df["InvoiceDate"].dt.to_period("M")

    print("Sample YearMonth values:\n")
    print(
        df[
            [
                "InvoiceDate",
                "YearMonth"
            ]
        ].head()
    )
    return df


def calculate_monthly_revenue(df):
    monthly_revenue = (
        df.groupby("YearMonth")["TotalPrice"]
        .sum()
    )

    print("Monthly revenue:\n")
    print(monthly_revenue)

    return monthly_revenue


def calculate_monthly_transaction_volume(df):
    monthly_transactions = (
        df.groupby("YearMonth")["InvoiceNo"]
        .count()
    )

    print("Monthly transaction counts:\n")
    print(monthly_transactions)

    return monthly_transactions


def main():
    pd.set_option("display.float_format", "{:.2f}".format)
    df = pd.read_excel("data/online_retail.xlsx")

    df = add_total_price(df)

    print("Checking InvoiceDate data type:")
    print(df["InvoiceDate"].dtype)
    assert is_datetime64_any_dtype(df["InvoiceDate"])

    inspect_dataset_time_range(df)

    print("\n" + "-" * 40)
    df = add_monthly_aggregation_feature(df)

    print("\n" + "-" * 40)
    print("Calculating monthly revenue:")
    monthly_revenue = calculate_monthly_revenue(df)

    print("\n" + "-" * 40)
    print("Calculating monthly transaction volume:")
    monthly_transactions = calculate_monthly_transaction_volume(df)

    print("\n" + "-" * 40)
    print("Calculating average transaction value by month:")

    average_transaction_value = (
        monthly_revenue / monthly_transactions
    )

    print("Average transaction value:\n")
    print(average_transaction_value)


if __name__ == "__main__":
    main()
