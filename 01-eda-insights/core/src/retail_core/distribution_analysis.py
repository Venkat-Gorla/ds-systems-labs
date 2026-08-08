from .data_quality import get_cancellation_mask


def add_total_price(df):
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]
    return df


def get_customer_transactions(df):
    cancellation_mask = get_cancellation_mask(df)

    return df[
        (~cancellation_mask)
        & (df["CustomerID"].notna())
    ].copy()
