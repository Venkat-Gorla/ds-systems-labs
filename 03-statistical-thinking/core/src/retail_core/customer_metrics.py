import pandas as pd


def add_total_price(df):
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]
    return df


def get_customer_transactions(df):
    cancellation_mask = df["InvoiceNo"].astype(str).str.startswith("C")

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


def assign_customer_frequency_group(customer_df):
    customer_df["FrequencyGroup"] = (
        customer_df["TransactionFrequency"]
        .apply(lambda x: "Low" if x <= 2 else "High")
    )

    return customer_df


def calculate_frequency_group_summary(customer_df):
    return (
        customer_df
        .groupby("FrequencyGroup")["AverageTransactionValue"]
        .mean()
    )


def calculate_frequency_group_statistics(customer_df):
    return (
        customer_df
        .groupby("FrequencyGroup")["AverageTransactionValue"]
        .agg(["count", "mean", "median"])
    )


def calculate_frequency_group_standard_deviation(customer_df):
    return (
        customer_df
        .groupby("FrequencyGroup")["AverageTransactionValue"]
        .std()
    )
