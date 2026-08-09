"""
uv run tests_manual/03_distribution_analysis_sample.py
"""

import pandas as pd
from retail_core.distribution_analysis import (
    add_total_price,
    get_customer_transactions,
    calculate_revenue_by_customer,
)
from retail_core.data_quality import get_cancellation_mask


def validate_total_price(df):
    print("Validating TotalPrice calculation\n")

    result = add_total_price(df)

    print("Sample rows:\n")
    print(
        result[
            [
                "Quantity",
                "UnitPrice",
                "TotalPrice",
            ]
        ].head()
    )

    expected_total_price = (
        result["Quantity"] * result["UnitPrice"]
    )

    assert result["TotalPrice"].equals(expected_total_price)

    print("\n✓ TotalPrice is correctly calculated")


def validate_customer_transactions(df):
    print("Validating customer transaction subset\n")

    customer_df = get_customer_transactions(df)

    cancellation_mask = get_cancellation_mask(df)
    expected_mask = (
        ~cancellation_mask
        & df["CustomerID"].notna()
    )

    assert len(customer_df) == expected_mask.sum()
    assert customer_df.index.equals(
        df.index[expected_mask]
    )

    assert customer_df.loc[cancellation_mask].empty
    assert customer_df["CustomerID"].notna().all()

    print(f"Expected customer transaction rows: {expected_mask.sum()}")
    print(f"Actual customer transaction rows:   {len(customer_df)}")
    print("\n✓ Cancellation transactions are excluded")
    print("✓ Rows with missing CustomerID are excluded")
    print("✓ Returned rows match the expected mask")

    return customer_df


def validate_customer_revenue(customer_df):
    print("Validating customer revenue aggregation\n")
    customer_revenue = calculate_revenue_by_customer(customer_df)

    print("Top customer revenue:\n")
    print(customer_revenue.head(5))

    expected_revenue = (
        customer_df
        .groupby("CustomerID")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
    )

    assert customer_revenue.equals(expected_revenue)
    assert customer_revenue.index.is_unique

    unique_customers = customer_revenue.shape[0]
    expected_unique_customers = customer_df["CustomerID"].nunique()
    assert unique_customers == expected_unique_customers

    print("\n✓ Customer revenue aggregation is correct")
    print("✓ Each customer appears only once")
    print("✓ Number of unique customers matches the expected count")


def main():
    df = pd.read_csv("data/online_retail_sample.csv")
    print("Loaded sample dataset")

    print("\n" + "-" * 60)
    validate_total_price(df)

    print("\n" + "-" * 60)
    customer_df = validate_customer_transactions(df)

    print("\n" + "-" * 60)
    validate_customer_revenue(customer_df)


if __name__ == "__main__":
    main()
