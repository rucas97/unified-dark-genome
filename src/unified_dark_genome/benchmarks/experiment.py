"""Metrics and reproducible multi-seed experiment for synthetic network recovery."""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np

from unified_dark_genome.benchmarks.recovery import estimate_weights
from unified_dark_genome.simulations import generate_world


def binary_ranking_metrics(labels: np.ndarray, scores: np.ndarray) -> dict[str, float]:
    """Compute AUROC and average precision without an sklearn dependency."""
    y = np.asarray(labels, dtype=bool).ravel()
    s = np.asarray(scores, dtype=float).ravel()
    if y.shape != s.shape or not np.isfinite(s).all():
        raise ValueError("labels and finite scores must have matching shapes")
    positives = int(y.sum())
    negatives = int((~y).sum())
    if positives == 0 or negatives == 0:
        return {"auroc": float("nan"), "average_precision": float("nan")}

    order = np.argsort(-s, kind="mergesort")
    sorted_y = y[order]
    tp = np.cumsum(sorted_y)
    fp = np.cumsum(~sorted_y)
    # End each tied-score block together; tie order cannot change the metric.
    group_ends = np.r_[np.flatnonzero(np.diff(s[order]) != 0) + 1, len(s) - 1]
    tp_g, fp_g = tp[group_ends], fp[group_ends]
    tpr = np.r_[0.0, tp_g / positives]
    fpr = np.r_[0.0, fp_g / negatives]
    auroc = float(np.sum(np.diff(fpr) * (tpr[1:] + tpr[:-1]) / 2.0))
    precision = tp_g / np.maximum(tp_g + fp_g, 1)
    recall = tp_g / positives
    previous_recall = np.r_[0.0, recall[:-1]]
    average_precision = float(np.sum((recall - previous_recall) * precision))
    return {"auroc": auroc, "average_precision": average_precision}


def evaluate_seed(seed: int, *, n_nodes: int = 24, n_contexts: int = 3,
                  n_steps: int = 160, edge_probability: float = 0.08,
                  observation_noise: float = 0.08, ridge: float = 0.05) -> dict:
    """Generate one world, fit the baseline, and score edge recovery."""
    world = generate_world(
        n_nodes=n_nodes, n_contexts=n_contexts, n_steps=n_steps,
        edge_probability=edge_probability, observation_noise=observation_noise,
        seed=seed,
    )
    estimate = estimate_weights(world.observations, ridge=ridge)
    ranking = binary_ranking_metrics(world.adjacency, np.abs(estimate))
    true_edges = world.adjacency
    errors = np.abs(estimate[true_edges] - world.weights[true_edges])
    signs = np.sign(estimate[true_edges]) == np.sign(world.weights[true_edges])
    return {
        "seed": seed, **ranking,
        "edge_weight_mae": float(errors.mean()) if errors.size else float("nan"),
        "edge_sign_accuracy": float(signs.mean()) if signs.size else float("nan"),
        "n_true_edges": int(true_edges.sum()), "n_nodes": n_nodes,
        "n_contexts": n_contexts, "n_steps": n_steps,
        "observation_noise": observation_noise, "ridge": ridge,
    }


def run_experiment(*, seeds: tuple[int, ...] = tuple(range(20)),
                   output: str | None = None) -> dict:
    """Run a fixed-seed benchmark and summarize across independent worlds."""
    if not seeds:
        raise ValueError("At least one seed is required")
    rows = [evaluate_seed(seed) for seed in seeds]
    metric_names = ("auroc", "average_precision", "edge_weight_mae", "edge_sign_accuracy")
    summary = {}
    for name in metric_names:
        values = np.asarray([row[name] for row in rows], dtype=float)
        finite = values[np.isfinite(values)]
        if finite.size == 0:
            summary[name] = {"mean": None, "sd": None, "n": 0}
        else:
            summary[name] = {
                "mean": float(finite.mean()),
                "sd": float(finite.std(ddof=1)) if finite.size > 1 else 0.0,
                "n": int(finite.size),
            }
    result = {"experiment": "synthetic_network_recovery_v0", "n_replicates": len(rows),
              "summary": summary, "replicates": rows}
    if output:
        destination = Path(output)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(result, indent=2, allow_nan=False) + chr(10),\n                               encoding="utf-8")
    return result


if __name__ == "__main__":
    result = run_experiment(output="results/synthetic_recovery_v0.json")
    print(json.dumps(result["summary"], indent=2, allow_nan=False))
