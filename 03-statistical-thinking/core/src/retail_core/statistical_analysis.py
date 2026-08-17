import pandas as pd
from scipy import stats


def calculate_mean_difference(
    low_values: pd.Series,
    high_values: pd.Series,
) -> float:
    return low_values.mean() - high_values.mean()


def calculate_mean_difference_confidence_interval(
    low_values: pd.Series,
    high_values: pd.Series,
    confidence_level: float = 0.95,
) -> tuple[float, float]:
    result = stats.ttest_ind(
        low_values,
        high_values,
        equal_var=False,
    )

    confidence_interval = result.confidence_interval(
        confidence_level=confidence_level,
    )

    return (
        confidence_interval.low,
        confidence_interval.high,
    )
