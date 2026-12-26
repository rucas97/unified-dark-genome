# Integrated context-dependent network stress test v0

## Objective

Combine several sources of difficulty in one known-ground-truth synthetic experiment: indirect regulatory paths, context-dependent edge strengths, nonlinear state dynamics, pairwise perturbation terms, measurement noise, and missing observations.

This is a controlled identifiability benchmark, not a mechanistic model of chromatin biology and not evidence of a real genomic discovery.

## Network and interventions

The five-node network contains two perturbed source nodes, two mediators, and one measured output. Both sources influence the output through indirect paths. A weak context-dependent cross-path is optionally introduced. The four intervention arms are control, A, B, and A+B.

The dynamic system evolves as a leaky nonlinear network with bounded state updates. A known pairwise term at the output encodes additive (zero), cooperative (positive), or antagonistic (negative) ground truth. Context-specific edge modulation and nonlinear saturation are competing sources of apparent non-additivity.

## Observation process

Replicate trajectories are generated independently for each arm and context. Assay noise is added to latent states, followed by random missingness. Missing values are represented as NaN and are not imputed by the benchmark estimator.

The primary estimate is the four-arm interaction contrast at the output, averaged over post-burn-in observations within each replicate. Context-specific contrasts are retained rather than discarded.

## Factorial stress grid

Default grid dimensions:

- Mechanism: additive, cooperative, antagonistic.
- Replicates per arm: 4, 8, 16.
- Missing observation fraction: 0%, 10%, 30%.
- Observation noise SD: 0.05, 0.15.
- Fixed random seeds: 20.

This produces 3 × 3 × 3 × 2 × 20 = 1,080 synthetic replicates.

## Outcomes

Report:
- Interaction estimate and sign accuracy by mechanism.
- Context-specific estimates and their dispersion.
- Fraction of contexts with estimable contrasts.
- Sensitivity to replication, missingness, and assay noise.

The current estimator is a transparent contrast, not a fitted latent dynamical model. Its standard-error calculation is approximate and the current sign metric is not a calibrated hypothesis test. Missingness is generated completely at random; informative missingness is not yet represented. These limitations must be addressed before interpreting results as evidence of biological mechanism.

## Interpretation guardrails

- A positive or negative contrast is evidence of non-additivity in this simulator, not proof of a molecular mechanism.
- Context-specific edges can alter effect size even when the pairwise term is shared.
- Nonlinear saturation can produce apparent non-additivity without a cooperative biochemical interaction.
- Random missingness is easier than assay failure linked to signal strength or cell state.
- No empirical genomic conclusions should be drawn from this benchmark.
