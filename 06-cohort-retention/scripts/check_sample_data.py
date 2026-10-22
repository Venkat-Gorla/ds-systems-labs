"""
uv run scripts/check_sample_data.py
"""

from pathlib import Path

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


def main():
    check_sample_data_exists()


if __name__ == "__main__":
    main()
