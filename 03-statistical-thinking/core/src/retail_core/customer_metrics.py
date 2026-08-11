import pandas as pd


def add_total_price(df):
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]
    return df


def get_cancellation_mask(df):
    return (
        df["InvoiceNo"].astype(str).str.startswith("C")
    )


def get_customer_transactions(df):
    cancellation_mask = get_cancellation_mask(df)

    return df[
        (~cancellation_mask)
        & (df["CustomerID"].notna())
    ].copy()


def calculate_customer_transaction_frequency(customer_df):
    return (
        customer_df.groupby("CustomerID")["InvoiceNo"]
        .nunique()
    )


def calculate_customer_average_transaction_value(customer_df):
    invoice_revenue = (
        customer_df
        .groupby(["CustomerID", "InvoiceNo"])["TotalPrice"]
        .sum()
    )

    return invoice_revenue.groupby("CustomerID").mean()


def add_customer_metrics(customer_df):
    transaction_frequency = calculate_customer_transaction_frequency(
        customer_df
    )
    average_transaction_value = (
        calculate_customer_average_transaction_value(customer_df)
    )

    return pd.DataFrame(
        {
            "TransactionFrequency": transaction_frequency,
            "AverageTransactionValue": average_transaction_value,
        }
    )
