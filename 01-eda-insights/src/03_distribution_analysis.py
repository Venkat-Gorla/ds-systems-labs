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

print("Creating customer transaction analysis subset\n")

customer_df = df[
    (~df["InvoiceNo"].astype(str).str.startswith("C")) &
    (df["CustomerID"].notna())
].copy()

print("Filtered dataset shape:\n")
print(customer_df.shape)

print("Aggregating revenue by customer\n")

customer_revenue = (
    customer_df
    .groupby("CustomerID")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
)

print("Top customer revenue values:\n")
print(customer_revenue.head(10))

print("Calculating top customer revenue contribution\n")

total_revenue = customer_revenue.sum()
top_10_revenue = customer_revenue.head(10).sum()
top_10_percentage = (
    top_10_revenue / total_revenue
) * 100

print(f"Total revenue: {total_revenue:.2f}")
print(f"Top 10 customer revenue: {top_10_revenue:.2f}")
print(f"Top 10 contribution percentage: {top_10_percentage:.2f}%")

print("Calculating customer population size\n")
unique_customers = customer_revenue.shape[0]
print(f"Unique customers: {unique_customers}")

print("Analyzing revenue contribution by country\n")

country_revenue = (
    customer_df
    .groupby("Country")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
)

print("Top country revenue values:\n")
print(country_revenue.head(10))

print("Calculating United Kingdom revenue contribution\n")

uk_revenue = country_revenue.loc["United Kingdom"]
uk_percentage = (
    uk_revenue / total_revenue
) * 100

print(f"United Kingdom revenue: {uk_revenue:.2f}")
print(f"Revenue contribution percentage: {uk_percentage:.2f}%")
