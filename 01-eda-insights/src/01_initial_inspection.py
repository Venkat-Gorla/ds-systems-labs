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
