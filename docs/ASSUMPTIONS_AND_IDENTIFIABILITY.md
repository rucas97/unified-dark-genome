# Assumptions, identifiability, and failure modes

## Why this document exists

A flexible latent network model can explain many patterns without uniquely recovering the underlying biology. This document lists assumptions that must be made explicit and tested.

## Core assumptions to scrutinize

1. **Latent-state meaning:** a latent state is a model construct and may not map one-to-one to a molecular quantity.
2. **Graph representation:** selected nodes and edges may omit relevant biology or include incorrect candidate links.
3. **Context definition:** biosample labels may combine heterogeneous cell states and technical conditions.
4. **Temporal adequacy:** continuous-time dynamics are inappropriate if the observations do not support temporal inference.
5. **Observation likelihood:** incorrect assay distributions or detection models can create spurious latent structure.
6. **Missingness:** assay absence may be non-random and correlated with context or expected activity.
7. **Evolutionary prior:** conservation is neither necessary nor sufficient for contemporary regulatory function.
8. **Information estimation:** conditional information can be unstable in high dimensions and sensitive to confounding.
9. **Perturbation interpretation:** guide efficiency, off-target effects, cell viability, and assay readouts complicate intervention labels.
10. **Transferability:** a model trained in a limited set of cell types may not generalize to unmeasured contexts.

## Identifiability risks

- Latent scale and sign ambiguities.
- Equivalent network parameterizations producing similar observations.
- Correlated or redundant elements.
- Sparse sampling of contexts and time points.
- Confounding between biological state, batch, and assay sensitivity.
- Weakly observed nodes and missing edges.
- Over-regularization that erases real context-specific effects.
- Under-regularization that fits noise.

## Mitigations

- Fix explicit scale conventions and constrain latent variables.
- Use structured sparsity and hierarchical shrinkage.
- Include assay-specific calibration and nuisance terms.
- Simulate known networks and test parameter recovery.
- Report posterior uncertainty and non-identifiable parameter combinations.
- Use held-out contexts and independent perturbation datasets.
- Compare multiple plausible model specifications.
- Preserve a supported-low-influence class and an unresolved class.

## Required reporting

Every candidate region should have a transparent evidence record: assembly and coordinates, context, assays available, missing assays, model version, predicted targets, uncertainty, baseline results, perturbation support, matched-control definition, and reasons for inclusion or exclusion.

## Stop conditions

Do not make a functional claim where the model is uncalibrated, the region is poorly mappable, the prediction depends on one fragile assay, the result disappears under reasonable nuisance controls, or independent validation contradicts it.
