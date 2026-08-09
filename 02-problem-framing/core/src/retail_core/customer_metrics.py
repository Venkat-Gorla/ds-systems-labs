def calculate_customer_transaction_frequency(df):
    return (
        df.groupby("CustomerID")["InvoiceNo"]
        .nunique()
    )
