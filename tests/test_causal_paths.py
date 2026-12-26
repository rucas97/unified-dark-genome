import numpy as np
import pytest

from unified_dark_genome.benchmarks.causal_paths import (
    decompose_perturbation_paths, make_chain_network,
)


def test_chain_separates_direct_and_indirect_effects():
    weights = make_chain_network(first_edge=0.4, second_edge=0.5)
    result = decompose_perturbation_paths(weights, source=0)
    assert result["direct_effect"][1] == pytest.approx(0.4)
    assert result["direct_effect"][2] == pytest.approx(0.0)
    assert result["indirect_effect"][2] == pytest.approx(0.2)
    assert result["total_response"][2] == pytest.approx(0.2)


def test_total_equals_source_plus_direct_plus_indirect():
    weights = make_chain_network()
    result = decompose_perturbation_paths(weights, source=0, perturbation=2.0)
    reconstructed = (
        np.eye(3)[0] * 2.0 + result["direct_effect"] + result["indirect_effect"]
    )
    assert result["total_response"] == pytest.approx(reconstructed)


def test_rejects_unstable_or_invalid_networks():
    with pytest.raises(ValueError):
        decompose_perturbation_paths(np.array([[0.0, 2.0], [2.0, 0.0]]), source=0)
    with pytest.raises(ValueError):
        decompose_perturbation_paths(np.eye(3), source=3)
