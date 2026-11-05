"""
uv run pytest -s -v
"""

import pandas as pd
from funnel_analysis.create_sample import sample_user_events


def test_sample_user_events():
    df = pd.DataFrame(
        {
            "visitorid": [1, 1, 2, 2, 2, 3],
            "event": [
                "view",
                "addtocart",
                "view",
                "view",
                "transaction",
                "view",
            ],
        }
    )

    sample_size = 2
    sample = sample_user_events(df, sample_size=sample_size, random_seed=42)
    selected_users = set(sample["visitorid"])

    assert len(selected_users) == sample_size

    expected = df[df["visitorid"].isin(selected_users)]
    pd.testing.assert_frame_equal(
        sample.reset_index(drop=True),
        expected.reset_index(drop=True),
    )
