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


def calculate_revenue_by_customer(customer_df):
    return (
        customer_df
        .groupby("CustomerID")["TotalPrice"]
        .sum()
    )


def calculate_customer_transaction_frequency(customer_df):
    return (
        customer_df.groupby("CustomerID")["InvoiceNo"]
        .nunique()
    )
