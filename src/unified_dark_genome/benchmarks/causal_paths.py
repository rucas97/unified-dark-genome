"""Ground-truth decomposition of direct and indirect network perturbation effects."""
from __future__ import annotations

import numpy as np


def decompose_perturbation_paths(weights: np.ndarray, *, source: int,
                                perturbation: float = 1.0) -> dict:
    """Decompose a linear stable network response into direct and mediated paths.

    weights[target, source] encodes a directed edge source -> target. The
    response is delta * (I-W)^(-1) e_source. Direct effects are W e_source;
    indirect effects are the sum of paths of length >= 2.
    """
    w = np.asarray(weights, dtype=float)
    if w.ndim != 2 or w.shape[0] != w.shape[1] or w.shape[0] < 2:
        raise ValueError("weights must be a square matrix with at least two nodes")
    if not np.isfinite(w).all():
        raise ValueError("weights must be finite")
    if not 0 <= source < w.shape[0]:
        raise ValueError("source index is out of range")
    if not np.isfinite(perturbation):
        raise ValueError("perturbation must be finite")
    radius = float(np.max(np.abs(np.linalg.eigvals(w))))
    if radius >= 1:
        raise ValueError("network must have spectral radius below one")

    impulse = np.zeros(w.shape[0], dtype=float)
    impulse[source] = perturbation
    total = np.linalg.solve(np.eye(w.shape[0]) - w, impulse)
    direct = w @ impulse
    indirect = total - impulse - direct
    direct[source] = 0.0
    indirect[source] = 0.0
    return {
        "total_response": total,
        "direct_effect": direct,
        "indirect_effect": indirect,
        "source": source,
        "spectral_radius": radius,
    }


def make_chain_network(*, first_edge: float = 0.4,
                       second_edge: float = 0.5) -> np.ndarray:
    """Three-node chain: node 0 -> node 1 -> node 2."""
    if not np.isfinite(first_edge) or not np.isfinite(second_edge):
        raise ValueError("edge weights must be finite")
    weights = np.zeros((3, 3), dtype=float)
    weights[1, 0] = first_edge
    weights[2, 1] = second_edge
    return weights
