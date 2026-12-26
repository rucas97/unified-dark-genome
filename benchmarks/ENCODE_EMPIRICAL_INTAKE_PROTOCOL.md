# ENCODE CRISPRi empirical validation: data intake protocol v0

## Why this resource

The ENCODE4 multicenter analysis assembled 108 noncoding CRISPR screens with more than 540,000 perturbations across 24.85 Mb. Its K562 analysis includes 332 functionally confirmed CRE–gene links. This is a substantial existing benchmark, not an unclaimed discovery resource. UDGM must demonstrate incremental value beyond the paper's analyses and strong existing methods.

Primary study: Yao et al., Nature Methods (2024), DOI: 10.1038/s41592-024-02216-7.

## Initial pilot candidate

ENCODE accession ENCSR580ZYW is a K562 MYC full-tiling CRISPRi HCR-FlowFISH screen. The portal summary reports two isogenic replicates, doxycycline treatment, a matched control accession (ENCSR311XHA), an elements accession (ENCSR414XQE), and a GRCh38 screened interval on chr8. GEO cross-reference: GSE322380.

This is a candidate pilot, not yet a quantitative dataset in this repository. The visible portal summary is not a substitute for inspecting the ENCODE API file inventory. File accessions, file formats, output types, checksums, replicate associations, and audit flags remain to be verified.

## Intake sequence

1. Query the ENCODE experiment JSON endpoint using scripts/inspect_encode_experiment.py.
2. Enumerate every file and retain only released files with suitable processed output types for the intended question.
3. Inspect the ENCODE audit object, assembly, file format, output type, replicate mapping, md5 checksum, and file size.
4. Download only the selected processed files after recording their exact accessions and checksums in the manifest.
5. Inspect headers and a small sample before designing a normalized schema. Do not assume guide-level and region-level outputs are interchangeable.
6. Preserve original files unchanged; store derived files separately with script version, command, and input checksums.
7. Validate genome assembly and coordinate convention before any overlap with SCREEN/cCRE annotations.
8. Keep biological replicate, technical replicate, guide, element, target gene, cell context, perturbation modality, and readout as distinct fields.
9. Do not pool screens with different readouts (e.g., Flow-FISH expression vs growth selection) as if they measured the same phenotype.
10. Freeze a discovery/tuning split and a genuinely untouched validation split before model development.

## First analysis questions

- Can we reproduce published guide/element-level effect estimates and functional CRE calls?
- How do effects vary across guides and biological replicates?
- Which candidate regions are unannotated or weakly annotated in the exact matching K562 context?
- Does any context-aware or network-based model improve held-out perturbation-effect prediction over distance, activity, ABC-style, and published screen-analysis baselines?
- Are apparent multi-element interactions supported by explicit paired perturbations, or merely inferred from separate single-element screens?

## Stop conditions

Do not begin model fitting if the selected files lack interpretable guide/element identifiers, replicate provenance, or coordinate metadata. Do not infer absence of function from a non-significant screen result without considering power, guide efficacy, assay sensitivity, and the tested context. Do not call a region dark until its annotation status has been computed against a versioned, biosample-matched reference.
