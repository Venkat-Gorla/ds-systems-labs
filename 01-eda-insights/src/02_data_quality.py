"""
uv run src/02_data_quality.py
"""
import pandas as pd


df = pd.read_excel("data/online_retail.xlsx")

print("Cancellation Analysis — Identifying invoices starting with 'C'")
cancellations_df = df[
    df["InvoiceNo"].astype(str).str.startswith("C")
]

print("\nSample cancellation rows:")
print(cancellations_df.head())

print("\nCancellation transaction count:")
print(len(cancellations_df))

print("Checking quantity behavior for cancellation transactions\n")
print(cancellations_df["Quantity"].describe())

# this check is actually not needed but doing it anyways. The previous result
# already tells us all cancellation transactions have quantity < 0
print("Checking whether cancellation transactions contain positive quantities\n")
print(cancellations_df[cancellations_df["Quantity"] > 0])

print("Checking for negative quantities outside cancellation transactions\n")
negative_non_cancel_df = df[
    (df["Quantity"] < 0)
    & (~df["InvoiceNo"].astype(str).str.startswith("C"))
]

print(negative_non_cancel_df.head())

print("\nCount:")
print(len(negative_non_cancel_df))

print("Checking whether non-cancellation negative rows consistently have missing CustomerID\n")
print(
    negative_non_cancel_df["CustomerID"].isnull().value_counts()
)

print("\nChecking UnitPrice distribution\n")
print(
    negative_non_cancel_df["UnitPrice"].describe()
)

print("Checking whether zero-priced rows extend beyond the identified anomaly group\n")
zero_price_df = df[df["UnitPrice"] == 0]

print(zero_price_df.head())

print("\nCount:")
print(len(zero_price_df))

print("Checking CustomerID behavior for zero-priced rows\n")

print(
    zero_price_df["CustomerID"].isnull().value_counts()
)

print("Inspecting zero-priced rows with valid CustomerID\n")

zero_price_valid_customer_id_df = zero_price_df[
    zero_price_df["CustomerID"].notnull()
]

print(zero_price_valid_customer_id_df.head(10))
