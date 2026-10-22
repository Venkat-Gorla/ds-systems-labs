"""
uv run scripts/check_sample_data.py
"""

from pathlib import Path
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = (
    REPO_ROOT
    / "05-funnel-breakdown"
    / "data"
    / "funnel_analysis_sample.csv"
)


def check_sample_data_exists():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Sample CSV not found: {DATA_PATH}")

    print(f"CSV found: {DATA_PATH.name}")
    print(f"File size: {DATA_PATH.stat().st_size:,} bytes")


def load_sample_data():
    return pd.read_csv(DATA_PATH)


def main():
    check_sample_data_exists()
    df = load_sample_data()
    print(f"Rows loaded: {len(df):,}")


if __name__ == "__main__":
    main()
