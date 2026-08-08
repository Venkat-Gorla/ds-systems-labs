"""
uv run src/02_data_quality.py
"""
import pandas as pd


def calculate_cancellations(df):
    print("Cancellation Analysis — Identifying invoices starting with 'C'")
    cancellations_df = df[
        df["InvoiceNo"].astype(str).str.startswith("C")
    ]

    print("\nSample cancellation rows:")
    print(cancellations_df.head())

    print("\nCancellation transaction count:")
    print(len(cancellations_df))

    return cancellations_df


def inspect_cancellations_quantity_behavior(cancellations_df):
    print("Checking quantity behavior for cancellation transactions\n")
    print(cancellations_df["Quantity"].describe())

    print("\nChecking whether cancellation transactions contain positive quantities\n")
    print(cancellations_df[cancellations_df["Quantity"] > 0])


def get_non_cancellation_negative_quantity(df):
    negative_non_cancel_df = df[
        (df["Quantity"] < 0)
        & (~df["InvoiceNo"].astype(str).str.startswith("C"))
    ]

    return negative_non_cancel_df


def inspect_non_cancellation_negative_quantity_behavior(negative_non_cancel_df):
    print("Checking for negative quantities outside cancellation transactions\n")
    print(negative_non_cancel_df.head())

    print("\nCount:")
    print(len(negative_non_cancel_df))

    print("\nChecking whether non-cancellation negative rows consistently have missing CustomerID\n")
    print(
        negative_non_cancel_df["CustomerID"].isnull().value_counts()
    )

    print("\nChecking UnitPrice distribution\n")
    print(
        negative_non_cancel_df["UnitPrice"].describe()
    )


def inspect_zero_price_behavior(zero_price_df):
    print("Checking whether zero-priced rows extend beyond the identified anomaly group\n")
    print(zero_price_df.head())

    print("\nCount:")
    print(len(zero_price_df))

    print("\nChecking whether zero-priced rows consistently have missing CustomerID\n")
    print(
        zero_price_df["CustomerID"].isnull().value_counts()
    )


def get_zero_price_valid_customer_id_rows(zero_price_df):
    zero_price_valid_customer_id_df = zero_price_df[
        zero_price_df["CustomerID"].notnull()
    ]

    return zero_price_valid_customer_id_df


def main():
    df = pd.read_excel("data/online_retail.xlsx")

    cancellations_df = calculate_cancellations(df)

    print("\n" + "-" * 100)
    inspect_cancellations_quantity_behavior(cancellations_df)

    negative_non_cancel_df = get_non_cancellation_negative_quantity(df)

    print("\n" + "-" * 100)
    inspect_non_cancellation_negative_quantity_behavior(negative_non_cancel_df)

    zero_price_df = df[df["UnitPrice"] == 0]

    print("\n" + "-" * 100)
    inspect_zero_price_behavior(zero_price_df)

    zero_price_valid_customer_id_df = get_zero_price_valid_customer_id_rows(
        zero_price_df)

    print("\n" + "-" * 100)
    print("Inspecting zero-priced rows with valid CustomerID\n")
    print(zero_price_valid_customer_id_df.head(10))


if __name__ == "__main__":
    main()
