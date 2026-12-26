# Validation strategy

## Overview

Validation is staged. No genome-wide discovery claims should be made until the synthetic, statistical, and external validation gates have been passed.

## Stage A — Synthetic regulatory worlds

Construct generators with known ground truth covering:

- sparse and dense regulatory graphs;
- redundant, cooperative, antagonistic, and context-specific elements;
- indirect network paths and feedback;
- transient and persistent states;
- evolutionary conservation and turnover;
- heterogeneous assay sensitivity, noise, batch effects, and missingness;
- confounding and correlated features;
- inactive and genuinely low-influence regions.

Evaluate edge recovery, influential-node precision/recall, perturbation-response prediction, parameter recovery, interval coverage, calibration, false discovery rate, and robustness to missing assays. Include deliberately misspecified generators.

## Stage B — Public functional-genomics evidence

Candidate resources include:

- ENCODE SCREEN / cCREs: https://screen.wenglab.org/
- FANTOM5: https://fantom.gsc.riken.jp/5/
- GTEx: https://gtexportal.org/
- 4D Nucleome: https://www.4dnucleome.org/

Each dataset requires a manifest recording accession, source URL, release/version, genome assembly, assay, biosample, processing pipeline, sample size, license/terms, checksums where feasible, and transformations applied. Assays are not interchangeable. Missing values must not be imputed as biological absence without an explicit model.

## Stage C — Perturbation-based validation

Prioritize independent CRISPRi/CRISPRa or other perturbation datasets with clear guide design, controls, biosample identity, target readouts, and genomic coordinates. Evaluate:

- ranking of functionally supported regulatory regions;
- target-gene assignment;
- direction and magnitude of response where measurable;
- context-specific prediction;
- performance on weakly annotated regions;
- uncertainty calibration and false discovery rate.

Perturbation datasets used for training or model selection cannot also serve as untouched final validation. Document overlap between training resources and benchmark labels.

A potentially useful published ENCODE multicenter noncoding CRISPRi resource and GEO accession GSE216577 should be investigated during the data audit; availability, exact scope, metadata, and suitability must be verified before inclusion.

## Stage D — Comparators and ablations

Pre-register comparator implementations and versions. Candidate comparators:

- sequence-to-function predictors (e.g. Enformer, Borzoi, AlphaGenome where access and licensing permit);
- ENCODE cCRE and activity annotations;
- Activity-by-Contact-style enhancer-to-gene linking;
- conservation-only scores;
- static feature classifiers;
- correlation and simpler network models.

Do not assume any comparator is available as a freely usable local dependency. Record API restrictions, computational requirements, and evaluation parity.

Ablations remove, one at a time, context hierarchy, latent dynamics, conditional-information terms, network propagation, evolutionary priors, and assay-specific observation models.

## Stage E — Leakage-resistant evaluation

- Split by chromosome or genomic blocks; keep overlapping windows and linked loci together.
- Hold out biosamples or cell types to test context transfer.
- Use independent perturbation datasets for final evaluation.
- Keep the final test set untouched during feature selection and tuning.
- Match negative controls for length, GC, repeats, mappability, and TSS distance.
- Correct for multiple testing and report confidence intervals.
- Test sensitivity to annotation coverage and assay availability.

## Go/no-go criteria

Before discovery, require:

1. Adequate parameter recovery in the intended synthetic regimes.
2. Calibrated uncertainty and controlled false discovery under nulls.
3. Robustness to realistic missingness and nuisance covariates.
4. Measurable incremental performance over strong baselines on held-out data.
5. Independent perturbation support for a prespecified prediction set.

Thresholds and primary metrics must be selected before final evaluation, not tuned after seeing the test results. If these conditions fail, narrow or revise the claims.
