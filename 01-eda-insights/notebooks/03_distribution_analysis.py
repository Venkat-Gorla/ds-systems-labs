import pandas as pd
pd.set_option("display.float_format", "{:.2f}".format)

df = pd.read_excel("online_retail.xlsx")

print("Creating transaction-level monetary value feature\n")

df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

print("Sample rows with TotalPrice:\n")

print(
    df[
        [
            "InvoiceNo",
            "Description",
            "Quantity",
            "UnitPrice",
            "TotalPrice"
        ]
    ].head()
)

print("Analyzing transaction value distribution\n")
print(df["TotalPrice"].describe())

"""- Transaction value distribution is highly skewed.
- Mean transaction value significantly exceeds the median, indicating concentration effects from large transactions.
- Most transactions are relatively small:
  - 75% fall below 17.40
- Extremely large positive and negative transaction values exist, suggesting bulk orders and large reversals/cancellations.
- Aggregate metrics alone may not accurately represent typical transaction behavior.
"""

print("Inspecting largest transaction values\n")

print(
    df[
        [
            "InvoiceNo",
            "Description",
            "Quantity",
            "UnitPrice",
            "TotalPrice",
            "CustomerID"
        ]
    ]
    .sort_values(by="TotalPrice", ascending=False)
    .head(10)
)

"""- Largest transaction values are operationally diverse rather than purely customer-purchase driven.
- The dataset includes:
  - product purchases
  - logistics charges
  - financial adjustments
  - bookkeeping-related entries
- Several extreme transactions contain operational terminology such as:
  - AMAZON FEE
  - Adjust bad debt
  - POSTAGE
- Transactional tables may encode multiple business processes within the same schema.
- Direct inspection of extreme values provides insights that aggregate statistics alone cannot reveal.

## Reflection

Key observations from this analysis:

- transaction values are highly skewed
- averages are heavily influenced by extreme transactions
- large reversals materially affect aggregate metrics
- transactional records contain multiple operational process types
- extreme-value inspection revealed accounting and logistics-related entries

The investigation reinforced the importance of:
- validating assumptions directly
- inspecting distributions beyond averages
- analyzing operational context before cleaning or aggregation
"""
