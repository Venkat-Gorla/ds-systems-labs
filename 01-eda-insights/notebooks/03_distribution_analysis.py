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

print("Creating customer transaction analysis subset\n")

customer_df = df[
    (~df["InvoiceNo"].astype(str).str.startswith("C")) &
    (df["CustomerID"].notna())
].copy()

print("Filtered dataset shape:\n")
print(customer_df.shape)

"""- Customer concentration analysis requires a narrower analytical scope than raw transactional inspection.
- Cancellation records and rows without CustomerID were excluded to focus specifically on attributable customer purchase behavior.
- A substantial portion of rows were removed, reinforcing that the dataset contains multiple operational process types beyond customer purchases.
- The remaining dataset still contains a large volume of customer-linked transactions suitable for behavioral analysis.
"""

print("Aggregating revenue by customer\n")

customer_revenue = (
    customer_df
    .groupby("CustomerID")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
)

print("Top customer revenue values:\n")
print(customer_revenue.head(10))

"""- Customer revenue contribution appears highly concentrated.
- A relatively small number of customers generate disproportionately large revenue totals.
- Extreme transaction behavior remains visible even after removing cancellations and unattributed operational records.
- Large customer-level aggregates suggest the presence of bulk purchasers or high-frequency commercial buyers.
- Aggregation amplifies behavioral concentration patterns already visible at the transaction level.
"""

print("Calculating top customer revenue contribution\n")

total_revenue = customer_revenue.sum()
top_10_revenue = customer_revenue.head(10).sum()
top_10_percentage = (
    top_10_revenue / total_revenue
) * 100

print(f"Total revenue: {total_revenue:.2f}")
print(f"Top 10 customer revenue: {top_10_revenue:.2f}")
print(f"Top 10 contribution percentage: {top_10_percentage:.2f}%")

"""- Revenue contribution is strongly concentrated among a small number of customers.
- The top 10 customers contribute approximately 17% of total revenue.
- Concentration behavior persists even after excluding cancellations and unattributed operational records.
- Customer-level aggregation reveals strategic patterns that are less visible at the individual transaction level.
- A small number of high-value customers may materially influence business performance and analytical interpretation.
"""

print("Calculating customer population size\n")
unique_customers = customer_revenue.shape[0]
print(f"Unique customers: {unique_customers}")

"""- The dataset contains 4,339 unique purchasing customers.
- Approximately 0.23% of customers contribute more than 17% of total revenue.
- Customer value distribution appears highly uneven, indicating strong concentration effects.
- Entity-level aggregation reveals strategic patterns that are difficult to observe directly from transaction-level analysis.
- A relatively small group of customers may materially influence overall business performance.

## Country-Level Segmentation
"""

print("Analyzing revenue contribution by country\n")

country_revenue = (
    customer_df
    .groupby("Country")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
)

print("Top country revenue values:\n")
print(country_revenue.head(10))

"""- Revenue distribution is highly concentrated geographically.
- The United Kingdom contributes overwhelmingly more revenue than all other countries.
- International participation exists but appears comparatively fragmented and small in scale.
- Country-level segmentation reveals operational dependence on a dominant market.
- Concentration behavior persists across multiple analytical dimensions:
  - transaction value
  - customer contribution
  - geographic revenue
"""

print("Calculating United Kingdom revenue contribution\n")

uk_revenue = country_revenue.loc["United Kingdom"]
uk_percentage = (
    uk_revenue / total_revenue
) * 100

print(f"United Kingdom revenue: {uk_revenue:.2f}")
print(f"Revenue contribution percentage: {uk_percentage:.2f}%")

"""- The United Kingdom contributes approximately 82% of total revenue.
- Although the dataset includes multiple countries, revenue generation is heavily concentrated in a single market.
- Geographic participation is broad, but economic contribution is highly uneven.
- Country-level segmentation materially changes interpretation of the dataset from “global commerce” to “UK-dominant commerce.”
- Structural concentration patterns continue to appear across multiple analytical dimensions.
"""
