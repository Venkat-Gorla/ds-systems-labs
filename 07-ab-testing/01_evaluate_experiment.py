"""
uv run 01_evaluate_experiment.py
"""

from pathlib import Path
import pandas as pd

DATA_FILE = Path(__file__).parent / "data" / "checkout_experiment.csv"


def load_experiment_data() -> pd.DataFrame:
    return pd.read_csv(DATA_FILE)


def calculate_group_metrics(experiment_data: pd.DataFrame) -> pd.DataFrame:
    group_metrics = (
        experiment_data
        .groupby("experiment_group")
        .agg(
            checkout_attempts=("customer_id", "count"),
            purchases=("order_value", lambda values: (values > 0).sum()),
            total_revenue=("order_value", "sum"),
        )
    )

    group_metrics["conversion_rate"] = (
        group_metrics["purchases"] / group_metrics["checkout_attempts"]
    )

    return group_metrics


def display_group_metrics(group_metrics: pd.DataFrame) -> None:
    print("\nExperiment group metrics:")
    print(
        group_metrics.to_string(
            formatters={
                "total_revenue": "₹{:,.0f}".format,
                "conversion_rate": "{:.2%}".format,
            }
        )
    )


if __name__ == "__main__":
    experiment_data = load_experiment_data()

    print("Experiment data preview:")
    print(experiment_data.head())

    print(f"\nDataset dimensions: {experiment_data.shape}")

    group_metrics = calculate_group_metrics(experiment_data)
    display_group_metrics(group_metrics)
