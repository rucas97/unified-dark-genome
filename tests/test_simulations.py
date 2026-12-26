import numpy as np
import pytest
from unified_dark_genome.simulations import generate_world
from unified_dark_genome.benchmarks.recovery import estimate_weights

def test_world_shapes_and_finite_values():
    w = generate_world(n_nodes=12, n_contexts=2, n_steps=15, seed=11)
    assert w.adjacency.shape == (2, 12, 12)
    assert w.weights.shape == (2, 12, 12)
    assert w.context_drives.shape == (2, 12)
    assert w.latent_states.shape == w.observations.shape == (2, 15, 12)
    assert w.driven_nodes.shape == (12,)
    assert np.isfinite(w.latent_states).all() and np.isfinite(w.observations).all()

def test_generator_is_reproducible():
    a, b = generate_world(seed=123), generate_world(seed=123)
    np.testing.assert_array_equal(a.adjacency, b.adjacency)
    np.testing.assert_allclose(a.weights, b.weights)
    np.testing.assert_allclose(a.context_drives, b.context_drives)
    np.testing.assert_allclose(a.latent_states, b.latent_states)
    np.testing.assert_allclose(a.observations, b.observations)

def test_no_self_edges_and_weights_match_adjacency():
    w = generate_world(n_nodes=18, n_contexts=4, seed=21)
    for c in range(4):
        assert not np.diag(w.adjacency[c]).any()
        assert np.all(w.weights[c][~w.adjacency[c]] == 0.0)

def test_spectral_radius_cap():
    w = generate_world(n_nodes=20, n_contexts=3, seed=5)
    for matrix in w.weights:
        assert max(abs(np.linalg.eigvals(matrix))) <= 0.8500001

def test_recovery_baseline_shape_and_finite():
    w = generate_world(n_nodes=10, n_contexts=2, n_steps=100, seed=4)
    estimate = estimate_weights(w.observations)
    assert estimate.shape == (2, 10, 10)
    assert np.isfinite(estimate).all()
    assert np.all(np.diagonal(estimate, axis1=1, axis2=2) == 0)

@pytest.mark.parametrize("kwargs", [
    {"n_nodes": 1}, {"edge_probability": 1.1},
    {"context_specific_fraction": -0.1}, {"process_noise": -1},
    {"leak": 1}, {"max_weight_radius": 0},
])
def test_invalid_generator_parameters(kwargs):
    with pytest.raises(ValueError):
        generate_world(**kwargs)

def test_baseline_rejects_invalid_input():
    with pytest.raises(ValueError):
        estimate_weights(np.zeros((2, 2)))
