"""
uv run pytest -s -v
uv run pytest -q
"""

import pandas as pd
from funnel_analysis.create_sample import (
    has_ordered_funnel,
    get_time_ordered_user_item_events,
    find_users_with_ordered_funnel,
    get_ordered_funnel_user_events,
    count_ordered_funnels_per_user,
)


def test_has_ordered_funnel():
    assert has_ordered_funnel(
        ["view", "view", "addtocart", "transaction"]
    )

    assert has_ordered_funnel(
        ["view", "addtocart", "view", "transaction"]
    )

    assert not has_ordered_funnel(
        ["transaction", "view", "addtocart"]
    )

    assert not has_ordered_funnel(
        ["view", "transaction", "addtocart"]
    )

    assert not has_ordered_funnel(
        ["view", "addtocart"]
    )


def test_get_time_ordered_user_item_events():
    bucket_events = pd.DataFrame(
        {
            "visitorid": [1, 1, 1, 1, 2],
            "itemid": [10, 10, 10, 10, 20],
            "timestamp": [300, 100, 400, 200, 100],
            "event": [
                "addtocart",
                "view",
                "transaction",
                "view",
                "view",
            ],
        }
    )

    result = get_time_ordered_user_item_events(bucket_events)

    assert result == {
        (1, 10): [
            "view",
            "view",
            "addtocart",
            "transaction",
        ],
        (2, 20): ["view"],
    }


def test_find_users_with_ordered_funnel():
    bucket_events = pd.DataFrame(
        {
            "visitorid": [
                1, 1, 1,
                1, 1, 1,
                2, 2, 2,
                3, 3, 3,
            ],
            "itemid": [
                10, 10, 10,
                20, 20, 20,
                30, 30, 30,
                40, 40, 40,
            ],
            "timestamp": [
                100, 200, 300,
                100, 200, 300,
                100, 200, 300,
                100, 200, 300,
            ],
            "event": [
                "view", "addtocart", "transaction",
                "view", "addtocart", "transaction",
                "view", "transaction", "addtocart",
                "view", "addtocart", "view",
            ],
        }
    )

    result = find_users_with_ordered_funnel(bucket_events)

    assert result == {1}


def test_get_ordered_funnel_user_events():
    df = pd.DataFrame(
        [
            # User 1: valid funnel
            {"visitorid": 1, "itemid": 100, "timestamp": 1, "event": "view"},
            {"visitorid": 1, "itemid": 100, "timestamp": 2, "event": "addtocart"},
            {"visitorid": 1, "itemid": 100, "timestamp": 3, "event": "transaction"},
            {"visitorid": 1, "itemid": 200, "timestamp": 4, "event": "view"},

            # User 2: has all event types, but no valid same-item funnel
            {"visitorid": 2, "itemid": 100, "timestamp": 1, "event": "view"},
            {"visitorid": 2, "itemid": 100, "timestamp": 2, "event": "addtocart"},
            {"visitorid": 2, "itemid": 200, "timestamp": 3, "event": "transaction"},
        ]
    )

    user_buckets = {
        1: "view_addtocart_transaction",
        2: "view_addtocart_transaction",
    }

    result = get_ordered_funnel_user_events(
        df,
        user_buckets,
    )

    assert set(result["visitorid"]) == {1}
    assert len(result) == 4
    assert result["selection_bucket"].eq(
        "view_addtocart_transaction"
    ).all()
    assert result["ordered_funnel"].all()


def test_count_ordered_funnels_per_user():
    df = pd.DataFrame(
        [
            # User 1: two qualifying items
            {"visitorid": 1, "itemid": 100, "timestamp": 1, "event": "view"},
            {"visitorid": 1, "itemid": 100, "timestamp": 2, "event": "addtocart"},
            {"visitorid": 1, "itemid": 100, "timestamp": 3, "event": "transaction"},
            {"visitorid": 1, "itemid": 200, "timestamp": 4, "event": "view"},
            {"visitorid": 1, "itemid": 200, "timestamp": 5, "event": "addtocart"},
            {"visitorid": 1, "itemid": 200, "timestamp": 6, "event": "transaction"},

            # User 2: one qualifying item
            {"visitorid": 2, "itemid": 300, "timestamp": 1, "event": "view"},
            {"visitorid": 2, "itemid": 300, "timestamp": 2, "event": "addtocart"},
            {"visitorid": 2, "itemid": 300, "timestamp": 3, "event": "transaction"},

            # User 3: no qualifying journey; transaction happens first
            {"visitorid": 3, "itemid": 400, "timestamp": 1, "event": "transaction"},
            {"visitorid": 3, "itemid": 400, "timestamp": 2, "event": "view"},
            {"visitorid": 3, "itemid": 400, "timestamp": 3, "event": "addtocart"},
        ]
    )

    result = count_ordered_funnels_per_user(df)

    assert result == {1: 2, 2: 1}
