"""Tests for the stats helpers, using made-up numbers with known answers."""

import numpy as np
import pandas as pd

from analysis.stats import MIN_N, bootstrap_ci, compare, rank_biserial, run, verdict


def test_bootstrap_ci_contains_the_mean():
    values = np.array([0, 0, 1, 2, 3, 10, 0, 1, 2, 5], dtype=float)
    low, high = bootstrap_ci(values)
    assert low <= values.mean() <= high


def test_rank_biserial_is_zero_for_identical_groups():
    # For identical groups U is half of n_a * n_b.
    assert rank_biserial(u=50, n_a=10, n_b=10) == 0


def test_small_groups_are_not_tested():
    c = compare("q", "A", np.zeros(5), "B", np.ones(5))
    assert not c.enough_data
    assert c.p_value is None
    assert "Not enough data" in verdict(c)


def test_clear_difference_is_detected():
    rng = np.random.default_rng(0)
    late = rng.exponential(10, MIN_N * 3)
    punctual = rng.exponential(1, MIN_N * 3)
    c = compare("q", "Late", late, "Punctual", punctual)
    assert c.p_value < 0.05
    assert verdict(c).startswith("Late trains are later")


def test_run_asks_three_questions():
    df = pd.DataFrame({
        "delay_min": [0, 1, 2, 3],
        "train_type": ["DART", "Train", "DART", "Train"],
        "is_peak": [True, False, True, False],
        "is_weekend": [False, False, True, True],
        "station_code": ["CNLLY"] * 4,
    })
    assert len(run(df)) == 3
