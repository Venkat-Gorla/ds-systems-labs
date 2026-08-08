import pandas as pd

df = pd.read_excel("online_retail.xlsx")

print("Printing df shape")
print(df.shape)

print("Column names:")
print(df.columns.tolist())

print("df info")
print(df.info())

print("Printing head rows")
print(df.head())

print("\nPrinting sample rows using random_state = 42")
print(df.sample(5, random_state=42))

print("Printing Missing Data")
print(df.isnull().sum().sort_values(ascending=False))

print("Duplicate Check")
print(df.duplicated().sum())

"""## Initial Observations

- Dataset contains ~542K transactional line-item records across 8 fields.
- Schema is operationally oriented and includes transaction, product, customer, temporal, and geographic dimensions.
- Dataset grain appears to be line-item level rather than invoice-level.
- `InvoiceDate` is already correctly parsed as datetime, reducing early preprocessing overhead.
- `CustomerID` contains substantial missingness (~25%), which may materially affect customer-level analysis.
- Missing `Description` values are relatively small in number but may indicate operational edge cases or non-standard transactions.
- Dataset appears denormalized, with transactional and customer context repeated across rows.
- Exact duplicate rows exist (~5.2K) and require further investigation before determining whether they represent ingestion artifacts or legitimate operational behavior.
- Initial samples appear operationally realistic with no obvious corruption or formatting issues.
- Country distribution appears heavily concentrated toward the United Kingdom, though this requires formal validation.
- Dataset quality appears imperfect but structurally usable for exploratory and segmentation analysis.
"""
