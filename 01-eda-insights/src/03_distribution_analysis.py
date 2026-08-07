"""
uv run src/03_distribution_analysis.py
"""
import pandas as pd


def add_total_price(df):
    print("Creating transaction-level monetary value feature\n")
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

    print("Sample rows with TotalPrice:\n")
    print(
        df[
            [
                "InvoiceNo",
                "Description",
                "Quantity",
                "UnitPrice",
                "TotalPrice"
            ]
        ].head()
    )


def inspect_largest_transactions(df):
    print("Inspecting largest transaction values\n")
    print(
        df[
            [
                "InvoiceNo",
                "Description",
                "Quantity",
                "UnitPrice",
                "TotalPrice",
                "CustomerID"
            ]
        ]
        .sort_values(by="TotalPrice", ascending=False)
        .head(10)
    )


def create_customer_transaction_subset(df):
    print("Creating customer transaction analysis subset\n")
    customer_df = df[
        (~df["InvoiceNo"].astype(str).str.startswith("C")) &
        (df["CustomerID"].notna())
    ].copy()

    print("Filtered dataset shape:\n")
    print(customer_df.shape)

    return customer_df


def calculate_revenue_by_customer(customer_df):
    print("Aggregating revenue by customer\n")
    customer_revenue = (
        customer_df
        .groupby("CustomerID")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
    )

    print("Top customer revenue values:\n")
    print(customer_revenue.head(10))

    return customer_revenue


def calculate_top_customer_contribution(customer_revenue):
    print("Calculating top customer revenue contribution\n")

    total_revenue = customer_revenue.sum()
    top_10_revenue = customer_revenue.head(10).sum()
    top_10_percentage = (
        top_10_revenue / total_revenue
    ) * 100

    print(f"Total revenue: {total_revenue:.2f}")
    print(f"Top 10 customer revenue: {top_10_revenue:.2f}")
    print(f"Top 10 contribution percentage: {top_10_percentage:.2f}%")


def calculate_customer_population(customer_revenue):
    print("Calculating customer population size\n")
    unique_customers = customer_revenue.shape[0]
    print(f"Unique customers: {unique_customers}")

    return unique_customers


def calculate_revenue_by_country(customer_df):
    print("Analyzing revenue contribution by country\n")
    country_revenue = (
        customer_df
        .groupby("Country")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
    )

    print("Top country revenue values:\n")
    print(country_revenue.head(10))

    return country_revenue


def calculate_uk_revenue_contribution(country_revenue, total_revenue):
    print("Calculating United Kingdom revenue contribution\n")

    uk_revenue = country_revenue.loc["United Kingdom"]
    uk_percentage = (
        uk_revenue / total_revenue
    ) * 100

    print(f"United Kingdom revenue: {uk_revenue:.2f}")
    print(f"Revenue contribution percentage: {uk_percentage:.2f}%")


def main():
    pd.set_option("display.float_format", "{:.2f}".format)
    df = pd.read_excel("data/online_retail.xlsx")

    add_total_price(df)

    print("\n" + "-" * 40)
    print("Analyzing transaction value distribution\n")
    print(df["TotalPrice"].describe())

    print("\n" + "-" * 40)
    inspect_largest_transactions(df)

    print("\n" + "-" * 40)
    customer_df = create_customer_transaction_subset(df)

    print("\n" + "-" * 40)
    customer_revenue = calculate_revenue_by_customer(customer_df)
    total_revenue = customer_revenue.sum()

    print("\n" + "-" * 40)
    calculate_top_customer_contribution(customer_revenue)

    print("\n" + "-" * 40)
    calculate_customer_population(customer_revenue)

    print("\n" + "-" * 40)
    country_revenue = calculate_revenue_by_country(customer_df)

    print("\n" + "-" * 40)
    calculate_uk_revenue_contribution(country_revenue, total_revenue)


if __name__ == "__main__":
    main()
