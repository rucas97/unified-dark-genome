# Competitive landscape and novelty audit

## Purpose

This is a living audit, not a claim that the proposed framework is novel. The field already contains powerful sequence-to-function, enhancer-linking, regulatory-network, and perturbation approaches. The project must establish an incremental contribution against them.

## Relevant method families

- **Sequence-to-function models:** Enformer, Borzoi, and AlphaGenome predict functional genomic readouts or variant effects from sequence. These are important high-capacity comparators.
- **Regulatory element catalogues:** ENCODE cCREs and SCREEN provide extensive candidate regulatory annotations.
- **Enhancer-to-gene linking:** Activity-by-Contact and related methods combine activity and contact evidence.
- **Transcriptomic foundation models:** GET and related systems model transcription across cell types.
- **Regulatory network inference:** many statistical, dynamical, and machine-learning methods infer gene/regulatory networks.
- **Information theory:** mutual information, conditional mutual information, and information decomposition have established uses in biological systems.

## Candidate differentiating contribution

The potential contribution is not any single ingredient. It is a rigorously validated integration of:

1. assay-aware latent regulatory states;
2. context-dependent network dynamics;
3. conditional predictive information and distributed module analysis;
4. perturbation-derived network influence;
5. evolutionary evidence as a cautious prior;
6. explicit separation of biological influence, detectability, and confidence.

This combination is only meaningful if it yields a measurable gain or a new, independently supported biological insight.

## Novelty questions to resolve

- What do existing methods already predict for the same loci and contexts?
- Do they model distributed conditional contributions or simply aggregate activity?
- Can the proposed model identify context-specific effects missed by strong baselines?
- Does it predict perturbation outcomes better, with calibrated uncertainty?
- Does the method discover supported candidates in regions with weak existing annotation?
- Is any apparent gain explained by data leakage, annotation density, or cell-type imbalance?

## Required literature audit

For each method, record the primary paper, version/date, input data, output task, genome build, training data overlap, access constraints, evaluation datasets, and known limitations. Search primary literature and documentation; record search date and inclusion criteria in a dedicated audit table before asserting a gap.

## Initial comparator list

Enformer; Borzoi; AlphaGenome; GET; Activity-by-Contact; ENCODE SCREEN/cCREs; conservation-based baselines; static feature models; simple correlation and regularized network inference.

The comparator set should be revised based on the exact prediction task and available independent validation data.
