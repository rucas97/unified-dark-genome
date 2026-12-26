import numpy as np
import pytest

from unified_dark_genome.simulations import generate_world


def test_world_shapes_and_finite_values():
    world = generate_world(n_nodes=12, n_contexts=2, n_steps=15, seed=11)
    assert world.adjacency.shape == (2, 12, 12)
    assert world.weights.shape == (2, 12, 12)
    assert world.latent_states.shape == (2, 15, 12)
    assert world.observations.shape == (2, 15, 12)
    assert world.active_nodes.shape == (12,)
    assert np.isfinite(world.latent_states).all()
    assert np.isfinite(world.observations).all()


def test_generator_is_reproducible():
    a = generate_world(seed=123)
    b = generate_world(seed=123)
    np.testing.assert_array_equal(a.adjacency, b.adjacency)
    np.testing.assert_allclose(a.weights, b.weights)
    np.testing.assert_allclose(a.latent_states, b.latent_states)
    np.testing.assert_allclose(a.observations, b.observations)


def test_generator_rejects_invalid_dimensions():
    with pytest.raises(ValueError):
        generate_world(n_nodes=1)
