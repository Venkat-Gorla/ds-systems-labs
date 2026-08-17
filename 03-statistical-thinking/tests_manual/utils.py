import pandas as pd

from retail_core.customer_metrics import (
    add_total_price,
    get_customer_transactions,
    add_customer_metrics,
    assign_customer_frequency_group,
)


def load_customer_sample(file_path: str) -> pd.DataFrame:
    """Load and prepare the Lab 03 customer-level sample data."""
    raw_df = pd.read_csv(file_path)
    raw_df = add_total_price(raw_df)

    customer_df = get_customer_transactions(raw_df)
    customer_df = add_customer_metrics(customer_df)
    customer_df = assign_customer_frequency_group(customer_df)

    return customer_df
