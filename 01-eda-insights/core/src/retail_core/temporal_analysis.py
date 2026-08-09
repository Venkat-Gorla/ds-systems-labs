def add_monthly_aggregation_feature(df):
    df["YearMonth"] = df["InvoiceDate"].dt.to_period("M")
    return df
