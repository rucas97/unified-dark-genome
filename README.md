# Unified Dark Genome

**A computational research programme for discovering context-dependent, distributed regulatory architecture in poorly characterized genomic regions.**

Status: research prototype / methods development. No biological discovery claims have yet been established.

## Research question

Can we identify genomic regions whose regulatory influence is underestimated by current annotations, determine the contexts in which they matter, and test whether their effects emerge through distributed regulatory interactions?

We use *dark genome* as an operational term for regions with incomplete or weak functional characterization—not as a claim that unannotated DNA is functional.

## Core hypothesis

Some regulatory influence is context-dependent and distributed across interacting elements. Consequently, an element's marginal association with an output may underestimate its conditional contribution within a regulatory module. This hypothesis must be tested against redundancy, correlation, assay bias, and strong existing baselines.

## Research principles

- Separate latent biological state from assay-specific observations.
- Treat uncertainty and missing evidence as first-class outputs.
- Distinguish activity, regulatory influence, detectability, and confidence.
- Use perturbation data for functional validation wherever possible.
- Compare against strong sequence, annotation, and network baselines.
- Include credible negative findings; unsupported regions must remain unsupported.
- Preserve dataset provenance, genome builds, biosample metadata, and licensing.
- Do not claim causality from observational information measures.

## Initial work packages

1. **Scientific audit:** map the existing literature and define a falsifiable novelty claim.
2. **Formal model:** specify context-dependent latent dynamics and observation models.
3. **Synthetic benchmark:** generate regulatory systems with known ground truth.
4. **Identifiability and calibration:** test parameter recovery, uncertainty, and failure modes.
5. **External validation:** evaluate against public annotations and independent perturbation screens.
6. **Discovery:** only after validation, characterize high-confidence annotation-discordant candidates.

## Repository map

- `docs/`: proposal, model, validation, assumptions, and decision records.
- `src/`: implementation modules (to be added after specifications stabilize).
- `simulations/`: synthetic regulatory worlds and ground-truth generators.
- `benchmarks/`: baseline definitions and evaluation protocols.
- `data/manifests/`: dataset manifests; do not commit large raw datasets.
- `validation/`: independent validation configurations and results.
- `tests/`: unit, simulation, and reproducibility tests.
- `manuscript/`: manuscript source and supplementary material.

## First-paper success criteria

A first paper should make a defensible biological or methodological discovery, not merely publish a score. At minimum it must demonstrate:

- reproducible recovery of known structure in synthetic systems;
- calibrated uncertainty and robust behavior under realistic missingness;
- incremental value over well-chosen baselines on held-out data;
- independent perturbation support for a prespecified set of predictions;
- transparent reporting of negative results and limitations.

If these criteria are not met, the model or claim will be revised rather than promoted.

## Current status

The repository is being initialized. The mathematical specification and novelty audit are provisional research documents, not validated results. No raw biological datasets, trained models, or discovery claims are included yet.

## Citation

Citation metadata will be updated when a stable release or manuscript is available. See [CITATION.cff](CITATION.cff).

## License

Code: MIT. Documentation: CC BY 4.0. Third-party datasets retain their own licenses and terms; see [data references](data/references/README.md).
