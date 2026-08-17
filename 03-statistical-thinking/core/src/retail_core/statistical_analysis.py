import pandas as pd


def calculate_mean_difference(
    low_values: pd.Series,
    high_values: pd.Series,
) -> float:
    return low_values.mean() - high_values.mean()
