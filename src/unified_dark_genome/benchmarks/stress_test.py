"""Factorial stress test for synthetic network recovery.

Runs a prespecified grid over noise, trajectory length, graph density, and
context-specific edge fraction. Each condition is replicated across fixed
seeds. Results are descriptive synthetic benchmarks, not biological evidence.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path
import numpy as np

from unified_dark_genome.benchmarks.experiment import binary_ranking_metrics
from unified_dark_genome.benchmarks.recovery import estimate_weights
from unified_dark_genome.simulations import generate_world


DEFAULT_GRID = {
    "observation_noise": (0.02, 0.08, 0.20),
    "n_steps": (60, 160),
    "edge_probability": (0.04, 0.12),
    "context_specific_fraction": (0.0, 0.50),
}


def evaluate_condition(*, seed: int, observation_noise: float, n_steps: int,
                       edge_probability: float, context_specific_fraction: float,
                       n_nodes: int = 24, n_contexts: int = 3,
                       ridge: float = 0.05) -> dict:
    world = generate_world(
        n_nodes=n_nodes, n_contexts=n_contexts, n_steps=n_steps,
        edge_probability=edge_probability,
        context_specific_fraction=context_specific_fraction,
        observation_noise=observation_noise, seed=seed,
    )
    estimate = estimate_weights(world.observations, ridge=ridge)
    metrics = binary_ranking_metrics(world.adjacency, np.abs(estimate))
    edge_mask = world.adjacency
    errors = np.abs(estimate[edge_mask] - world.weights[edge_mask])
    sign_accuracy = (
        float((np.sign(estimate[edge_mask]) == np.sign(world.weights[edge_mask])).mean())
        if edge_mask.any() else None
    )
    return {
        "seed": seed, "observation_noise": observation_noise,
        "n_steps": n_steps, "edge_probability": edge_probability,
        "context_specific_fraction": context_specific_fraction,
        "n_true_edges": int(edge_mask.sum()),
        "auroc": metrics["auroc"] if np.isfinite(metrics["auroc"]) else None,
        "average_precision": (
            metrics["average_precision"]
            if np.isfinite(metrics["average_precision"]) else None
        ),
        "edge_weight_mae": float(errors.mean()) if errors.size else None,
        "edge_sign_accuracy": sign_accuracy,
    }


def run_factorial(*, seeds: tuple[int, ...] = tuple(range(10)),
                  grid: dict | None = None, output: str | None = None) -> dict:
    if not seeds:
        raise ValueError("At least one seed is required")
    levels = DEFAULT_GRID if grid is None else grid
    required = tuple(DEFAULT_GRID)
    if set(levels) != set(required) or any(not levels[k] for k in required):
        raise ValueError(f"grid must define non-empty levels for {required}")
    conditions = list(itertools.product(*(levels[k] for k in required)))
    rows = []
    for values in conditions:
        params = dict(zip(required, values))
        for seed in seeds:
            rows.append(evaluate_condition(seed=seed, **params))
    result = {
        "experiment": "synthetic_network_recovery_factorial_v0",
        "seeds": list(seeds), "grid": {k: list(v) for k, v in levels.items()},
        "n_conditions": len(conditions), "n_replicates": len(rows),
        "results": rows,
    }
    if output:
        destination = Path(output)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n",
                               encoding="utf-8")
    return result


if __name__ == "__main__":
    result = run_factorial(output="results/synthetic_factorial_v0.json")
    print(json.dumps({
        "n_conditions": result["n_conditions"],
        "n_replicates": result["n_replicates"],
    }, indent=2))
