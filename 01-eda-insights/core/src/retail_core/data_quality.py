def get_cancellation_mask(df):
    return (
        df["InvoiceNo"].astype(str).str.startswith("C")
    )


def get_cancellations(df):
    return df[get_cancellation_mask(df)]
