def get_cancellations(df):
    return df[
        df["InvoiceNo"].astype(str).str.startswith("C")
    ]
