# Two-element regulatory response-pattern benchmark v0

## Purpose

This benchmark asks whether a controlled four-arm perturbation design can distinguish four explicitly defined response patterns under known ground truth. It is a statistical identifiability and measurement-design exercise—not evidence that real genomic elements obey these exact mechanisms.

## Four-arm design

For each module, measure control, perturbation of element A, perturbation of element B, and the double perturbation A+B. Let the estimated arm means be \(\bar Y_0,\bar Y_A,\bar Y_B,\bar Y_{AB}\). The interaction contrast is:

\[
\widehat{\gamma}=\bar Y_{AB}-\bar Y_A-\bar Y_B+\bar Y_0.
\]

The synthetic response classes are operational definitions:

- **Additive:** combined effect equals the sum of the two single-element effects.
- **Redundant:** combined effect equals the stronger single-element effect.
- **Cooperative:** combined effect exceeds the additive expectation by a fixed positive increment.
- **Antagonistic:** combined effect is suppressed below the stronger single-element effect.

These definitions make the classes distinguishable in the simulator. They are not universal biochemical definitions and do not establish molecular mechanism from a measured contrast alone.

## Classifier

The classifier first tests the interaction contrast against a normal-approximation uncertainty threshold. A significantly positive contrast is labelled cooperative; a contrast not distinguishable from zero is labelled additive. For significantly negative contrasts, the combined response is compared with the stronger single-element response: statistically indistinguishable responses are labelled redundant, while a significant deficit is labelled antagonistic.

This is a transparent heuristic. Its thresholds use pooled within-arm variance and assume independent, homoscedastic, approximately normal replicate measurements. The max-of-two comparison is non-smooth; the nominal standard-error approximation is not guaranteed to have exact coverage. Future work should assess calibration and compare bootstrap or model-based intervals.

## Simulation grid

- Balanced classes: 25% each.
- Modules per replicate: 400.
- Replicates per arm: 4, 8, 16, 32 by default.
- Measurement noise SD: 0.5, 1.0, 2.0.
- Fixed seeds: 20 per condition.

## Reporting

Report overall accuracy, macro recall, per-class recall, and the full confusion matrix. Interpret class-specific errors rather than accuracy alone. The simulator assumes all four arms are randomized, complete, and measured without confounding. It does not model guide efficiency, off-target effects, cell-state mixtures, compensatory adaptation, or biological heterogeneity.

A real-data claim of cooperation, redundancy, or antagonism would require perturbation validation, design-aware uncertainty, independent replication, and mechanistic follow-up. A four-arm non-additivity signal alone is not sufficient.
