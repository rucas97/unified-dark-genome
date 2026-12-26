import numpy as np
import pytest

from unified_dark_genome.benchmarks.experiment import binary_ranking_metrics, evaluate_seed


def test_perfect_ranking_metrics():
    metrics = binary_ranking_metrics(np.array([1, 0, 1, 0]), np.array([0.9, 0.2, 0.8, 0.1]))
    assert metrics["auroc"] == pytest.approx(1.0)
    assert metrics["average_precision"] == pytest.approx(1.0)


def test_tied_scores_are_handled():
    metrics = binary_ranking_metrics(np.array([1, 0, 1, 0]), np.ones(4))
    assert metrics["auroc"] == pytest.approx(0.5)
    assert metrics["average_precision"] == pytest.approx(0.5)


def test_ranking_metrics_require_matching_finite_arrays():
    with pytest.raises(ValueError):
        binary_ranking_metrics(np.array([1, 0]), np.array([0.1]))
    with pytest.raises(ValueError):
        binary_ranking_metrics(np.array([1, 0]), np.array([np.nan, 0.2]))


def test_one_seed_experiment_is_reproducible_and_complete():
    a = evaluate_seed(17, n_nodes=12, n_contexts=2, n_steps=60)
    b = evaluate_seed(17, n_nodes=12, n_contexts=2, n_steps=60)
    assert a == b
    assert 0 <= a["auroc"] <= 1
    assert 0 <= a["average_precision"] <= 1
    assert a["n_true_edges"] >= 0
