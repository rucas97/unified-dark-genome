import pytest

from unified_dark_genome.benchmarks.mechanisms import (
    classify_arm_means,
    run_mechanism_grid,
    simulate_mechanism_panel,
)


def test_classifier_recovers_idealized_response_patterns():
    variance = 0.01
    n = 100
    assert classify_arm_means(0, 1, 1, 2, variance, n) == "additive"
    assert classify_arm_means(0, 1, 1, 1, variance, n) == "redundant"
    assert classify_arm_means(0, 1, 1, 3, variance, n) == "cooperative"
    assert classify_arm_means(0, 1, 1, 0.25, variance, n) == "antagonistic"


def test_mechanism_panel_is_reproducible_and_balanced():
    result = simulate_mechanism_panel(n_modules=80, seed=17)
    assert result == simulate_mechanism_panel(n_modules=80, seed=17)
    assert set(result["per_class_recall"]) == {
        "additive", "redundant", "cooperative", "antagonistic"
    }
    assert sum(sum(row.values()) for row in result["confusion_matrix"].values()) == 80


def test_more_replication_improves_classification_in_fixed_high_noise_case():
    low = simulate_mechanism_panel(
        n_modules=400, replicates_per_arm=4, noise_sd=1.0, seed=23
    )
    high = simulate_mechanism_panel(
        n_modules=400, replicates_per_arm=64, noise_sd=1.0, seed=23
    )
    assert high["accuracy"] >= low["accuracy"]


def test_mechanism_grid_and_validation():
    result = run_mechanism_grid(
        seeds=(1, 2), replicate_levels=(4, 8), noise_levels=(1.0,)
    )
    assert len(result["results"]) == 4
    with pytest.raises(ValueError):
        simulate_mechanism_panel(n_modules=10)
    with pytest.raises(ValueError):
        classify_arm_means(0, 1, 1, 2, -1, 4)
