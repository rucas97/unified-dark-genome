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

The upstream EngreitzLab pipeline README identifies the guide-design `score` column as unused by the pipeline, but this does **not** establish the meaning of field 5 in the separate 17-column guide-quantification TSVs. A subsequent audit of all 16 binA/binB files found that field 5 varies across PCR libraries for every guide key with complete values, is integer-valued and nonnegative, and has biological-replicate-concordant missingness. This rejects the earlier positional equivalence with a fixed guide-design score. The field is provisionally count-like and library-specific; its exact mapping to the upstream per-library `count` remains unconfirmed. Preserve values and blanks as observed; do not impute or aggregate until the output-generation lineage is verified.

See `docs/ENCODE_C19ORF43_SCHEMA_AUDIT.md` for checksums, field interpretation, and remaining stop conditions. **BinA has now been located independently:** the related series `ENCSR101JKC` identifies `ENCSR308OSK` (analysis `ENCAN068EET`) as the K562 C19orf43 binA experiment. Its inventory reports eight guide-quantification files across two biological replicates and four PCR replicates per biological replicate. A provisional intake manifest is recorded at `data/manifests/encode_encsr308osk.json`; individual file metadata and checksums have been verified, and all eight files were downloaded locally with MD5 and byte-size verification.


## BinA/binB paired-fraction intake update (2026-12-26)

The C19orf43 functional-characterization series `ENCSR101JKC` links the binA experiment `ENCSR308OSK` / analysis `ENCAN068EET` with the binB experiment `ENCSR650GUQ` / analysis `ENCAN591FIN`. The binA inventory reports eight guide-quantification TSV accessions: `ENCFF409JKF`, `ENCFF578SHH`, `ENCFF026QAO`, `ENCFF116UUT`, `ENCFF386PMA`, `ENCFF675XRK`, `ENCFF505OUX`, and `ENCFF288ZDV`. Individual ENCODE file records have now been retrieved for all eight: all are released TSV guide-quantification files on hg19, and their biological/PCR replicate assignments match the aliases. Exact MD5 checksums and byte sizes are recorded in `data/manifests/encode_encsr308osk.json`. Local download and checksum verification are complete for all eight binA files.

Treat binA and binB as paired sorted fractions, not as independent biological replicates. Before calculating expression effects, verify the exact sorting-bin definitions and the upstream pipeline's normalization and fraction-combination procedure. The series inventory also lists binC–binF experiments; these are not included in the current binA/binB pilot until their scientific role and metadata are assessed. See `docs/ENCODE_C19ORF43_SCHEMA_AUDIT.md`.


The binA individual-file metadata gate is complete: all eight records are individually verified as released, hg19 guide-quantification TSVs. Proceed to download only through the checksum-verifying manifest downloader; do not mark the files locally verified until byte size and MD5 pass.


## Local binA acquisition verified (2026-12-26)

The eight binA guide-quantification TSVs were downloaded locally using `scripts/download_encode_manifest.py` with manifest `data/manifests/encode_encsr308osk.json`. The command reported `verified: true` for every accession after checking both exact byte size and MD5 against the manifest. The local acquisition gate is therefore complete for binA. Raw files remain excluded from Git; only manifest metadata and verification status are committed. This does **not** yet make the dataset ready for quantitative analysis: full output schema/field lineage, complete sorted-bin inventory, sort-parameter provenance, guide-to-OligoID reconciliation, and pipeline normalization/fraction-combination still require confirmation.


## Complete C19orf43 sorted-bin inventory (2026-12-26)

A user-run query of the ENCODE functional-characterization series `ENCSR101JKC` resolved six distinct K562 C19orf43 Flow-FISH experiments, with aliases explicitly identifying sorted fractions A–F:

| Fraction | Functional-characterization experiment | Alias suffix |
|---|---|---|
| A | ENCSR308OSK | binA |
| B | ENCSR650GUQ | binB |
| C | ENCSR972IXB | binC |
| D | ENCSR435XPQ | binD |
| E | ENCSR680YMO | binE |
| F | ENCSR060KBF | binF |

For each of the six experiments, the returned individual file records include eight released guide-quantification TSVs (hg19): biological replicates 1 and 2, each with PCR replicates 1–4. Thus the complete metadata inventory is 48 processed guide-quantification files across six fractions. The C–F records are now confirmed as belonging to the same C19orf43/K562 Flow-FISH series; they are no longer merely speculative candidates.

This establishes metadata coverage, not local acquisition. Only A and B were previously downloaded and checksum-verified. C–F still require retrieval and local MD5/byte-size verification before analysis. The sort-parameter file and exact mapping of the 17-column quantification schema remain unresolved. Do not fit the upstream MLE until the full six-bin count matrix and matching sort parameters are available.


## Complete six-bin local acquisition verified (2026-12-26)

The C–F manifest builder validated eight released hg19 guide-quantification TSVs per fraction (two biological replicates × four PCR replicates). All 32 were downloaded. A separate local verification recomputed file sizes and MD5 checksums for every C–F manifest entry and returned **32 entries, 32 verified, zero problems**. Combined with the previously verified A–B files, the complete A–F set of 48 processed guide-quantification TSVs is now locally acquired and checksum-verified.

This closes the data-acquisition gate, not the analysis gate. Preserve the raw files unchanged and excluded from Git. Before quantitative reconstruction, still obtain the matching sort-parameter file and establish the exact 17-column schema and field-5 lineage; then reproduce the upstream per-biological-replicate PCR aggregation and MLE inputs.


## Six-fraction structural audit completed (2026-12-26)

The local structural audit `scripts/audit_c19orf43_six_bin_structure.py` completed successfully on all 48 checksum-verified A–F guide-quantification TSVs. Every file contains 11,613 rows and 11,613 unique composite keys (zero duplicates). All eight files within each fraction have identical key sets, and all 15 pairwise comparisons between fractions have 11,613 shared keys with zero fraction-specific keys.

The composite key uses 1-based fields 4, 7, and 12–17. This demonstrates complete structural matching under the audit's key definition; canonical OligoID identity still requires explicit reconciliation to the ENCODE reference files. The audit output was written locally to `results/encode_c19orf43_six_bin_structural_audit.json`; raw TSVs and local derived results are not committed.

**Intake status:** acquisition/checksum verification and six-fraction structural matching are complete. A matched guide-by-fraction data structure is now feasible. Quantitative reconstruction remains blocked pending exact 17-column schema/field-5 lineage, OligoID reconciliation, exact sorter parameters, and the upstream normalization and fraction-combination procedure. Preserve PCR replicates within biological replicates; do not treat the eight files per fraction as eight independent biological replicates.


## Canonical guide identity established (2026-12-26)

A reproducible audit now reconciles all 48 A–F quantification TSVs to the ENCODE guide and target references. The guide reference `ENCFF287WXB` contains 77,403 unique GuideSequence/OligoID pairs with one-to-one mappings. The target reference `ENCFF647EBF` contains 77,734 unique OligoID/target pairs, with no OligoID assigned multiple target labels.

In every quantification file, 1-based field 14 matches all 11,613 observed guide sequences exactly. Every sequence maps to one OligoID, and every resulting OligoID maps to one target label. No unmatched or ambiguous joins were observed; the same 11,613-sequence set occurs in all 48 files. The canonical identity chain is quantification field 14 → guide-reference OligoID → target-reference target.

Field 15 is not interchangeable with field 14: it matches field 14 for 11,339 rows and differs for 274 rows in every file. Preserve it separately pending schema provenance. Reproduce the audit with `scripts/audit_c19orf43_canonical_guide_crosswalk.py`.

**Updated gate:** canonical guide identity and target linkage are established. Quantitative reconstruction remains blocked by field-5 provenance, exact field schema, sorter parameters, and upstream normalization/fraction-combination procedures.


## Field-14 / field-15 sequence discrepancy characterized (2026-12-26)

A cross-file diagnostic of all 48 A–F guide-quantification TSVs resolved the previously open field-15 discrepancy. Each file has 11,339 exact field-14/field-15 matches and 274 mismatches. Across the full dataset there are 274 distinct mismatched pairs, and every pair recurs in all 48 files (13,152 mismatch observations). In every discrepant pair, field 15 is exactly field 14 with one additional leading G. The distinct pairs comprise 131 20→21 nt transitions and 143 21→22 nt transitions. No other mismatch relationship was observed.

This is a consistent sequence-representation difference, not evidence of file corruption. It is compatible with a leading-G-prefixed guide representation, but the exact field label and construct/pipeline semantics are not established by sequence comparison alone. Preserve both fields verbatim. Continue to use field 14 as the canonical join key because it is the field that matches the ENCODE guide-reference GuideSequence exactly across all 48 files; do not trim, rewrite, or substitute field 15.

This resolves the structural discrepancy but does not resolve the complete 17-column schema or field-5 lineage, and does not authorize PCR aggregation, expression-effect calculation, or MLE fitting.


## ENCODE guide-quantification field schema identified (2026-12-26)

The 17-column layout is specified in the ENCODE CRISPR working-group format definition (`https://github.com/oh-jinwoo94/ENCODE/blob/main/guide_quant_format.txt`). The positional mapping is: 1–3 PAM chromosome/start/end; 4 unique guide name; 5 `SeqCounts` (sequencing counts for the guide in the collected population); 6 perturbation-target strand; 7 perturbation-target ID; 8–13 measured-gene TSS and gene identity; 14 `guideSpacerSeq` (protospacer); 15 `guideSeq` (synthesized guide sequence, with an optional 5-prime G only if included in synthesis design); 16 `guideType`; 17 `Notes`.

This confirms field 5 as the per-library guide sequencing-count field, rather than a guide-design score. It also explains the field-14/field-15 pattern: field 14 is the protospacer and matches the ENCODE guide reference's `GuideSequence`; field 15 is the synthesized guide representation. The 274 leading-G additions across all files are consistent with the documented optional synthesis G, while 11,339 guides have identical strings in both fields.

**Outstanding exception:** the format defines `SeqCounts` as an unsigned integer, but 35 targeting rows in each of the four binA biological-replicate-2 PCR files and 61 targeting rows in each of the four binB biological-replicate-2 PCR files have blank field 5. Preserve those blanks as missing and investigate their provenance; do not convert them to zero without evidence. The official schema and upstream workflow aggregation rule now identify what field 5 represents, but the blank-value anomaly still blocks a validated PCR-summed count matrix.

Sources: ENCODE guide format and validator (`https://github.com/oh-jinwoo94/ENCODE`); ENCODE-DCC validator integration (`https://github.com/ENCODE-DCC/checkfiles/blob/master/checkfiles.py`); Yao et al. 2024 (`https://doi.org/10.1038/s41592-024-02216-7`); EngreitzLab Flow-FISH workflow (`https://github.com/EngreitzLab/crispri-flowfish`).
