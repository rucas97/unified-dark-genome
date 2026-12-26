import numpy as np
import pytest

from unified_dark_genome.benchmarks.integrated_stress import (
    estimate_output_interaction,
    run_integrated_grid,
    simulate_integrated_world,
)


def test_integrated_world_shapes_ground_truth_and_missingness():
    world = simulate_integrated_world(
        n_contexts=2, replicates_per_arm=5, n_steps=12,
        missing_fraction=0.2, seed=9
    )
    assert world["observations"].shape == (4, 2, 5, 12, 5)
    assert world["latent_states"].shape == world["observations"].shape
    assert world["weights"].shape == (2, 5, 5)
    assert np.isnan(world["observations"]).any()
    assert np.isfinite(world["latent_states"]).all()
    assert world["pair_term"] > 0


def test_integrated_world_is_reproducible():
    kwargs = dict(n_contexts=2, replicates_per_arm=4, n_steps=10, seed=18)
    a = simulate_integrated_world(**kwargs)
    b = simulate_integrated_world(**kwargs)
    np.testing.assert_allclose(a["observations"], b["observations"], equal_nan=True)
    np.testing.assert_allclose(a["weights"], b["weights"])


def test_output_interaction_is_estimable_and_finite():
    world = simulate_integrated_world(
        n_contexts=3, replicates_per_arm=20, n_steps=35,
        observation_noise=0.01, process_noise=0.005,
        missing_fraction=0.0, mechanism="cooperative", seed=3
    )
    estimate = estimate_output_interaction(world)
    assert estimate["n_contexts_estimable"] == 3
    assert np.isfinite(estimate["pooled_interaction_contrast"])
    assert estimate["pooled_interaction_contrast"] > 0


def test_additive_and_antagonistic_ground_truth_signs():
    for mechanism, expected in (("additive", 0), ("antagonistic", -1)):
        world = simulate_integrated_world(
            replicates_per_arm=30, n_steps=40, observation_noise=0.01,
            process_noise=0.002, missing_fraction=0.0,
            mechanism=mechanism, seed=5
        )
        estimate = estimate_output_interaction(world)
        observed = estimate["pooled_interaction_contrast"]
        if expected == 0:
            assert abs(observed) < 0.01
        else:
            assert np.sign(observed) == expected


def test_grid_cardinality_and_invalid_inputs():
    result = run_integrated_grid(
        seeds=(1, 2), replicate_levels=(4,), missing_levels=(0.0, 0.2),
        noise_levels=(0.05,), mechanisms=("additive", "cooperative")
    )
    assert len(result["results"]) == 8
    with pytest.raises(ValueError):
        simulate_integrated_world(mechanism="synergy")
    with pytest.raises(ValueError):
        run_integrated_grid(replicate_levels=(1,))
