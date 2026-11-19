"""
uv run pytest -s -v tests
"""

import numpy as np
import pandas as pd
from pandas.testing import assert_frame_equal
from sampling_core.sampling import draw_sample


def test_draw_sample_reproducibility():
    population = pd.DataFrame({
        "transaction_id": range(1, 101),
        "order_value": range(100, 200)
    })

    sample_size = 20

    sample_1 = draw_sample(
        population, sample_size, np.random.default_rng(42)
    )

    sample_2 = draw_sample(
        population, sample_size, np.random.default_rng(42)
    )

    assert_frame_equal(sample_1, sample_2)
    assert len(sample_1) == sample_size
    assert sample_1["transaction_id"].nunique() == sample_size
