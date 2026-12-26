# Synthetic simulation experiments

This directory will hold versioned simulation configurations and experiment drivers. The first generator is implemented in `src/unified_dark_genome/simulations.py`.

The generator is a transparent statistical test fixture, not a biologically realistic digital cell. It provides known network structure, context-specific interactions, latent trajectories, and noisy observations so inference methods can be evaluated against ground truth.

Next experiments:
1. Recover adjacency and signed edge weights from observations.
2. Quantify parameter recovery and uncertainty across noise and sample-size regimes.
3. Test context transfer and context-specific edge detection.
4. Introduce redundancy, cooperative modules, confounding, and non-random missingness.
5. Evaluate null controls and false discovery.
