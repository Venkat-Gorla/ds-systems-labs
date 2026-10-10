"""
uv run pytest -s -v
"""

from funnel_analysis.create_sample import has_ordered_events


def test_has_ordered_events():
    ordered_events = ["view", "view", "addtocart", "transaction"]

    assert has_ordered_events(
        ordered_events, ["view", "addtocart"]
    )


def test_has_ordered_events_allows_intervening_events():
    ordered_events = ["view", "transaction", "addtocart"]

    assert has_ordered_events(
        ordered_events, ["view", "addtocart"]
    )


def test_has_ordered_events_full_funnel():
    ordered_events = ["view", "addtocart", "transaction"]

    assert has_ordered_events(
        ordered_events, ["view", "addtocart", "transaction"]
    )


def test_has_ordered_events_rejects_wrong_full_funnel_order():
    ordered_events = ["view", "transaction", "addtocart"]

    assert not has_ordered_events(
        ordered_events, ["view", "addtocart", "transaction"]
    )
