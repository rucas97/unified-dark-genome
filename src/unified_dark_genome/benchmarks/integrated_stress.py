"""Integrated stress test for context-dependent, partially observed regulatory systems.

This simulator combines known network paths, context-dependent connectivity,
nonlinear pairwise interactions, temporal dynamics, assay noise, and missing
observations. It is a synthetic identifiability benchmark, not a chromatin model.
"""
from __future__ import annotations

import numpy as np


MECHANISMS = ("additive", "cooperative", "antagonistic")


def simulate_integrated_world(
    *,
    n_contexts: int = 3,
    replicates_per_arm: int = 12,
    n_steps: int = 30,
    process_noise: float = 0.04,
    observation_noise: float = 0.10,
    missing_fraction: float = 0.10,
    context_specific_fraction: float = 0.35,
    mechanism: str = "cooperative",
    interaction_strength: float = 0.35,
    seed: int = 31,
) -> dict:
    """Simulate four-arm perturbations through a dynamic network.

    Arm order is control, A, B, A+B. Tensor axes for observations are
    (arm, context, replicate, time, node). NaNs represent missing assay values.
    The output node is affected through indirect paths from both perturbed
    source nodes. A known pairwise term at the output distinguishes the
    designated mechanism class; context-dependent edge strengths and tanh
    saturation create realistic competing explanations.
    """
    if n_contexts < 1 or replicates_per_arm < 2 or n_steps < 3:
        raise ValueError("Require >=1 context, >=2 replicates per arm, >=3 time steps")
    if mechanism not in MECHANISMS:
        raise ValueError(f"mechanism must be one of {MECHANISMS}")
    if process_noise < 0 or observation_noise < 0:
        raise ValueError("Noise scales must be non-negative")
    if not 0 <= missing_fraction < 1 or not 0 <= context_specific_fraction <= 1:
        raise ValueError("Fractions must be in [0, 1), except context specificity may equal 1")
    if interaction_strength < 0:
        raise ValueError("interaction_strength must be non-negative")

    rng = np.random.default_rng(seed)
    # Nodes: A=0, B=1, two mediators=2,3, output=4.
    n_nodes = 5
    source_a, source_b, mediator_a, mediator_b, output = range(n_nodes)
    base = np.zeros((n_nodes, n_nodes), dtype=float)
    base[mediator_a, source_a] = 0.72
    base[mediator_b, source_b] = 0.68
    base[output, mediator_a] = 0.62
    base[output, mediator_b] = 0.58
    weights = np.repeat(base[None, :, :], n_contexts, axis=0)

    # Context-specific edge modulation; shared edges may weaken or strengthen.
    for c in range(n_contexts):
        for target, source_node in ((mediator_a, source_a),
                                    (mediator_b, source_b),
                                    (output, mediator_a),
                                    (output, mediator_b)):
            if rng.random() < context_specific_fraction:
                weights[c, target, source_node] *= rng.uniform(0.25, 1.25)
        # Context dependence changes the strength of the two indirect paths;
        # the paths remain separate so the injected pairwise term is identifiable.

    pair_term = {
        "additive": 0.0,
        "cooperative": interaction_strength,
        "antagonistic": -interaction_strength,
    }[mechanism]
    arms = np.asarray([[0, 0], [1, 0], [0, 1], [1, 1]], dtype=float)
    observations = np.empty(
        (4, n_contexts, replicates_per_arm, n_steps, n_nodes), dtype=float
    )
    latent = np.empty_like(observations)

    for arm_index, (perturb_a, perturb_b) in enumerate(arms):
        for context in range(n_contexts):
            for replicate in range(replicates_per_arm):
                state = np.zeros(n_nodes, dtype=float)
                for step in range(n_steps):
                    innovation = rng.normal(0, process_noise, n_nodes)
                    drive = np.zeros(n_nodes, dtype=float)
                    drive[source_a] = perturb_a
                    drive[source_b] = perturb_b
                    drive[output] = pair_term * perturb_a * perturb_b
                    previous_output = state[output]
                    updated = np.tanh(
                        0.35 * state + weights[context] @ state + drive + innovation
                    )
                    # Linear readout keeps the known pairwise contrast separable
                    # from saturation in the upstream mediator states.
                    updated[output] = (
                        0.35 * previous_output
                        + weights[context, output] @ updated
                        + pair_term * perturb_a * perturb_b
                        + innovation[output]
                    )
                    state = updated
                    latent[arm_index, context, replicate, step] = state
                    observations[arm_index, context, replicate, step] = (
                        state + rng.normal(0, observation_noise, n_nodes)
                    )

    missing_mask = rng.random(observations.shape) < missing_fraction
    observations[missing_mask] = np.nan

    return {
        "experiment": "integrated_context_network_stress_v0",
        "observations": observations,
        "latent_states": latent,
        "weights": weights,
        "mechanism": mechanism,
        "pair_term": pair_term,
        "arm_design": arms,
        "source_nodes": (source_a, source_b),
        "mediator_nodes": (mediator_a, mediator_b),
        "output_node": output,
        "missing_fraction_requested": missing_fraction,
        "missing_fraction_realized": float(np.mean(missing_mask)),
        "seed": seed,
    }


def estimate_output_interaction(world: dict, *, burn_in: int = 5) -> dict:
    """Estimate context-specific four-arm output contrasts from observed data.

    Uses replicate/time means after burn-in and a replicate-level bootstrap-free
    standard error approximation. It deliberately does not impute missing values.
    """
    observations = np.asarray(world["observations"], dtype=float)
    output = int(world["output_node"])
    if observations.ndim != 5 or burn_in < 0 or burn_in >= observations.shape[3] - 1:
        raise ValueError("Invalid observation tensor or burn-in")
    arm_context_replicate = observations[:, :, :, burn_in:, output]
    # First average observed time points within each replicate.
    with np.errstate(invalid="ignore"):
        replicate_means = np.nanmean(arm_context_replicate, axis=3)
    means = np.nanmean(replicate_means, axis=2)
    counts = np.sum(np.isfinite(replicate_means), axis=2)
    variances = np.nanvar(replicate_means, axis=2, ddof=1)
    contrasts = means[3] - means[1] - means[2] + means[0]
    # Approximate independent-arm SE, context by context.
    se = np.sqrt(np.nansum(variances / np.maximum(counts, 1), axis=0))
    z = np.divide(contrasts, se, out=np.full_like(contrasts, np.nan), where=se > 0)
    return {
        "context_interaction_contrasts": contrasts,
        "context_standard_errors": se,
        "context_z_scores": z,
        "pooled_interaction_contrast": float(np.nanmean(contrasts)),
        "n_contexts_estimable": int(np.sum(np.isfinite(contrasts) & (counts > 0).all(axis=0))),
    }


def run_integrated_grid(
    *,
    seeds: tuple[int, ...] = tuple(range(20)),
    replicate_levels: tuple[int, ...] = (4, 8, 16),
    missing_levels: tuple[float, ...] = (0.0, 0.1, 0.3),
    noise_levels: tuple[float, ...] = (0.05, 0.15),
    mechanisms: tuple[str, ...] = MECHANISMS,
) -> dict:
    """Run a deterministic factorial stress grid across joint complexity factors."""
    if not seeds or not replicate_levels or not missing_levels or not noise_levels:
        raise ValueError("All grid dimensions must be non-empty")
    if any(level < 2 for level in replicate_levels):
        raise ValueError("Each replicate level must be >= 2")
    if any(not 0 <= level < 1 for level in missing_levels):
        raise ValueError("Missingness levels must be in [0, 1)")
    if any(level < 0 for level in noise_levels):
        raise ValueError("Noise levels must be non-negative")
    if any(item not in MECHANISMS for item in mechanisms):
        raise ValueError("Unknown mechanism in grid")

    results = []
    for mechanism in mechanisms:
        for replicates in replicate_levels:
            for missing in missing_levels:
                for noise in noise_levels:
                    for seed in seeds:
                        world = simulate_integrated_world(
                            mechanism=mechanism,
                            replicates_per_arm=replicates,
                            missing_fraction=missing,
                            observation_noise=noise,
                            seed=seed,
                        )
                        estimate = estimate_output_interaction(world)
                        expected_sign = {"additive": 0, "cooperative": 1,
                                         "antagonistic": -1}[mechanism]
                        observed = estimate["pooled_interaction_contrast"]
                        results.append({
                            "mechanism": mechanism,
                            "replicates_per_arm": replicates,
                            "missing_fraction": missing,
                            "observation_noise": noise,
                            "seed": seed,
                            "estimated_interaction": observed,
                            "expected_sign": expected_sign,
                            "sign_correct": (
                                bool(np.sign(observed) == expected_sign)
                                if np.isfinite(observed) else False
                            ),
                            "n_contexts_estimable": estimate["n_contexts_estimable"],
                            "realized_missing_fraction": world["missing_fraction_realized"],
                        })
    return {
        "experiment": "integrated_context_network_stress_grid_v0",
        "seeds": list(seeds),
        "replicate_levels": list(replicate_levels),
        "missing_levels": list(missing_levels),
        "noise_levels": list(noise_levels),
        "mechanisms": list(mechanisms),
        "results": results,
    }
