"""
uv run pytest sql -v
"""

import pandas as pd
from data_preparation import create_user_monthly_activity


def test_create_user_monthly_activity():
    events = pd.DataFrame({
        "visitorid": [1, 1, 1, 1, 2, 2],
        "timestamp": [
            1433116800000,  # June 2015
            1433203200000,  # June 2015, duplicate month
            1435708800000,  # July 2015
            1435708800000,  # July 2015, duplicate month
            1435708800000,  # July 2015
            1438387200000,  # August 2015
        ],
        "activity_month": [
            "2015-06",
            "2015-06",
            "2015-07",
            "2015-07",
            "2015-07",
            "2015-08",
        ],
    })
    original_events = events.copy(deep=True)

    result = create_user_monthly_activity(events)

    expected = pd.DataFrame({
        "visitorid": [1, 1, 2, 2],
        "cohort_month": [
            "2015-06",
            "2015-06",
            "2015-07",
            "2015-07",
        ],
        "activity_month": [
            "2015-06",
            "2015-07",
            "2015-07",
            "2015-08",
        ],
    })

    pd.testing.assert_frame_equal(result, expected)
    pd.testing.assert_frame_equal(events, original_events)
