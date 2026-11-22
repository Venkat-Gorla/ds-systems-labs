"""
uv run 01_evaluate_experiment.py
"""

from pathlib import Path
import pandas as pd

DATA_FILE = Path(__file__).parent / "data" / "checkout_experiment.csv"


def load_experiment_data() -> pd.DataFrame:
    return pd.read_csv(DATA_FILE)


if __name__ == "__main__":
    experiment_data = load_experiment_data()

    print("Experiment data preview:")
    print(experiment_data.head())

    print(f"\nDataset dimensions: {experiment_data.shape}")
