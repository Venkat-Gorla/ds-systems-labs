def add_monthly_aggregation_feature(df):
    df["YearMonth"] = df["InvoiceDate"].dt.to_period("M")
    return df


def calculate_monthly_revenue(df):
    monthly_revenue = (
        df.groupby("YearMonth")["TotalPrice"]
        .sum()
    )

    return monthly_revenue
