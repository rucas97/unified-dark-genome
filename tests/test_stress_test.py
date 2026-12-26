import numpy as np
import pytest

from unified_dark_genome.benchmarks.stress_test import (
    evaluate_condition, run_factorial,
)


def test_condition_is_reproducible():
    kwargs = dict(seed=9, observation_noise=0.08, n_steps=80,
                  edge_probability=0.08, context_specific_fraction=0.25)
    assert evaluate_condition(**kwargs) == evaluate_condition(**kwargs)


def test_factorial_grid_cardinality_and_replicates():
    grid = {
        "observation_noise": (0.02, 0.1),
        "n_steps": (40,),
        "edge_probability": (0.05,),
        "context_specific_fraction": (0.0, 0.5),
    }
    result = run_factorial(seeds=(1, 2), grid=grid)
    assert result["n_conditions"] == 4
    assert result["n_replicates"] == 8
    assert all("auroc" in row for row in result["results"])


def test_factorial_rejects_empty_seed_or_grid():
    with pytest.raises(ValueError):
        run_factorial(seeds=())
    with pytest.raises(ValueError):
        run_factorial(grid={"observation_noise": ()})
