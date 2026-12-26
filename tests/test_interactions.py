import numpy as np
import pytest

from unified_dark_genome.benchmarks.interactions import (
    run_interaction_grid, simulate_pairwise_perturbations,
)


def test_interaction_simulation_is_reproducible():
    kwargs = dict(n_modules=80, replicates_per_arm=10, seed=13)
    assert simulate_pairwise_perturbations(**kwargs) == simulate_pairwise_perturbations(**kwargs)


def test_no_interactions_produces_no_true_positives():
    result = simulate_pairwise_perturbations(
        n_modules=100, interaction_fraction=0.0, seed=2
    )
    assert result["tp"] == 0
    assert result["fn"] == 0


def test_more_replicates_improve_detection_in_high_signal_setting():
    low = simulate_pairwise_perturbations(
        n_modules=1000, replicates_per_arm=4, interaction_fraction=0.5,
        interaction_effect=1.5, noise_sd=1.0, seed=22
    )
    high = simulate_pairwise_perturbations(
        n_modules=1000, replicates_per_arm=40, interaction_fraction=0.5,
        interaction_effect=1.5, noise_sd=1.0, seed=22
    )
    assert high["recall"] >= low["recall"]


def test_grid_size_and_invalid_parameters():
    result = run_interaction_grid(
        seeds=(1, 2), replicate_levels=(4, 8), noise_levels=(1.0,)
    )
    assert len(result["results"]) == 4
    with pytest.raises(ValueError):
        simulate_pairwise_perturbations(replicates_per_arm=1)

from unified_dark_genome.benchmarks.interactions import benjamini_hochberg


def test_bh_q_values_and_rejections():
    result = benjamini_hochberg(np.array([0.001, 0.01, 0.03, 0.8]), alpha=0.05)
    assert result["rejected"].tolist() == [True, True, True, False]
    assert result["q_values"] == pytest.approx([0.004, 0.02, 0.04, 0.8])


def test_bh_rejects_invalid_p_values():
    with pytest.raises(ValueError):
        benjamini_hochberg(np.array([0.1, 1.2]))
