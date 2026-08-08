def get_cancellation_mask(df):
    return (
        df["InvoiceNo"].astype(str).str.startswith("C")
    )


def get_cancellations(df):
    return df[get_cancellation_mask(df)]


def get_non_cancellation_negative_quantity(df):
    cancellation_mask = get_cancellation_mask(df)

    return df[
        (~cancellation_mask)
        & (df["Quantity"] < 0)
    ]
