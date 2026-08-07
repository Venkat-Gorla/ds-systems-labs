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

"""- Monthly revenue varies substantially throughout the observation period.
- Revenue remains relatively stable during the first half of 2011 before increasing noticeably in later months.
- September through November show significantly higher revenue than earlier months.
- December 2011 should not be interpreted directly because the dataset ends on December 9, resulting in a partial month.
- Temporal aggregation reveals business dynamics that are not visible from overall summary statistics.
"""

print("\n" + "-" * 40)
print("Calculating monthly transaction volume:")

monthly_transactions = (
    df.groupby("YearMonth")["InvoiceNo"]
      .count()
)

print("Monthly transaction counts:\n")
print(monthly_transactions)

"""- Monthly transaction volume generally follows the same pattern as monthly revenue.
- Activity remains relatively stable through the first half of 2011 before increasing substantially from September onward.
- Higher revenue in later months appears to be accompanied by higher transaction volume rather than occurring independently.
- December 2011 represents a partial observation period and should not be compared directly with complete months.
"""

print("\n" + "-" * 40)
print("Calculating average transaction value by month:")

average_transaction_value = (
    monthly_revenue / monthly_transactions
)

print("Average transaction value:\n")
print(average_transaction_value)

"""- Monthly average transaction value remains relatively stable throughout the observation period.
- The variation in average transaction value is modest compared to the variation in total revenue.
- Revenue growth during the latter months appears to be driven primarily by increased transaction volume rather than larger individual transactions.
- Decomposing revenue into volume and average value provides a clearer explanation of observed business trends.

## Reflection

Key observations:

- The dataset spans approximately one year, supporting month-level trend analysis.
- Revenue growth closely follows transaction volume.
- Average transaction value remains relatively stable over time.
- Partial observation periods require careful interpretation.

The investigation reinforced the importance of:

- validating the observation window
- separating volume from value
- interpreting trends in context
"""
