"""
uv run src/01_initial_inspection.py
"""
import pandas as pd


def main():
    df = pd.read_excel("data/online_retail.xlsx")

    print("\n" + "-" * 100)
    print("Printing df shape")
    print(df.shape)

    print("\n" + "-" * 100)
    print("Column names:")
    print(df.columns.tolist())

    print("\n" + "-" * 100)
    print("df info")
    print(df.info())

    print("\n" + "-" * 100)
    print("Printing head rows")
    print(df.head())

    print("\n" + "-" * 100)
    print("Printing sample rows using random_state = 42")
    print(df.sample(5, random_state=42))

    print("\n" + "-" * 100)
    print("Printing Missing Data")
    print(df.isnull().sum().sort_values(ascending=False))

    print("\n" + "-" * 100)
    print("Duplicate Check")
    print(df.duplicated().sum())


if __name__ == "__main__":
    main()
