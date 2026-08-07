"""
uv run src/04_temporal_analysis.py
"""

import pandas as pd

pd.set_option("display.float_format", "{:.2f}".format)
df = pd.read_excel("data/online_retail.xlsx")

print("Creating transaction-level monetary value feature\n")
df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

print("Checking InvoiceDate data type:")
print(df["InvoiceDate"].dtype)

print("\nInspecting dataset time range:")
print(f"Earliest transaction : {df['InvoiceDate'].min()}")
print(f"Latest transaction   : {df['InvoiceDate'].max()}")

print("\n" + "-" * 40)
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

print("\n" + "-" * 40)
print("Calculating monthly revenue:")

monthly_revenue = (
    df.groupby("YearMonth")["TotalPrice"]
      .sum()
)

print("Monthly revenue:\n")
print(monthly_revenue)

print("\n" + "-" * 40)
print("Calculating monthly transaction volume:")

monthly_transactions = (
    df.groupby("YearMonth")["InvoiceNo"]
      .count()
)

print("Monthly transaction counts:\n")
print(monthly_transactions)

print("\n" + "-" * 40)
print("Calculating average transaction value by month:")

average_transaction_value = (
    monthly_revenue / monthly_transactions
)

print("Average transaction value:\n")
print(average_transaction_value)
