# Unified Dark Genome

**A computational research programme for discovering context-dependent, distributed regulatory architecture in poorly characterized genomic regions.**

Status: early research prototype / methods development. No biological discovery claims have been established.

## Research question

Can we identify genomic regions whose regulatory influence is underestimated by current annotations, determine the contexts in which they matter, and test whether their effects emerge through distributed regulatory interactions?

We use *dark genome* as an operational term for regions with incomplete or weak functional characterization—not as a claim that unannotated DNA is functional.

## Core hypothesis

Some regulatory influence is context-dependent and distributed across interacting elements. An element's marginal association with an output may therefore underestimate its conditional contribution within a regulatory module. This must be tested against redundancy, correlation, assay bias, and strong existing baselines.

## Current implementation

- A reproducible synthetic multi-context network generator with known adjacency, signed weights, exogenous context drives, latent trajectories, and noisy observations.
- A transparent lagged-linear network-recovery baseline and a factorial stress-test grid over noise, trajectory length, network density, and context specificity.
- A four-arm pairwise perturbation benchmark with Benjamini-Hochberg FDR control for detecting non-additivity.
- A stable linear-network benchmark that decomposes direct and indirect perturbation propagation paths when the ground-truth network is known.
- A two-element response-pattern benchmark for additive, redundant, cooperative, and antagonistic synthetic modules, with confusion matrices and replication/noise stress tests.
- An integrated context-dependent network stress test combining indirect paths, context-specific edge modulation, nonlinear mediator dynamics, pairwise perturbation terms, assay noise, and missing observations.
- An ENCODE empirical-data intake layer: a manifest for the file-backed K562 C19orf43 CRISPRi Flow-FISH pilot (ENCSR650GUQ / ENCAN591FIN), a manifest schema, and an API inspector that follows linked analyses to retrieve processed-file metadata.
- Automated tests covering reproducibility, validation failures, known-truth recovery, FDR behavior, path decomposition, mechanism-pattern classification, integrated perturbation stress tests, and ENCODE metadata parsing.

The simulators are controlled mathematical testbeds, not mechanistic models of chromatin biology. In particular, a non-additive four-arm contrast does not by itself establish cooperation, redundancy, or antagonism in a biological system. The baseline estimators are deliberately transparent starting points, not the proposed final model. Empirical validation and comparisons with strong external baselines remain outstanding.

## Research principles

- Separate latent biological state from assay-specific observations.
- Treat uncertainty and missing evidence as first-class outputs.
- Distinguish activity, regulatory influence, detectability, and confidence.
- Use perturbation data for functional validation wherever possible.
- Compare against strong sequence, annotation, and network baselines.
- Include credible negative findings; unsupported regions must remain unsupported.
- Preserve dataset provenance, genome builds, biosample metadata, and licensing.
- Do not claim causality from observational information measures.

## Work packages

1. **Scientific audit:** map existing literature and define a falsifiable novelty claim.
2. **Formal model:** specify context-dependent latent dynamics and observation models.
3. **Synthetic benchmark:** generate regulatory systems with known ground truth.
4. **Identifiability and calibration:** test parameter recovery, uncertainty, and failure modes.
5. **External validation:** evaluate public annotations and independent perturbation screens. The first empirical intake candidate is ENCSR650GUQ; quantitative analysis is blocked until the ENCODE API inventory, file schemas, checksums, replicate provenance, and coordinate conventions are verified. ENCSR580ZYW remains a secondary candidate.
6. **Discovery:** only after validation, characterize high-confidence annotation-discordant candidates.

## Repository map

- `docs/`: proposal, model, validation, assumptions, and decision records.
- `src/unified_dark_genome/`: research package and simulation modules.
- `benchmarks/`: baseline definitions and evaluation protocols.
- `data/manifests/`: dataset manifests; do not commit large raw datasets.
- `validation/`: independent validation configurations and results.
- `tests/`: unit, simulation, and reproducibility tests.
- `manuscript/`: manuscript source and supplementary material.

## First-paper success criteria

A first paper should make a defensible biological or methodological discovery, not merely publish a score. At minimum it must demonstrate reproducible recovery of known structure in synthetic systems; calibrated uncertainty and robust behavior under realistic missingness; incremental value over well-chosen baselines on held-out data; independent perturbation support for prespecified predictions; and transparent reporting of negative results and limitations.

If these criteria are not met, the model or claim will be revised rather than promoted.

## Citation

Citation metadata will be updated when a stable release or manuscript is available. See [CITATION.cff](CITATION.cff).

## License

Code: MIT. Documentation: CC BY 4.0. Third-party datasets retain their own licenses and terms; see [data references](data/references/README.md).
