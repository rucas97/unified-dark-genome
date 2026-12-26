# Direct and indirect perturbation-path benchmark v0

For a linear network with target-by-source matrix W and an intervention delta at source s, the steady-state response is:

\[
\Delta z = (I-W)^{-1} e_s\delta.
\]

The first-order term W e_s delta represents direct outgoing effects. Terms W^2 e_s delta and higher represent effects propagated through two or more edges. The implementation reports the total, direct, and indirect components separately.

This exact decomposition is available only under the stated stable linear model (spectral radius below one). It is a ground-truth diagnostic, not a causal estimator for observational genomic data. In real perturbation data, causal interpretation additionally requires valid interventions, appropriate controls, measured outcomes, and consideration of off-target effects and feedback.
