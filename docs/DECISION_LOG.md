# Research decision log

This file records decisions that materially affect the scientific scope. Add dated entries; do not silently rewrite the rationale for earlier decisions.

## 2026-12-26 — Project initialization

- Created an independent research repository: `rucas97/unified-dark-genome`.
- Scope: context-dependent and distributed regulatory architecture in poorly characterized genomic regions.
- Explicitly separate from GenomicsOps and previous SIMALR/T1D work.
- First milestone: novelty audit, formal specification, synthetic benchmark, and identifiability tests.
- No genome-wide discovery or functional claims before validation gates.
- Use a multi-dimensional evidence profile rather than a premature composite darkness score.
- Treat conditional information as predictive/statistical evidence, not causal proof.
- Keep raw datasets out of Git; use provenance-aware manifests.
- Code license proposed as MIT; documentation as CC BY 4.0; third-party data retain original terms.

## Open decisions

- Exact biological system and first benchmark context.
- Discrete-time versus continuous-time state-space implementation.
- Bayesian inference versus regularized approximation for the first prototype.
- Primary perturbation dataset and independent holdout.
- Exact primary endpoint and pre-registered success thresholds.
