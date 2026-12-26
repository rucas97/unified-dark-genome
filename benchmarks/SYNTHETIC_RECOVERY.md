# Synthetic network-recovery benchmark (v0)

## Purpose
Establish a transparent first comparator before implementing the proposed latent-state and conditional-information model. The baseline estimates context-specific lagged transition weights after inverse-tanh transformation and centering.

## Protocol
1. Generate a synthetic world with a recorded random seed.
2. Estimate each context's transition weights from noisy observations.
3. Compare estimated edge rankings with known adjacency and signed weights.
4. Repeat across seeds, graph densities, context heterogeneity, noise levels, and trajectory lengths.
5. Report precision-recall curves, AUROC where defined, signed-weight error on true edges, calibration, and failure rates with uncertainty intervals.

## Limitations
- The baseline assumes the simulator's leak coefficient is known.
- Centering removes context-constant exogenous drive only approximately in finite nonlinear noisy trajectories.
- Inverse-tanh transformation is sensitive to observation noise and saturation.
- This is a comparator, not a biological inference model.
- Do not select a favorable seed or threshold after inspecting test results.

## Next additions
A null predictor, static correlation baseline, regularized nonlinear baseline, parameter-recovery experiments, context-transfer tests, and eventually held-out perturbation prediction.
