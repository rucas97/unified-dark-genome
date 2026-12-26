# Factorial stress-test protocol v0

## Purpose

Map the operating envelope and failure modes of the initial lagged-linear recovery baseline. The experiment is synthetic and does not establish biological validity.

## Prespecified factors

| Factor | Levels |
|---|---|
| Observation noise SD | 0.02, 0.08, 0.20 |
| Trajectory length | 60, 160 time points |
| Edge probability | 0.04, 0.12 |
| Context-specific edge fraction | 0.00, 0.50 |
| Independent random worlds | 10 per condition |

This gives 24 conditions and 240 replicate worlds.

## Outcomes

For each replicate, record edge AUROC, average precision, signed edge-weight MAE, sign accuracy, and number of true edges. Undefined ranking metrics are stored as null. Preserve every replicate; do not only report the best condition.

## Interpretation

- Noise sensitivity tests robustness to imperfect measurements.
- Trajectory length tests whether additional observations improve recovery.
- Density tests sparse versus denser networks.
- Context-specific fraction tests whether changing edge structure across contexts alters recovery.
- These factors are not a complete simulation of biological complexity. In particular, the current simulator uses constant exogenous drives and Gaussian observation noise.

## Execution

Run `python -m unified_dark_genome.benchmarks.stress_test`. The default output is `results/synthetic_factorial_v0.json`.

The initial estimator is given the correct leak coefficient. This oracle information must be stated in any report. Follow-up experiments should add baselines and vary process noise, misspecified leak, missing observations, and correlated measurement errors.
