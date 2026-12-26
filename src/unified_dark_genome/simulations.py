"""Synthetic context-dependent regulatory systems with known ground truth.

The generator is deliberately small and transparent. It is intended for
method validation, not as a biological simulator.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]
BoolArray = NDArray[np.bool_]


@dataclass(frozen=True)
class SyntheticWorld:
    """A simulated multi-context regulatory system.

    Attributes
    ----------
    adjacency:
        Boolean array (contexts, target_nodes, source_nodes).
    weights:
        Stable signed interaction matrices with the same shape as adjacency.
    latent_states:
        Array (contexts, time, nodes).
    observations:
        Noisy assay-like observations, same shape as latent_states.
    active_nodes:
        Boolean array (nodes,) indicating nodes assigned a nonzero external
        drive in at least one context. This is generator truth, not an
        inferred functional annotation.
    """

    adjacency: BoolArray
    weights: FloatArray
    latent_states: FloatArray
    observations: FloatArray
    active_nodes: BoolArray


def _stabilize(matrix: FloatArray, max_radius: float = 0.85) -> FloatArray:
    """Scale a matrix so its spectral radius does not exceed max_radius."""
    radius = float(np.max(np.abs(np.linalg.eigvals(matrix))))
    if radius > max_radius:
        matrix = matrix * (max_radius / radius)
    return matrix


def generate_world(
    *,
    n_nodes: int = 24,
    n_contexts: int = 3,
    n_steps: int = 80,
    edge_probability: float = 0.08,
    context_specific_fraction: float = 0.25,
    process_noise: float = 0.04,
    observation_noise: float = 0.12,
    seed: int = 7,
) -> SyntheticWorld:
    """Generate a reproducible nonlinear regulatory network.

    Matrix convention: weights[c, target, source] describes the influence
    of a source node on a target node in context c. Dynamics are discrete-time
    and use tanh to bound latent states.

    This generator encodes known context-dependent edges and noisy
    observations. It does not model real chromatin biology or assay-specific
    count distributions.
    """
    if n_nodes < 2 or n_contexts < 1 or n_steps < 2:
        raise ValueError("Require n_nodes >= 2, n_contexts >= 1, n_steps >= 2.")
    if not 0.0 <= edge_probability <= 1.0:
        raise ValueError("edge_probability must be between 0 and 1.")
    if not 0.0 <= context_specific_fraction <= 1.0:
        raise ValueError("context_specific_fraction must be between 0 and 1.")
    if process_noise < 0 or observation_noise < 0:
        raise ValueError("Noise scales must be non-negative.")

    rng = np.random.default_rng(seed)
    base_mask = rng.random((n_nodes, n_nodes)) < edge_probability
    np.fill_diagonal(base_mask, False)
    base_weights = rng.normal(0.0, 0.35, (n_nodes, n_nodes)) * base_mask

    adjacency = np.broadcast_to(
        base_mask, (n_contexts, n_nodes, n_nodes)
    ).copy()
    weights = np.empty((n_contexts, n_nodes, n_nodes), dtype=np.float64)

    n_specific = int(round(context_specific_fraction * n_nodes * n_nodes))
    for context in range(n_contexts):
        mask = base_mask.copy()
        if n_specific:
            candidates = np.flatnonzero(~np.eye(n_nodes, dtype=bool).ravel())
            chosen = rng.choice(candidates, size=min(n_specific, len(candidates)), replace=False)
            specific_mask = np.zeros(n_nodes * n_nodes, dtype=bool)
            specific_mask[chosen] = True
            specific_mask = specific_mask.reshape(n_nodes, n_nodes)
            additions = specific_mask & (rng.random((n_nodes, n_nodes)) < edge_probability)
            removals = specific_mask & (rng.random((n_nodes, n_nodes)) < edge_probability * 0.5)
            mask = (mask | additions) & ~removals
            np.fill_diagonal(mask, False)
        adjacency[context] = mask
        context_weights = rng.normal(0.0, 0.35, (n_nodes, n_nodes)) * mask
        # Retain a shared component while allowing context-specific rewiring.
        context_weights += 0.35 * base_weights * mask
        weights[context] = _stabilize(context_weights)

    active_nodes = rng.random(n_nodes) < 0.65
    if not np.any(active_nodes):
        active_nodes[rng.integers(0, n_nodes)] = True
    context_drives = rng.normal(0.0, 0.5, (n_contexts, n_nodes))
    context_drives[:, ~active_nodes] = 0.0

    latent = np.zeros((n_contexts, n_steps, n_nodes), dtype=np.float64)
    for context in range(n_contexts):
        latent[context, 0] = rng.normal(0.0, 0.1, n_nodes)
        for step in range(1, n_steps):
            innovation = rng.normal(0.0, process_noise, n_nodes)
            signal = weights[context] @ latent[context, step - 1]
            latent[context, step] = np.tanh(
                0.55 * latent[context, step - 1] + signal
                + context_drives[context] + innovation
            )

    observations = latent + rng.normal(
        0.0, observation_noise, latent.shape
    )

    return SyntheticWorld(
        adjacency=adjacency,
        weights=weights,
        latent_states=latent,
        observations=observations,
        active_nodes=active_nodes,
    )
