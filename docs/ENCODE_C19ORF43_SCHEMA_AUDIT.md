# ENCODE C19orf43 Flow-FISH: schema and reference audit

**Dataset:** ENCSR650GUQ / analysis ENCAN591FIN  
**Biosample:** K562  
**Target:** C19orf43  
**Assembly:** hg19  
**Audit date:** 2026-12-26

## Verified experiment inventory

The released experiment endpoint lists 16 files: eight FASTQ files and eight processed guide-quantification TSVs. All eight processed TSVs are labeled binB in their file aliases and represent four technical/PCR replicates nested within each of two biological replicates. They are not eight independent biological replicates.

The experiment-level record also links elements reference ENCSR438GFA.

## Downloaded reference inputs

Both reference files below were downloaded and passed both ENCODE-declared MD5 and file-size checks locally.

| Accession | Role | Observed columns | Size (bytes) | MD5 |
|---|---|---|---:|---|
| ENCFF287WXB | Guide design / guide sequence reference | chr, start, end, GuideSequence, OligoID | 4,831,425 | 0c639eaee685a5e0d49e19875c14565a |
| ENCFF647EBF | OligoID-to-target interval mapping | OligoID, target | 2,887,699 | 5ef69714b91e4ec61d84ffdece82782e |

Keep these as separate reference tables. Join them through OligoID; do not conflate guide spacer coordinates with the target interval coordinates.

## Field-5 interpretation: previous annotation hypothesis rejected

An earlier provisional interpretation equated the fifth field of the 17-column quantification TSV with the fifth column (`score`) in a separate guide-design table. That equivalence is **not established** and is contradicted by the replicate audit below. The guide-design table's fifth-column definition must not be transferred to the merged quantification TSV by position alone.

The field-5 values vary substantially for the same composite guide key across the four PCR files within every biological replicate. This rules out treating the observed field as a fixed, replicate-invariant guide-design annotation. Its exact meaning (for example, a count or another per-library/per-assay quantity) remains unresolved pending the source schema and pipeline lineage.

Operational safeguards:
- Preserve the original field-5 values separately for every file / PCR replicate.
- Preserve blank values as missing; do not replace them with zero.
- Do not average across PCR files until the field's semantics and the pipeline's intended technical-replicate aggregation are verified.
- Do not discard guides based on field 5.
- Do not call field 5 an expression measurement or raw count until the 17-column mapping is confirmed.

The separate guide-design reference remains useful for sequence and OligoID reconciliation, but its `score` column is not evidence of the meaning of field 5 in these processed TSVs.

## BinA counterpart located

The related functional-characterization series `ENCSR101JKC` identifies `ENCSR308OSK` as the K562 C19orf43 binA Flow-FISH experiment, linked to analysis `ENCAN068EET`. Its reported inventory contains eight guide-quantification TSVs:

| Biological replicate | PCR replicate 1 | PCR replicate 2 | PCR replicate 3 | PCR replicate 4 |
|---|---|---|---|---|
| 1 | ENCFF409JKF (2,308,202; 69fab2c5d514a9175de42bf2865a61da) | ENCFF578SHH (2,307,452; f1921f020c7f87c5b5381698103036c5) | ENCFF026QAO (2,307,165; 77991d87678a2d9a703b459699fa0661) | ENCFF116UUT (2,307,577; 0d63276a137cbb56734f442ee91264db) |
| 2 | ENCFF386PMA (2,305,501; 554b5473c184357ff10156796b5f4f3a) | ENCFF675XRK (2,305,647; 2223b01f1e6faffc892eb3e5e3395938) | ENCFF505OUX (2,307,565; b6541a8cd7a0e3460e972eeeac62419d) | ENCFF288ZDV (2,307,806; 8b912f5f3cabaaf7a76e60c28b8f2d20) |

The aliases identify these as binA files. Their mapping to two biological replicates and four PCR replicates is confirmed by the individual ENCODE file records. All eight records were individually checked on 2026-12-26: each is released, TSV, guide quantifications, hg19, with the biological and technical replicate fields matching the aliases. Exact byte sizes and MD5 checksums are recorded in `data/manifests/encode_encsr308osk.json`. The binA files were downloaded locally on 2026-12-26; all eight passed exact byte-size and MD5 verification. The related series contains four additional C19orf43/K562 Flow-FISH experiments explicitly aliased binC, binD, binE, and binF. A user-run inventory query on 2026-12-26 confirmed eight released guide-quantification TSVs per fraction, each assigned to two biological replicates with four PCR replicates each. These are part of the same C19orf43 series and complete the six-fraction metadata inventory; local acquisition and checksum verification of C–F remain outstanding.

## Important limits / open questions

1. Confirm individual metadata for all eight binA files, including released/superseded status, assembly, output type, MD5, and byte size.
2. Confirm exact binA/binB sort-bin semantics and the pipeline's normalization/combination procedure before deriving expression effects from the fractions.
3. Confirm exact 17-column TSV field names and their positional mapping; headerless files must not be interpreted from examples alone.
4. Preserve biological replicate and PCR replicate structure. Aggregate PCR-level evidence within biological replicate before population-level inference.
5. Keep all coordinates on hg19 unless an explicit, validated conversion is performed.

## Upstream documentation

- EngreitzLab CRISPRi-FlowFISH workflow: https://github.com/EngreitzLab/crispri-flowfish
- Pipeline README guide-design schema: `score` is documented as not used by the pipeline.
- Pipeline conversion script: https://github.com/EngreitzLab/crispri-flowfish/blob/master/workflow/scripts/convert_to_real_space.py
- ENCODE analysis: https://www.encodeproject.org/analyses/ENCAN591FIN/
- ENCODE experiment: https://www.encodeproject.org/functional-characterization-experiments/ENCSR650GUQ/


## BinA individual metadata verification

All eight binA file records were fetched individually from ENCODE on 2026-12-26. All report `status=released`, `file_format=tsv`, `output_type=guide quantifications`, `assembly=hg19`, and the expected biological and technical replicate fields. The exact MD5 and byte-size values are stored in the binA manifest. All eight files were downloaded locally on 2026-12-26 using the manifest downloader; each reported `verified=true` after exact byte-size and MD5 checks.


## Guide-identity and paired-fraction audit (2026-12-26)

A user-run identity audit constructed a composite key from 17-column fields 4, 7, and 12–17 (1-based positions). Results:

- Every one of the 16 files contains 11,613 records and 11,613 unique composite keys (zero duplicate keys).
- All four PCR files within binA have identical key sets.
- All four PCR files within binB have identical key sets.
- The binA and binB key sets are identical: 11,613 common keys, zero binA-only, and zero binB-only.

This supports a complete one-to-one guide-record join between the two sorted fractions using the audited composite key. It does not yet prove that the key is a canonical guide identifier or that every row is an independent guide; the reference OligoID mapping should still be reconciled.

Field-5 missingness by classification is structured. In binA, each of four files (ENCFF288ZDV, ENCFF386PMA, ENCFF505OUX, ENCFF675XRK) has 35 missing field-5 values, all classified as targeting / NA; the other four files have none. In binB, each of four files (ENCFF295VEI, ENCFF690MAS, ENCFF825WSH, ENCFF918IIP) has 61 missing values: 58 targeting / NA and 3 negative_control / NA; the other four files have none. A follow-up PCR consistency audit found that, within each biological replicate, the missing field-5 key set is identical across all four PCR files: binA biological replicate 1 has 0 missing keys, binA replicate 2 has 35; binB replicate 1 has 0, and binB replicate 2 has 61. Thus missingness is concordant across PCR files within a biological replicate, but differs between biological replicates and fractions.

For every biological replicate in both fractions, field-5 values differ across PCR files for every key with complete values (11,613 keys in biological replicate 1; 11,578 in binA replicate 2; 11,551 in binB replicate 2). The missing keys account for the remainder in replicate 2. Example values for the same guide vary strongly across PCR files (e.g. binA replicate 1: 0, 2, 6, 5; binB replicate 1: 29, 7, 8, 12). This is evidence that field 5 is not a fixed guide-design annotation. It appears replicate/library-specific, but its precise biological/statistical meaning remains unresolved. Do not impute, filter, or aggregate it until schema and pipeline provenance are verified.

The paired guide universe is structurally complete across binA and binB. Quantitative analysis remains blocked pending exact 17-column schema mapping, bin definitions, pipeline normalization/fraction combination, and replicate-level value provenance.


## Field-5 numerical diagnostics across all 16 files (2026-12-26)

A user-run numeric audit was completed for every binA and binB guide-quantification TSV. All nonblank field-5 entries parsed as numeric values; every parsed value was integer-valued. No nonnumeric values were observed.

| Fraction | Biological replicate | Files | Nonblank values per file | Missing per file | Sum range across PCR files | Zero range across PCR files | Observed value range |
|---|---:|---:|---:|---:|---:|---:|---:|
| binA | 1 | 4 | 11,613 | 0 | 1,335,973–1,578,401 | 90–102 | 0–11,448 |
| binA | 2 | 4 | 11,578 | 35 | 1,354,284–2,205,750 | 525–623 | 0–41,266 |
| binB | 1 | 4 | 11,613 | 0 | 1,213,588–1,696,521 | 63–91 | 0–12,062 |
| binB | 2 | 4 | 11,552 | 61 | 1,720,589–1,841,945 | 715–802 | 0–30,791 |

The exact per-file sums, zero counts, minima, and maxima were supplied in the user-run diagnostic output. The audit confirms that field 5 behaves numerically like a nonnegative integer-valued per-library quantity. Combined with its PCR-to-PCR variability for the same guide keys, this is consistent with a guide-level sequencing/read-count quantity. It is not, by itself, proof that field 5 is raw mapped read counts: integer-valued quantities can have other meanings, and the 17-column positional schema has not yet been independently mapped.

The missing-value pattern is reproducible within biological replicate: binA replicate 2 has 35 missing keys in each PCR file; binB replicate 2 has 61 missing keys in each PCR file. Replicate 1 has no missing field-5 values in either fraction. These blanks must remain missing until the upstream generation logic explains them; they must not be silently converted to zero.

**Interpretation update:** the combined structural, PCR-consistency, and numerical evidence now supports the working hypothesis that field 5 is a per-library guide-level count-like measurement. The exact semantic label remains provisional. Do not yet aggregate PCRs, infer expression effects, or treat the values as confirmed raw read counts. The upstream workflow's documented PCR aggregation behavior must be reconciled with the actual 17-column file-generation path before analysis.



## Upstream pipeline aggregation and model dependencies (2026-12-26)

Inspection of the public EngreitzLab `crispri-flowfish` source adds an important constraint to the analysis plan:

- The README states that PCR-replicate counts for a given biological-replicate key are summed at the biological-replicate level; MLE estimates are then performed at that biological-replicate level.
- `workflow/rules/make_count_tables.smk` reads per-library `{SampleID}.count.txt` files as a numeric `count` plus `OligoID`, merges libraries by OligoID, fills absent library/guide combinations with zero in that intermediate count table, and sums counts by Flow-FISH bin. It also emits bin frequencies.
- The same source defines a flat per-library table with `count`, `OligoID`, and `SampleID`.
- `workflow/rules/estimate_effect_sizes.smk` supplies biological-replicate-level bin-count tables, the guide design, and a sort-parameter file to `estimate_effect_sizes.R`. The sort-parameter file is therefore a required input to the MLE rule.
- The README describes the raw effects as a weighted-average estimate plus MLE estimates (logMean/logSD), and the later real-space conversion normalizes to negative controls.

Sources inspected:
- https://github.com/EngreitzLab/crispri-flowfish/blob/main/README.md
- https://github.com/EngreitzLab/crispri-flowfish/blob/main/workflow/rules/make_count_tables.smk
- https://github.com/EngreitzLab/crispri-flowfish/blob/main/workflow/rules/estimate_effect_sizes.smk
- https://github.com/EngreitzLab/crispri-flowfish/blob/main/workflow/scripts/convert_to_real_space.py

This source confirms the pipeline's intended PCR aggregation and model inputs, but does not by itself prove which of the 17 submitted TSV columns corresponds to the upstream per-library `count` field. The count-like interpretation of field 5 remains a strong working hypothesis based on its integer-valued, library-specific behavior and the guide-quantification context; positional mapping to the upstream count field still needs direct lineage/schema confirmation.

**Analysis gate:** do not average PCR files. If field 5 is verified as the per-library guide count, reproduce the documented sum within each biological replicate and Flow-FISH bin, preserving OligoID/guide identity and explicit missingness semantics. Before estimating expression effects, retrieve and validate all relevant sorted-bin files and the exact sort-parameter file used for this screen.


## MLE implementation audit: full sorted-bin set and sort parameters (2026-12-26)

A direct inspection of the upstream `workflow/scripts/estimate_effect_sizes.R` and `workflow/rules/estimate_effect_sizes.smk` establishes the model inputs more precisely:

- The MLE rule consumes a biological-replicate-level count matrix, the guide design, and a sort-parameter file.
- The sort-parameter loader used by this workflow is `loadSortParams_BigFoot_noTotal`. It expects sort-parameter columns `Mean`, `Min`, `Max`, `Bin`, and `Count`; it uses per-bin means and bounds to construct the likelihood model.
- The weighted-average initialization explicitly treats bin `A` as the lower-end bin (uses its upper bound) and bin `F` as the upper-end bin (uses its lower bound). The likelihood code also models an additional unobserved tail bin outside the measured bins.
- The workflow's sort-parameter path is constructed as `sortparamsdir/{Batch}_{Sample}.txt` from the sample-sheet `Batch` and `Sample` values.

Therefore, binA and binB alone are **not sufficient to reproduce the published Flow-FISH MLE**. The remaining sorted fractions and exact sort-parameter file are required to determine the full measurement intervals and reconstruct the model input. The existence of binC–binF records in the related ENCODE series is a lead, not yet proof that each is part of this exact C19orf43 assay. Verify their experiment accessions, aliases, biological replicate assignments, PCR replicates, file status, and checksums before adding them.

Source files:
- https://github.com/EngreitzLab/crispri-flowfish/blob/main/workflow/scripts/estimate_effect_sizes.R
- https://github.com/EngreitzLab/crispri-flowfish/blob/main/workflow/rules/estimate_effect_sizes.smk
- https://github.com/EngreitzLab/crispri-flowfish/blob/main/workflow/rules/common.smk

**Current gate:** do not fit the MLE or derive fraction-expression estimates from binA/binB alone. First verify the complete A–F fraction inventory and obtain the matching `Batch_Sample.txt` sort-parameter file (or a documented equivalent for the actual sorter).


## Complete six-fraction metadata inventory (2026-12-26)

A user-run ENCODE API audit of functional-characterization series `ENCSR101JKC` identified the following six distinct C19orf43/K562 Flow-FISH experiments by their explicit aliases:

| Fraction | Experiment accession | Alias |
|---|---|---|
| A | ENCSR308OSK | CRISPRiFlowFISH-K562-C19orf43-binA |
| B | ENCSR650GUQ | CRISPRiFlowFISH-K562-C19orf43-binB |
| C | ENCSR972IXB | CRISPRiFlowFISH-K562-C19orf43-binC |
| D | ENCSR435XPQ | CRISPRiFlowFISH-K562-C19orf43-binD |
| E | ENCSR680YMO | CRISPRiFlowFISH-K562-C19orf43-binE |
| F | ENCSR060KBF | CRISPRiFlowFISH-K562-C19orf43-binF |

Each experiment's returned file records include eight released guide-quantification TSVs on hg19: two biological replicates, each with four PCR/technical replicates. This yields 48 processed guide-quantification files across A–F. The same experiment records also include the corresponding FASTQ sequencing files; the processed TSVs are the immediate analysis inputs, so FASTQ reacquisition is not required for the next intake step.

**Acquisition status:** A and B have already been downloaded locally and passed ENCODE MD5 and exact byte-size checks. C, D, E, and F are confirmed in ENCODE metadata but have not yet been locally downloaded or checksum-verified. Do not describe all six fractions as locally acquired.

**Interpretation:** A–F are the complete named sorted-fraction inventory for this C19orf43 series. This resolves the earlier uncertainty about whether C–F belong to the same assay. It does not resolve the exact numeric sort boundaries/means, the required matching sort-parameter file, or the 17-column TSV schema. The upstream MLE remains blocked until those are obtained and the per-library count field is traced to its generation step.


## BinC–F local acquisition verified (2026-12-26)

The C–F manifest builder retrieved and validated eight released hg19 guide-quantification TSV records per fraction, with two biological replicates and four PCR/technical replicates per biological replicate. The 32 files were downloaded locally. A separate user-run verification iterated over all 32 manifest entries and recomputed each file's exact byte size and MD5 against the manifest: **32 manifest entries, 32 verified, zero problems**.

Together with the previously verified eight binA and eight binB files, all 48 guide-quantification TSVs across fractions A–F are now locally acquired and checksum-verified. Raw data remain local and are not committed to Git.

This completes the six-fraction acquisition gate only. It does not resolve the 17-column field mapping, the meaning of field 5, or the exact sorter parameters. Quantitative reconstruction and MLE remain blocked until those provenance requirements are met.


## Six-fraction structural audit completed (2026-12-26)

The committed audit script `scripts/audit_c19orf43_six_bin_structure.py` was run locally against all 48 acquired guide-quantification TSVs. It completed successfully and wrote `results/encode_c19orf43_six_bin_structural_audit.json` (a local derived result; raw TSVs and local manifests remain outside Git).

**Results:**
- 48 files audited: eight files per fraction A–F.
- Every file contains exactly 11,613 data rows.
- Every file has 11,613 unique composite guide keys and zero duplicate keys under the audit key definition.
- Within each fraction, all eight files (two biological replicates × four PCR replicates) have identical composite-key sets.
- All 15 pairwise cross-fraction comparisons have exactly 11,613 shared keys, zero left-only keys, and zero right-only keys.
- The script's structural summary reports `identical_keys=True` and `common_keys=11613` for every fraction.

The composite key is built from 1-based TSV fields 4, 7, and 12–17. The result establishes complete structural matching under this explicitly defined key; it does **not** prove that this key is the canonical OligoID, that every row is a distinct biological guide, or that the sixth fractions' values have already been correctly interpreted. Reconcile the composite key to the ENCODE guide/OligoID reference before treating it as canonical identity.

**What this unlocks:** a complete matched guide-record matrix across all six sorted fractions and all PCR/biological replicate files can now be constructed without losing rows due to cross-fraction key mismatches. Keep PCR replicates nested within biological replicate, and preserve each file's original values and missingness.

**What remains blocked:** the exact 17-column schema and field-5 lineage; the mapping of the composite key to OligoID; the exact sorter parameters and bin boundaries; and the upstream normalization/fraction-combination steps. Do not infer expression effects or fit the Flow-FISH MLE from structural overlap alone.


## Canonical guide-identity reconciliation (2026-12-26)

The reproducible audit script `scripts/audit_c19orf43_canonical_guide_crosswalk.py` reconciles all 48 A–F quantification TSVs to the two ENCODE reference tables. The observed reference headers are `chr, start, end, GuideSequence, OligoID` and `OligoID, target`.

**Reference integrity:**
- `ENCFF287WXB`: 77,403 data rows, 77,403 unique guide sequences, and 77,403 unique OligoIDs. Sequence-to-OligoID and OligoID-to-sequence mappings are one-to-one.
- `ENCFF647EBF`: 77,734 data rows and 77,734 unique OligoIDs; no OligoID has multiple target labels or duplicate OligoID-target rows.
- Every guide-reference OligoID has a target-reference entry.

**Quantification crosswalk:**
- All 48 files contain 11,613 rows.
- 1-based field 14 matches the guide-reference `GuideSequence` exactly for every row in every file.
- Every field-14 sequence maps uniquely to an OligoID, and every resulting OligoID maps to exactly one target label.
- There are zero unmatched sequences, ambiguous sequence-to-OligoID mappings, missing target mappings, or nonunique target mappings.
- The field-14 sequence set is identical across all 48 files.

This establishes the canonical identity path: quantification field 14 `GuideSequence` → `ENCFF287WXB` `OligoID` → `ENCFF647EBF` `target`.

**Field 15 remains unresolved:** it exactly equals field 14 for 11,339 rows per file and differs for 274 rows per file. Preserve field 15 as a separate raw field; do not substitute it for field 14 or normalize the mismatches without source-schema evidence.

The audit writes `results/encode_c19orf43_canonical_guide_crosswalk.json` locally. Raw TSVs and derived result JSON are not committed. This establishes guide identity and target linkage only; field-5 semantics, sort parameters, fraction normalization, expression effects, and MLE readiness remain unresolved.


## Field-14 / field-15 sequence relationship resolved structurally (2026-12-26)

A user-run diagnostic classified every field-14/field-15 discrepancy across all 48 A–F quantification files. The result is exact and reproducible:

- Each file has 274 mismatches and 11,339 exact field-14/field-15 matches.
- There are exactly 274 distinct mismatched sequence pairs across the complete dataset.
- Every one of those 274 pairs recurs in all 48 files (13,152 mismatch observations total).
- In every mismatch, field 15 is field 14 with exactly one additional leading uppercase G; no other relationship class was observed.
- Of the 274 distinct pairs, 131 have lengths 20 nt in field 14 and 21 nt in field 15; the remaining 143 have lengths 21 nt and 22 nt, respectively.
- No mismatched pair was a reverse complement, complement, substitution-only, or terminal-base deletion/addition other than the single leading-G addition.

This resolves the structural nature of the discrepancy: field 15 is a leading-G-prefixed representation of field 14 for this 274-guide subset, while the other 11,339 rows have identical values in both fields. The same sequence-pair pattern across all 48 files argues against file-specific corruption or independent measurement noise.

**Interpretation boundary:** a leading G is compatible with a guide-design / expression-cassette sequence representation, but this pattern alone does not prove the exact field label, construct convention, or upstream transformation. Do not rename field 15, trim it, or infer its biological role until the exact 17-column schema or generation code maps the field. Preserve both original fields verbatim.

The canonical identity join remains quantification field 14 → ENCFF287WXB GuideSequence → OligoID → ENCFF647EBF target. Field 15 is not a replacement join key. This sequence audit does not change the outstanding gates for field-5 provenance, sorter parameters, or quantitative reconstruction.


## ENCODE 17-column guide-quantification schema resolved (2026-12-26)

The 17-column positional schema is now identified from the ENCODE CRISPR working-group format definition, `guide_quant_format.txt` (repository: https://github.com/oh-jinwoo94/ENCODE/blob/main/guide_quant_format.txt). Its 17 fields map as follows:

| 1-based field | ENCODE field | Definition |
|---:|---|---|
| 1 | `chrom` | Chromosome of perturbation target; for a guide, the PAM |
| 2 | `chromStart` | Zero-based PAM start |
| 3 | `chromEnd` | One-based PAM end |
| 4 | `name` | Unique guide identifier (`gene|PerturbationTargetID` convention) |
| 5 | `SeqCounts` | Sequencing counts associated with the guide in the collected population |
| 6 | `strandPerturbationTarget` | Strand of perturbation target |
| 7 | `PerturbationTargetID` | Perturbation target identifier (PAM-based for guides) |
| 8 | `chrTSS` | Chromosome of measured-gene TSS |
| 9 | `startTSS` | Zero-based measured-gene TSS start |
| 10 | `endTSS` | One-based measured-gene TSS end |
| 11 | `strandGene` | Measured-gene strand |
| 12 | `measuredGeneSymbol` | HGNC symbol of measured gene |
| 13 | `measuredEnsemblID` | Ensembl ID of measured gene |
| 14 | `guideSpacerSeq` | Protospacer sequence |
| 15 | `guideSeq` | Synthesized gRNA sequence; includes a default 5-prime G only when it was included in the synthesis design |
| 16 | `guideType` | `targeting` or `negative_control` |
| 17 | `Notes` | Free-text notes |

This authoritative positional mapping resolves the previous uncertainty about fields 5, 14, 15, 16, and 17. In particular, field 5 is the ENCODE `SeqCounts` field, not the guide-design `score`; the prior working count-like interpretation is now supported by the format specification. Field 14 is `guideSpacerSeq`, which is the exact sequence matching the `GuideSequence` column of `ENCFF287WXB` in all 48 files. Field 15 is `guideSeq`, the synthesized sequence representation. The observed 274 cases in which field 15 has one additional leading G are exactly consistent with the schema's optional synthesis-design G; the remaining 11,339 guides have identical spacer and synthesized sequence strings.

**Important unresolved data-quality issue:** the schema defines `SeqCounts` as an unsigned integer, yet prior local audits found blank field-5 values for 35 guide rows in each of the four binA biological-replicate-2 PCR files and 61 guide rows in each of the four binB biological-replicate-2 PCR files. These rows were classified as `targeting` in field 16. The blanks must remain missing, not be silently converted to zero. Investigate whether they represent absent guide counts, an upstream export convention, or a file-format exception, and reconcile this with the official schema/validator and source count-generation path before aggregation.

The ENCODE format definition and validation implementation are also available at:
- https://github.com/oh-jinwoo94/ENCODE/blob/main/guide_quant_format.txt
- https://github.com/oh-jinwoo94/ENCODE/blob/main/check_guide_quant_format.py
- https://github.com/ENCODE-DCC/checkfiles/blob/master/checkfiles.py (calls the ENCODE CRISPR guide-quantification validator)

The ENCODE multicenter paper describes standard guide-quantification files as counts of sequencing reads mapping to each sgRNA in a given library (Yao et al., Nature Methods 2024; https://doi.org/10.1038/s41592-024-02216-7). For this dataset, field 5 should therefore be treated as the per-library guide sequencing-count field, subject to resolving the documented blanks. Preserve the original integer values and blanks per PCR/library; do not average technical replicates. The EngreitzLab workflow's documented rule is to sum PCR-replicate counts within each biological replicate before downstream Flow-FISH effect estimation.
