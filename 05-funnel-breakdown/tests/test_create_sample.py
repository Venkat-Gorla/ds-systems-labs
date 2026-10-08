"""
uv run pytest -s -v
uv run pytest -q
"""

from funnel_analysis.create_sample import has_ordered_funnel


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
