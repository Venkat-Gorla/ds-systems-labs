import pandas as pd
from scipy import stats


def calculate_mean_difference(
    group_a_values: pd.Series,
    group_b_values: pd.Series,
) -> float:
    return group_a_values.mean() - group_b_values.mean()


def calculate_mean_difference_confidence_interval(
    group_a_values: pd.Series,
    group_b_values: pd.Series,
    confidence_level: float = 0.95,
) -> tuple[float, float]:
    result = stats.ttest_ind(
        group_a_values,
        group_b_values,
        equal_var=False,
    )

    confidence_interval = result.confidence_interval(
        confidence_level=confidence_level,
    )

    return (
        confidence_interval.low,
        confidence_interval.high,
    )


def calculate_mean_difference_p_value(
    group_a_values: pd.Series,
    group_b_values: pd.Series,
) -> float:
    result = stats.ttest_ind(
        group_a_values,
        group_b_values,
        equal_var=False,
    )

    return float(result.pvalue)


def calculate_cohens_d(
    group_a_values: pd.Series,
    group_b_values: pd.Series,
) -> float:
    group_a_mean = group_a_values.mean()
    group_b_mean = group_b_values.mean()

    pooled_standard_deviation = (
        (
            (len(group_a_values) - 1) * group_a_values.var(ddof=1)
            + (len(group_b_values) - 1) * group_b_values.var(ddof=1)
        )
        / (len(group_a_values) + len(group_b_values) - 2)
    ) ** 0.5

    return (group_a_mean - group_b_mean) / pooled_standard_deviation
