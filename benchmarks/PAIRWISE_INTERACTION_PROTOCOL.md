# Pairwise regulatory interaction benchmark v0

## Objective

Test whether a four-arm perturbation design can recover non-additive effects when ground truth is known. This isolates a key methodological question before attempting to infer cooperation or antagonism from observational genomic assays.

## Design

For each synthetic module, measure four arms: control (0), perturb element A, perturb element B, and perturb A+B. The interaction contrast is:

\[
\widehat{\gamma}=\bar Y_{AB}-\bar Y_A-\bar Y_B+\bar Y_0.
\]

Under an additive response model its expectation is zero. Positive and negative true interaction terms represent super-additive and sub-additive/antagonistic departures, respectively. The current detector uses a two-sided normal-approximation p-value and Benjamini-Hochberg false-discovery-rate (FDR) control at α = 0.05 across modules within each simulated replicate. This controls the expected false-discovery proportion under the assumptions of the procedure; it does not guarantee zero false positives.

## Grid

- Replicates per arm: 4, 8, 16, 32.
- Measurement noise SD: 0.5, 1.0, 2.0.
- 20 fixed seeds per condition.
- 200 modules per replicate, with 25% containing a nonzero interaction by default.

## Outcomes and caveats

Report precision, recall, specificity, interaction-sign accuracy, and mean BH q-value. This is a simple statistical power benchmark, not a model of chromatin biophysics. The pooled within-arm variance and normal approximation are simplifying assumptions; calibration under heteroscedasticity, non-normal outcomes, missing arms, and correlated modules remains untested. The simulation assumes all four perturbation arms are measured and randomized without confounding.
