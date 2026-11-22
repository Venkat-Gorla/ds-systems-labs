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


def calculate_conversion_improvement(group_metrics: pd.DataFrame) -> dict:
    control_rate = group_metrics.loc["control", "conversion_rate"]
    variant_rate = group_metrics.loc["variant", "conversion_rate"]

    absolute_improvement = variant_rate - control_rate
    relative_improvement = absolute_improvement / control_rate

    return {
        "absolute_improvement": absolute_improvement,
        "relative_improvement": relative_improvement,
    }


def display_group_metrics(group_metrics: pd.DataFrame) -> None:
    print("Experiment group metrics:")
    print(
        group_metrics.to_string(
            formatters={
                "total_revenue": "₹{:,.0f}".format,
                "conversion_rate": "{:.2%}".format,
            }
        )
    )


def display_conversion_improvement(improvement: dict) -> None:
    print("\nConversion improvement (Variant vs Control):")
    print(
        f"Absolute improvement: "
        f"{improvement['absolute_improvement'] * 100:.2f} percentage points"
    )
    print(
        f"Relative improvement: "
        f"{improvement['relative_improvement']:.2%}"
    )


if __name__ == "__main__":
    experiment_data = load_experiment_data()

    group_metrics = calculate_group_metrics(experiment_data)
    display_group_metrics(group_metrics)

    improvement = calculate_conversion_improvement(group_metrics)
    display_conversion_improvement(improvement)
