"""Transparent lagged-linear baseline for synthetic network recovery."""
from __future__ import annotations
import numpy as np
from numpy.typing import NDArray
FloatArray = NDArray[np.float64]

def estimate_weights(observations: FloatArray, *, leak: float = 0.55,
                     ridge: float = 1e-2, clip: float = 0.98) -> FloatArray:
    """Estimate context-specific target-by-source weights from trajectories."""
    y = np.asarray(observations, dtype=float)
    if y.ndim != 3 or y.shape[1] < 3 or y.shape[2] < 2:
        raise ValueError("Expected shape (context, time>=3, node>=2).")
    if not np.isfinite(y).all():
        raise ValueError("Observations must be finite.")
    if ridge < 0 or not 0 < clip < 1:
        raise ValueError("ridge must be non-negative and clip must be in (0,1).")
    n_contexts, _, n_nodes = y.shape
    estimates = np.zeros((n_contexts, n_nodes, n_nodes), dtype=float)
    identity = np.eye(n_nodes)
    for c in range(n_contexts):
        previous = y[c, :-1]
        transformed = np.arctanh(np.clip(y[c, 1:], -clip, clip))
        response = transformed - leak * previous
        x = previous - previous.mean(axis=0, keepdims=True)
        r = response - response.mean(axis=0, keepdims=True)
        coefficients = np.linalg.solve(x.T @ x + ridge * identity, x.T @ r)
        estimates[c] = coefficients.T
        np.fill_diagonal(estimates[c], 0.0)
    return estimates
