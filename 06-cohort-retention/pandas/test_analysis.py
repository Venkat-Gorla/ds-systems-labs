"""
uv run pytest pandas -v
"""

import pandas as pd
from pandas.testing import assert_series_equal
from analysis import (
    get_user_cohort_month,
    get_cohort_sizes,
    get_monthly_active_users_by_cohort,
)


def test_get_user_cohort_month():
    df = pd.DataFrame({
        "visitorid": [101, 101, 202, 202, 303],
        "timestamp": pd.to_datetime([
            "2015-05-10",
            "2015-07-15",
            "2015-06-05",
            "2015-06-20",
            "2015-08-01",
        ]),
    })

    expected = pd.Series(
        pd.PeriodIndex(
            ["2015-05", "2015-06", "2015-08"],
            freq="M",
        ),
        index=pd.Index([101, 202, 303], name="visitorid"),
        name="timestamp",
    )

    result = get_user_cohort_month(df)
    assert_series_equal(result, expected)


def test_get_cohort_sizes():
    cohorts = pd.Series(
        pd.PeriodIndex(
            ["2015-05", "2015-05", "2015-06", "2015-06", "2015-06", "2015-08"],
            freq="M",
        ),
        index=pd.Index([101, 102, 201, 202, 203, 301], name="visitorid"),
        name="timestamp",
    )

    expected = pd.Series(
        [2, 3, 1],
        index=pd.PeriodIndex(
            ["2015-05", "2015-06", "2015-08"],
            freq="M",
            name="timestamp",
        ),
        name="count",
    )

    result = get_cohort_sizes(cohorts)
    pd.testing.assert_series_equal(result, expected)
