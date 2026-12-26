"""Synthetic context-dependent regulatory systems with known ground truth."""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]
BoolArray = NDArray[np.bool_]

@dataclass(frozen=True)
class SyntheticWorld:
    """Ground-truth synthetic system; matrices are context,target,source."""
    adjacency: BoolArray
    weights: FloatArray
    context_drives: FloatArray
    latent_states: FloatArray
    observations: FloatArray
    driven_nodes: BoolArray

def _spectral_radius(matrix: FloatArray) -> float:
    return float(np.max(np.abs(np.linalg.eigvals(matrix))))

def _stabilize(matrix: FloatArray, max_radius: float = 0.85) -> FloatArray:
    radius = _spectral_radius(matrix)
    return matrix if radius <= max_radius else matrix * (max_radius / radius)

def generate_world(*, n_nodes: int = 24, n_contexts: int = 3,
                   n_steps: int = 80, edge_probability: float = 0.08,
                   context_specific_fraction: float = 0.25,
                   process_noise: float = 0.04, observation_noise: float = 0.12,
                   leak: float = 0.55, max_weight_radius: float = 0.85,
                   seed: int = 7) -> SyntheticWorld:
    """Generate a reproducible nonlinear network with known parameters.

    z[t+1] = tanh(leak*z[t] + W[context]@z[t] + drive[context] + noise).
    This is a synthetic benchmark, not a mechanistic chromatin simulator.
    """
    if n_nodes < 2 or n_contexts < 1 or n_steps < 2:
        raise ValueError("Require n_nodes >= 2, n_contexts >= 1, n_steps >= 2.")
    if not 0 <= edge_probability <= 1 or not 0 <= context_specific_fraction <= 1:
        raise ValueError("Probabilities must be in [0, 1].")
    if process_noise < 0 or observation_noise < 0:
        raise ValueError("Noise scales must be non-negative.")
    if not 0 <= leak < 1 or not 0 < max_weight_radius < 1:
        raise ValueError("Require leak in [0,1) and max_weight_radius in (0,1).")

    rng = np.random.default_rng(seed)
    off_diagonal = ~np.eye(n_nodes, dtype=bool)
    base_mask = (rng.random((n_nodes, n_nodes)) < edge_probability) & off_diagonal
    base_weights = rng.normal(0, 0.35, (n_nodes, n_nodes)) * base_mask
    adjacency = np.empty((n_contexts, n_nodes, n_nodes), dtype=bool)
    weights = np.empty((n_contexts, n_nodes, n_nodes), dtype=float)
    n_specific = int(round(context_specific_fraction * int(off_diagonal.sum())))

    for c in range(n_contexts):
        mask = base_mask.copy()
        if n_specific:
            candidates = np.flatnonzero(off_diagonal.ravel())
            chosen = rng.choice(candidates, size=n_specific, replace=False)
            specific = np.zeros(n_nodes * n_nodes, dtype=bool)
            specific[chosen] = True
            specific = specific.reshape(n_nodes, n_nodes)
            additions = specific & (rng.random((n_nodes, n_nodes)) < edge_probability)
            removals = specific & (rng.random((n_nodes, n_nodes)) < edge_probability * 0.5)
            mask = (mask | additions) & ~removals
        np.fill_diagonal(mask, False)
        matrix = rng.normal(0, 0.35, (n_nodes, n_nodes)) * mask
        matrix += 0.35 * base_weights * mask
        adjacency[c] = mask
        weights[c] = _stabilize(matrix, max_weight_radius)

    driven_nodes = rng.random(n_nodes) < 0.65
    if not driven_nodes.any():
        driven_nodes[rng.integers(0, n_nodes)] = True
    context_drives = rng.normal(0, 0.5, (n_contexts, n_nodes))
    context_drives[:, ~driven_nodes] = 0.0

    latent = np.zeros((n_contexts, n_steps, n_nodes), dtype=float)
    for c in range(n_contexts):
        latent[c, 0] = rng.normal(0, 0.1, n_nodes)
        for t in range(1, n_steps):
            innovation = rng.normal(0, process_noise, n_nodes)
            latent[c, t] = np.tanh(
                leak * latent[c, t - 1] + weights[c] @ latent[c, t - 1]
                + context_drives[c] + innovation
            )
    observations = latent + rng.normal(0, observation_noise, latent.shape)
    return SyntheticWorld(adjacency, weights, context_drives, latent,
                          observations, driven_nodes)
