"""
This file is for local testing using uv, it is the same as the one in the notebooks folder
uv run sandbox/02_data_quality.py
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

"""- Cancellation transactions consistently contain negative quantities.
- No cancellation records with positive quantities were observed.
- Invoice-level cancellation semantics appear operationally reliable.
"""

print("Checking for negative quantities outside cancellation transactions\n")

negative_non_cancel_df = df[
    (df["Quantity"] < 0)
    & (~df["InvoiceNo"].astype(str).str.startswith("C"))
]

print(negative_non_cancel_df.head())

print("\nCount:")
print(len(negative_non_cancel_df))

"""- Negative quantities are not exclusively associated with cancellation invoices.
- A subset of non-cancellation rows contains:
  - negative quantities
  - missing descriptions
  - missing customer identifiers
  - zero unit prices
- These anomalies appear structurally correlated rather than randomly distributed.
- The affected rows may represent operational adjustments, reconciliations, or internal system activity rather than customer transactions.
"""

print("Checking whether non-cancellation negative rows consistently have missing CustomerID\n")

print(
    negative_non_cancel_df["CustomerID"].isnull().value_counts()
)

print("\nChecking UnitPrice distribution\n")

print(
    negative_non_cancel_df["UnitPrice"].describe()
)

"""- Non-cancellation rows with negative quantities form a highly consistent anomaly group.
- These records uniformly contain:
  - missing CustomerID
  - zero UnitPrice
  - negative quantities
- The pattern strongly suggests operational or system-generated adjustment activity rather than customer-facing transactions.
- Missingness within the dataset appears at least partially structured rather than random.
"""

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

"""- Zero-priced rows do not represent a single operational scenario.
- Most zero-priced rows are associated with:
  - missing customer identifiers
  - missing descriptions
  - operationally anomalous behavior
- A smaller subset contains:
  - valid customers
  - valid product descriptions
  - positive quantities
- These rows may represent legitimate business cases such as promotional or bundled items.
- Transaction interpretation depends heavily on surrounding contextual signals rather than isolated field values.

## Reflection

This investigation focused on understanding transactional integrity and anomaly behavior before performing broader exploratory analysis.

Several operational patterns emerged:

- cancellation invoices consistently aligned with negative quantities
- structured anomaly groups existed outside standard cancellation flows
- missingness appeared partially systematic rather than random
- zero-priced rows represented multiple operational scenarios rather than a single anomaly type

The dataset appears operationally realistic, containing overlapping business processes and context-dependent transaction semantics.

The analysis reinforced the importance of:
- validating assumptions directly
- avoiding premature cleaning
- interpreting anomalies using surrounding context rather than isolated fields
"""
