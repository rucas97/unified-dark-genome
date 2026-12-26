# ENCODE CRISPRi empirical validation: data intake protocol v0

## Why this resource

The ENCODE4 multicenter analysis assembled 108 noncoding CRISPR screens with more than 540,000 perturbations across 24.85 Mb. Its K562 analysis includes 332 functionally confirmed CRE–gene links. This is a substantial existing benchmark, not an unclaimed discovery resource. UDGM must demonstrate incremental value beyond published analyses and strong existing methods.

Primary study: Yao et al., Nature Methods (2024), DOI: 10.1038/s41592-024-02216-7.

## First pilot: K562 C19orf43 Flow-FISH

ENCODE experiment ENCSR650GUQ is associated with analysis ENCAN591FIN. The analysis record exposes released TSV files with output type "guide quantifications", K562 biosample metadata, and hg19 assembly. The file aliases identify C19orf43 guide-level quantification files across biological and technical/PCR replicates. The initial manifest records eight candidate files and the metadata visible in the ENCODE analysis record.

This is a better initial intake target than a screen for which no processed file inventory has yet been established. However, it is not ready for quantitative analysis until the metadata inspector is run and the actual file headers, schemas, replicate mapping, checksums, and audit records are verified. Technical PCR replicates must not be treated as independent biological replicates.

Manifest: data/manifests/encode_encsr650guq.json.

## Secondary candidate: MYC HCR-FlowFISH

ENCODE accession ENCSR580ZYW is a K562 MYC full-tiling CRISPRi HCR-FlowFISH screen. The portal summary reports two isogenic replicates, doxycycline treatment, matched control ENCSR311XHA, and elements accession ENCSR414XQE. Its portal file inventory was not available in the text snapshot inspected, so it remains secondary until the ENCODE API confirms usable processed files.

## Intake sequence

1. Query the ENCODE experiment JSON endpoint using scripts/inspect_encode_experiment.py.
2. Inspect files attached directly to the experiment and files attached to linked analysis records.
3. Retain released, non-superseded processed guide-quantification outputs suitable for the question.
4. Inspect audit objects, assembly, file format, output type, biological/technical replicate mapping, md5 checksums, and file sizes.
5. Download only selected processed files after recording exact accessions and checksums in the manifest.
6. Inspect headers and small samples before designing a normalized schema. Do not assume guide-level and region-level outputs are interchangeable.
7. Preserve original files unchanged; store derived files separately with script version, command, and input checksums.
8. Verify coordinate convention and guide-to-element mapping from the reference elements file before any overlap with SCREEN/cCRE annotations.
9. Keep biological replicate, technical replicate, guide, element, target gene, cell context, perturbation modality, and readout as distinct fields.
10. Do not pool screens with different readouts (e.g., Flow-FISH expression vs growth selection) as if they measured the same phenotype.
11. Freeze discovery/tuning partitions and a genuinely untouched validation split before model fitting.

## First analysis questions

- Can we reproduce published guide/element-level effect estimates and functional CRE calls?
- How do effects vary across guides and biological replicates?
- Which candidate regions are unannotated or weakly annotated in the exact matching K562 context?
- Does a context-aware or network-based model improve held-out perturbation-effect prediction over distance, activity, ABC-style, and published screen-analysis baselines?
- Are apparent multi-element interactions supported by explicit paired perturbations, or merely inferred from separate single-element screens?

## Stop conditions

Do not begin model fitting if selected files lack interpretable guide/element identifiers, replicate provenance, or coordinate metadata. Do not infer absence of function from a non-significant screen result without considering power, guide efficacy, assay sensitivity, and tested context. Do not call a region dark until its annotation status has been computed against a versioned, biosample-matched reference.


## Schema audit update (2026-12-26)

The experiment-level endpoint returned 16 files: eight FASTQs and eight guide-quantification TSVs. The processed files identified directly on ENCSR650GUQ are binB files only, with four PCR/technical replicates nested in each of two biological replicates. The experiment links elements reference ENCSR438GFA.

Two reference inputs have now been downloaded and locally checksum-verified:
- ENCFF287WXB: guide sequence / OligoID reference, five observed columns (`chr`, `start`, `end`, `GuideSequence`, `OligoID`).
- ENCFF647EBF: OligoID-to-target interval mapping, two observed columns (`OligoID`, `target`).

The upstream EngreitzLab pipeline README identifies the guide-design `score` column as unused by the pipeline. The blank fifth field seen in some guide-quantification rows is consistent with this design score, not a missing Flow-FISH response. Preserve blanks as missing; do not impute zero or filter guides on this field alone. Exact positional mapping across the full headerless 17-column output remains to be confirmed.

See `docs/ENCODE_C19ORF43_SCHEMA_AUDIT.md` for checksums, field interpretation, and remaining stop conditions. **BinA has now been located independently:** the related series `ENCSR101JKC` identifies `ENCSR308OSK` (analysis `ENCAN068EET`) as the K562 C19orf43 binA experiment. Its inventory reports eight guide-quantification files across two biological replicates and four PCR replicates per biological replicate. A provisional intake manifest is recorded at `data/manifests/encode_encsr308osk.json`; individual file metadata and checksums remain pending.


## BinA/binB paired-fraction intake update (2026-12-26)

The C19orf43 functional-characterization series `ENCSR101JKC` links the binA experiment `ENCSR308OSK` / analysis `ENCAN068EET` with the binB experiment `ENCSR650GUQ` / analysis `ENCAN591FIN`. The binA inventory reports eight guide-quantification TSV accessions: `ENCFF409JKF`, `ENCFF578SHH`, `ENCFF026QAO`, `ENCFF116UUT`, `ENCFF386PMA`, `ENCFF675XRK`, `ENCFF505OUX`, and `ENCFF288ZDV`. Individual ENCODE file records have now been retrieved for all eight: all are released TSV guide-quantification files on hg19, and their biological/PCR replicate assignments match the aliases. Exact MD5 checksums and byte sizes are recorded in `data/manifests/encode_encsr308osk.json`. Local download and checksum verification are still pending.

Treat binA and binB as paired sorted fractions, not as independent biological replicates. Before calculating expression effects, verify the exact sorting-bin definitions and the upstream pipeline's normalization and fraction-combination procedure. The series inventory also lists binC–binF experiments; these are not included in the current binA/binB pilot until their scientific role and metadata are assessed. See `docs/ENCODE_C19ORF43_SCHEMA_AUDIT.md`.


The binA individual-file metadata gate is complete: all eight records are individually verified as released, hg19 guide-quantification TSVs. Proceed to download only through the checksum-verifying manifest downloader; do not mark the files locally verified until byte size and MD5 pass.


## Local binA acquisition verified (2026-12-26)

The eight binA guide-quantification TSVs were downloaded locally using `scripts/download_encode_manifest.py` with manifest `data/manifests/encode_encsr308osk.json`. The command reported `verified: true` for every accession after checking both exact byte size and MD5 against the manifest. The local acquisition gate is therefore complete for binA. Raw files remain excluded from Git; only manifest metadata and verification status are committed. This does **not** yet make the dataset ready for quantitative analysis: binA/binB sort semantics, full output schema, guide matching, and pipeline normalization/fraction-combination still require confirmation.
