# Research proposal

## Working title

**Beyond the Annotated Genome: A Context-Dependent and Information-Theoretic Framework for Investigating Distributed Regulatory Architecture**

## Abstract

Functional genomics has greatly expanded the catalogue of candidate regulatory elements, yet annotation remains incomplete across cell types, developmental states, perturbations, and assay modalities. This project will investigate whether some poorly characterized genomic regions exert regulatory influence that is conditional on cellular context or distributed across interacting elements. We propose a framework that separates latent regulatory state from assay-specific measurements, models context-dependent network dynamics, and estimates conditional information and network-mediated influence with explicit uncertainty. A staged validation programme will use synthetic regulatory systems with known ground truth, public functional-genomics resources, and independent perturbation datasets. The framework will be compared with sequence-based predictors, activity-based enhancer-to-gene methods, conservation scores, and simpler statistical/network baselines. The project will not assume that unannotated sequence is functional; it will explicitly model inactive, redundant, unsupported, and unresolvable regions. Genome-wide discovery will proceed only if identifiability, calibration, external validity, and incremental predictive value are demonstrated.

## Background and rationale

Regulatory function is measured indirectly and through assays with different sensitivities, resolutions, and biases. Chromatin accessibility, histone modifications, transcription-factor occupancy, transcription, chromatin contacts, and perturbation responses are related but non-equivalent observations. A region may be weakly annotated because it is inactive, because its activity is restricted to an unmeasured context, because its mechanism or target is unresolved, or because available assays fail to detect it.

A useful framework must therefore distinguish biological absence from absence of evidence. It must also avoid equating a high-dimensional model output with mechanistic proof.

## Central question

Can a context-aware model identify regulatory regions and modules that are systematically under-characterized by conventional annotation, while predicting when and how their influence emerges?

## Hypotheses

**H1 — Context dependence.** Some poorly annotated regions have reproducible regulatory activity or influence in specific contexts that is obscured by context-aggregated analyses.

**H2 — Distributed influence.** Some regulatory outputs depend on combinations of elements, so marginal single-element scores fail to capture their conditional contribution.

**H3 — Network propagation.** Perturbing a subset of candidate regions produces downstream effects through indirect regulatory paths that can be predicted better by a context-dependent network model than by local activity alone.

**H4 — Evidence discordance is informative.** Disagreement among contemporary functional evidence, evolutionary evidence, and model-based predictions can identify both overlooked biology and model failure. Discordance is a prioritization signal, not proof of function.

All hypotheses are falsifiable. Failure to outperform baselines or obtain independent perturbation support will count against them.

## Operational terminology

We use four overlapping descriptors:

1. **Annotation-dark:** absent or weakly represented in the chosen annotation resources.
2. **Context-dark:** evidence is restricted to particular cell states, tissues, developmental stages, or perturbations.
3. **Mechanism-dark:** an effect is observed but its target or mechanism is unresolved.
4. **Evidence-dark:** data are insufficient, inconsistent, or technically inadequate for a conclusion.

A separate **supported-low-influence** category is required for regions with adequate measurement and consistent evidence of low influence. Evidence-dark must never be interpreted as inactive.

## Specific aims

### Aim 1 — Establish the scientific gap

Conduct a systematic, reproducible review of sequence-to-function models, regulatory element catalogues, enhancer-to-gene linking, perturbation screens, dynamic regulatory networks, and information-theoretic methods. Define precisely which task is not already solved and select strong comparators before model development.

### Aim 2 — Specify and test the mathematical model

Develop a constrained context-dependent latent state-space model with assay-specific observation likelihoods. Establish identifiability conditions, parameter-recovery behavior, uncertainty calibration, and failure modes using synthetic systems.

### Aim 3 — Validate against independent functional data

Integrate public regulatory annotations with preserved provenance. Evaluate predictions against perturbation-derived regulatory links and responses, using strict separation between training, model selection, and final validation data.

### Aim 4 — Discover and characterize candidate regulatory modules

Only after successful validation, prioritize regions and modules with high-confidence evidence of context-dependent or distributed influence despite weak conventional annotation. Report candidates, uncertainty, evidence provenance, and credible negatives.

## Expected outputs

- A transparent mathematical specification.
- A tested synthetic benchmark suite with known ground truth.
- Reproducible data manifests and preprocessing workflows.
- A benchmark comparison and ablation study.
- A candidate atlas only if supported by validation.
- A manuscript with explicit limitations and negative results.

## Scope boundaries

The first paper will not attempt to explain all noncoding DNA, replace experimental validation, or build an unconstrained genome-scale foundation model. It will not use conservation as a proxy for function or observational mutual information as causal proof. Initial implementation will target manageable subsets and ordinary computational resources.

## Decision gate

Proceed to external biological discovery only if synthetic parameter recovery is adequate for the intended claims, uncertainty is calibrated, and the model provides measurable incremental value on held-out data. Otherwise revise or narrow the model.
