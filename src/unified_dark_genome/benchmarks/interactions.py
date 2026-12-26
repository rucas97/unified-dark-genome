"""Factorial perturbation benchmark for detecting pairwise regulatory interactions.

The simulator uses a four-arm perturbation design and a difference-in-differences
interaction contrast. It is deliberately minimal: it tests statistical
identifiability of non-additivity, not a biochemical mechanism.
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np


def simulate_pairwise_perturbations(*, n_modules: int = 200,
                                    replicates_per_arm: int = 12,
                                    interaction_fraction: float = 0.25,
                                    interaction_effect: float = 0.8,
                                    main_effect_scale: float = 0.5,
                                    noise_sd: float = 1.0,
                                    seed: int = 7) -> dict:
    """Simulate control, A-only, B-only and A+B arms for independent modules."""
    if n_modules < 1 or replicates_per_arm < 2:
        raise ValueError("Require n_modules >= 1 and replicates_per_arm >= 2")
    if not 0 <= interaction_fraction <= 1:
        raise ValueError("interaction_fraction must be in [0, 1]")
    if interaction_effect < 0 or main_effect_scale < 0 or noise_sd <= 0:
        raise ValueError("Effect scales must be non-negative and noise_sd positive")

    rng = np.random.default_rng(seed)
    has_interaction = rng.random(n_modules) < interaction_fraction
    signs = rng.choice(np.array([-1.0, 1.0]), size=n_modules)
    gamma = has_interaction * signs * interaction_effect
    alpha = rng.normal(0, main_effect_scale, n_modules)
    beta = rng.normal(0, main_effect_scale, n_modules)
    means = np.stack((np.zeros(n_modules), alpha, beta,
                      alpha + beta + gamma), axis=0)
    observations = means[:, :, None] + rng.normal(
        0, noise_sd, (4, n_modules, replicates_per_arm)
    )
    arm_means = observations.mean(axis=2)
    contrast = arm_means[3] - arm_means[1] - arm_means[2] + arm_means[0]
    pooled_variance = observations.var(axis=2, ddof=1).mean(axis=0)
    standard_error = np.sqrt(4.0 * pooled_variance / replicates_per_arm)
    z_score = contrast / np.maximum(standard_error, np.finfo(float).eps)
    detected = np.abs(z_score) >= 1.96

    tp = int(np.sum(detected & has_interaction))
    fp = int(np.sum(detected & ~has_interaction))
    fn = int(np.sum(~detected & has_interaction))
    tn = int(np.sum(~detected & ~has_interaction))
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    specificity = tn / (tn + fp) if tn + fp else None
    sign_accuracy = (
        float(np.mean(np.sign(contrast[has_interaction]) == np.sign(gamma[has_interaction])))
        if has_interaction.any() else None
    )
    return {
        "n_modules": n_modules, "replicates_per_arm": replicates_per_arm,
        "interaction_fraction": interaction_fraction,
        "interaction_effect": interaction_effect, "noise_sd": noise_sd,
        "seed": seed, "tp": tp, "fp": fp, "fn": fn, "tn": tn,
        "precision": precision, "recall": recall, "specificity": specificity,
        "interaction_sign_accuracy": sign_accuracy,
        "mean_absolute_contrast_null": (
            float(np.abs(contrast[~has_interaction]).mean())
            if (~has_interaction).any() else None
        ),
        "mean_absolute_contrast_interacting": (
            float(np.abs(contrast[has_interaction]).mean())
            if has_interaction.any() else None
        ),
    }


def run_interaction_grid(*, seeds: tuple[int, ...] = tuple(range(20)),
                         replicate_levels: tuple[int, ...] = (4, 8, 16, 32),
                         noise_levels: tuple[float, ...] = (0.5, 1.0, 2.0),
                         output: str | None = None) -> dict:
    """Run a fixed grid to quantify power/specificity versus depth and noise."""
    if not seeds or not replicate_levels or not noise_levels:
        raise ValueError("Seeds and grid levels must be non-empty")
    results = []
    for replicates in replicate_levels:
        for noise in noise_levels:
            for seed in seeds:
                results.append(simulate_pairwise_perturbations(
                    replicates_per_arm=replicates, noise_sd=noise, seed=seed
                ))
    result = {
        "experiment": "pairwise_interaction_detection_v0",
        "seeds": list(seeds), "replicate_levels": list(replicate_levels),
        "noise_levels": list(noise_levels), "results": results,
    }
    if output:
        path = Path(output)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(result, indent=2, allow_nan=False) + chr(10),
                        encoding="utf-8")
    return result


if __name__ == "__main__":
    result = run_interaction_grid(output="results/pairwise_interaction_v0.json")
    print(json.dumps({"n_replicates": len(result["results"])}, indent=2))
