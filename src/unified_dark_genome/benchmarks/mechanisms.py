"""Synthetic mechanism-discrimination benchmark for two-element perturbations.

The four classes are operational response patterns, not claims about molecular
mechanism. The benchmark asks whether a four-arm design can distinguish them
under controlled noise and replication.
"""
from __future__ import annotations

import numpy as np


MECHANISMS = ("additive", "redundant", "cooperative", "antagonistic")


def classify_arm_means(
    control: float,
    perturb_a: float,
    perturb_b: float,
    perturb_ab: float,
    residual_variance: float,
    replicates_per_arm: int,
    *,
    z_threshold: float = 1.96,
) -> str:
    """Classify an observed four-arm response pattern using uncertainty thresholds.

    Redundancy is operationalized as a negative interaction contrast while the
    combined response remains statistically indistinguishable from the stronger
    single-element response. Antagonism is a combined response significantly
    below that stronger single-element response.
    """
    values = np.asarray(
        [control, perturb_a, perturb_b, perturb_ab, residual_variance],
        dtype=float,
    )
    if not np.isfinite(values).all():
        raise ValueError("Arm means and residual variance must be finite")
    if residual_variance < 0 or replicates_per_arm < 2 or z_threshold <= 0:
        raise ValueError("Invalid variance, replication, or z threshold")

    effect_a = perturb_a - control
    effect_b = perturb_b - control
    interaction = perturb_ab - perturb_a - perturb_b + control
    se_interaction = np.sqrt(4.0 * residual_variance / replicates_per_arm)
    cutoff_interaction = z_threshold * se_interaction

    if interaction > cutoff_interaction:
        return "cooperative"
    if interaction >= -cutoff_interaction:
        return "additive"

    strongest_single = max(perturb_a, perturb_b)
    deficit = strongest_single - perturb_ab
    se_deficit = np.sqrt(2.0 * residual_variance / replicates_per_arm)
    if deficit <= z_threshold * se_deficit:
        return "redundant"
    return "antagonistic"


def simulate_mechanism_panel(
    *,
    n_modules: int = 400,
    replicates_per_arm: int = 12,
    noise_sd: float = 1.0,
    seed: int = 11,
) -> dict:
    """Simulate balanced additive/redundant/cooperative/antagonistic modules."""
    if n_modules < 4 or n_modules % 4:
        raise ValueError("n_modules must be >= 4 and divisible by 4")
    if replicates_per_arm < 2 or noise_sd <= 0:
        raise ValueError("Require replicates_per_arm >= 2 and noise_sd > 0")

    rng = np.random.default_rng(seed)
    labels = np.repeat(np.asarray(MECHANISMS, dtype=object), n_modules // 4)
    rng.shuffle(labels)
    effect_a = rng.uniform(0.7, 1.3, n_modules)
    effect_b = rng.uniform(0.7, 1.3, n_modules)
    baseline = rng.normal(0.0, 0.25, n_modules)
    means = np.empty((4, n_modules), dtype=float)
    means[0] = baseline
    means[1] = baseline + effect_a
    means[2] = baseline + effect_b

    for i, mechanism in enumerate(labels):
        additive = effect_a[i] + effect_b[i]
        if mechanism == "additive":
            combined = additive
        elif mechanism == "redundant":
            combined = max(effect_a[i], effect_b[i])
        elif mechanism == "cooperative":
            combined = additive + 1.0
        else:
            combined = 0.25 * max(effect_a[i], effect_b[i])
        means[3, i] = baseline[i] + combined

    observations = means[:, :, None] + rng.normal(
        0.0, noise_sd, size=(4, n_modules, replicates_per_arm)
    )
    observed_means = observations.mean(axis=2)
    residual_variance = observations.var(axis=2, ddof=1).mean(axis=0)
    predictions = [
        classify_arm_means(
            observed_means[0, i],
            observed_means[1, i],
            observed_means[2, i],
            observed_means[3, i],
            residual_variance[i],
            replicates_per_arm,
        )
        for i in range(n_modules)
    ]

    confusion = {
        truth: {
            predicted: int(sum(
                labels[i] == truth and predictions[i] == predicted
                for i in range(n_modules)
            ))
            for predicted in MECHANISMS
        }
        for truth in MECHANISMS
    }
    recalls = {
        truth: confusion[truth][truth] / int(np.sum(labels == truth))
        for truth in MECHANISMS
    }
    accuracy = float(np.mean(labels == np.asarray(predictions, dtype=object)))
    return {
        "experiment": "two_element_mechanism_discrimination_v0",
        "n_modules": n_modules,
        "replicates_per_arm": replicates_per_arm,
        "noise_sd": noise_sd,
        "seed": seed,
        "accuracy": accuracy,
        "macro_recall": float(np.mean(list(recalls.values()))),
        "per_class_recall": recalls,
        "confusion_matrix": confusion,
        "mechanisms": list(MECHANISMS),
    }


def run_mechanism_grid(
    *,
    seeds: tuple[int, ...] = tuple(range(20)),
    replicate_levels: tuple[int, ...] = (4, 8, 16, 32),
    noise_levels: tuple[float, ...] = (0.5, 1.0, 2.0),
) -> dict:
    """Run a fixed replication/noise grid with independent deterministic seeds."""
    if not seeds or not replicate_levels or not noise_levels:
        raise ValueError("Seeds and grid levels must be non-empty")
    results = [
        simulate_mechanism_panel(
            replicates_per_arm=replicates,
            noise_sd=noise,
            seed=seed,
        )
        for replicates in replicate_levels
        for noise in noise_levels
        for seed in seeds
    ]
    return {
        "experiment": "two_element_mechanism_discrimination_grid_v0",
        "seeds": list(seeds),
        "replicate_levels": list(replicate_levels),
        "noise_levels": list(noise_levels),
        "results": results,
    }
