# Competitive landscape and preliminary novelty audit

**Audit date:** 2026-12-26  
**Status:** preliminary primary-literature review; not a systematic review.

## Executive conclusion

The broad claim that existing methods fail to represent context-dependent regulatory architecture is not defensible. Powerful models already integrate long-range sequence context, multiple molecular modalities, and cell-type information. Enhancer-to-gene models already combine activity and chromatin contact, and large CRISPRi collections provide direct perturbational evidence.

The most promising potential gap is narrower: **whether context-dependent, multi-element regulatory modules have perturbation effects that are not adequately captured by element-wise or additive enhancer-to-gene predictions, and whether a calibrated dynamical model can predict those effects in held-out contexts.** This is a hypothesis to test, not an established gap.

The project must not promise to discover large numbers of functional elements outside all existing annotations. In the large ENCODE noncoding CRISPRi analysis, 862 of 865 functionally identified CREs were within 500 bp of open-chromatin or enhancer-like annotations. That result is a direct warning against building the paper around an assumption that most functional dark-genome elements are annotation-invisible.

## Primary comparator evidence

| Method / resource | What it already does | Consequence for this project |
|---|---|---|
| AlphaGenome (2026) | Predicts thousands of tracks across 11 modalities from 1 Mb sequence, at up to single-base resolution; strong performance across genome-track and variant-effect benchmarks. | Do not position UDGM as a more unified sequence-to-function model. Benchmark against it where accessible. Focus on questions requiring perturbation-derived, context-specific network explanations. |
| Borzoi (2024) | Predicts cell/tissue-specific RNA-seq coverage from DNA sequence and derives variant effects across transcription, splicing, and polyadenylation. | Include as a sequence-to-expression comparator for compatible tasks. |
| Enformer (2021) | Uses long-range sequence context to predict gene expression and chromatin-related outputs; attribution can highlight distal regulatory sequences. | Long-range influence and distal enhancer identification are not novel by themselves. |
| GET (2025) | Learns regulatory syntax from accessibility and sequence across 213 fetal/adult human cell types; predicts expression in unseen cell types and infers TF interactions. | Context generalization and regulatory grammar are already active areas. |
| Activity-by-Contact (2019) | Combines enhancer activity and promoter contact to predict enhancer–gene links, benchmarked against thousands of CRISPRi-FlowFISH tests. | Any proposed module score must be compared with ABC and must show what it adds beyond activity/contact aggregation. |
| ENCODE multicenter noncoding CRISPR screens (2024) | Integrates 108 screens and over 540,000 perturbations; reports 332 functionally confirmed CRE–gene links in K562 and a broader collection of functional regions. | A substantial perturbation benchmark exists. Reuse with strict train/test separation and acknowledge cell-line imbalance and assay heterogeneity. |
| ENCODE SCREEN / cCREs | Provides extensive candidate cis-regulatory element annotations across biosamples. | Use as annotation baseline, not as ground truth for function. |

## Key primary sources

1. Avsec et al. (2026). *Advancing regulatory variant effect prediction with AlphaGenome*. Nature 649, 1206–1218. https://doi.org/10.1038/s41586-025-10014-0
2. de Almeida et al. (2024). *Predicting RNA-seq coverage from DNA sequence as a unifying model of gene regulation*. Nature Genetics. https://doi.org/10.1038/s41588-024-02053-6
3. Avsec et al. (2021). *Effective gene expression prediction from sequence by integrating long-range interactions*. Nature Methods. https://doi.org/10.1038/s41592-021-01252-x
4. Chen et al. (2025). *A foundation model of transcription across human cell types*. Nature. https://doi.org/10.1038/s41586-024-08391-z
5. Fulco et al. (2019). *Activity-by-contact model of enhancer–promoter regulation from thousands of CRISPR perturbations*. Nature Genetics. https://doi.org/10.1038/s41588-019-0538-0
6. Yao et al. (2024). *Multicenter integrated analysis of noncoding CRISPRi screens*. Nature Methods 21, 723–734. https://doi.org/10.1038/s41592-024-02216-7

## Important constraints and caveats

### AlphaGenome

AlphaGenome is a particularly strong comparator: it uses 1 Mb sequence context and predicts a broad set of molecular modalities. Its paper also identifies remaining challenges in distal regulatory effects, context-specific patterns, condition-specific variant effects, and coverage beyond protein-coding genes. These limitations motivate tests but do not automatically establish that UDGM can solve them.

### ENCODE perturbation evidence

The 2024 ENCODE analysis reports 108 screens, more than 540,000 perturbations, and 865 distinct functional regions across the combined screen collection. It notes that 862/865 functionally identified CREs were within 500 bp of open-chromatin or enhancer-like annotations in the annotation set examined. This weakens a simplistic "unannotated means missed functional element" narrative. A better test is whether models improve prediction of perturbation effect sizes, context dependence, or combinations of elements beyond existing annotations and ABC-like baselines.

The dataset is not a balanced map of all human contexts: many experiments were concentrated in K562, and the paper discusses limitations in biosample coverage, screening designs, and readouts. The screen collection therefore cannot establish universal inactivity for untested regions.

### Information-theoretic claims

Conditional mutual information is a measure of conditional statistical dependence, not causal effect. Synergy and redundancy require explicit definitions and estimators; they cannot be inferred from a single inequality involving mutual information. Finite-sample bias, correlated predictors, latent confounding, and model misspecification must be addressed. Perturbation experiments are required for causal claims.

## Revised candidate research question

> In contexts with matched multi-element perturbation data, can a calibrated context-dependent network model predict the effects of perturbing combinations of regulatory elements beyond the predictive performance of element-wise activity, ABC-style linking, sequence-to-function models, and additive baselines?

This question is narrower, testable, and connected to available perturbation evidence. It does not presuppose that dark regions are functional or that synergy is common.

## Prespecified tests required before a novelty claim

1. **Benchmark equivalence:** compare the same loci, biosamples, genome builds, and held-out perturbations across UDGM and baselines.
2. **Additive-vs-interaction test:** compare additive element models against explicitly defined interaction/module models using held-out combinations, not only training fit.
3. **Context transfer:** train on some contexts and evaluate on genuinely held-out biosamples or perturbation contexts.
4. **Annotation-discordant analysis:** stratify candidates by ENCODE cCRE, accessibility, histone-mark, ABC, and sequence-model support. Do not call a candidate "dark" merely because one annotation is absent.
5. **Negative controls:** matched non-targeting guides, inactive regions, shuffled labels, degree-preserving network nulls, and nuisance-matched genomic regions.
6. **Calibration:** evaluate uncertainty and false discovery control, not only AUROC or ranking.
7. **Leakage audit:** prevent overlapping loci, nearby elements, replicate screens, and shared perturbation targets from crossing train/test partitions.

## Decision

**Do not claim novelty yet.** Proceed with synthetic identifiability and recovery tests, then inspect the exact availability and structure of ENCODE perturbation data. The first empirical task should be a reproducible benchmark matrix, not a genome-wide atlas or a new composite "darkness" score.
