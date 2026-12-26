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

## Interpretation of the blank fifth field

The EngreitzLab CRISPRi-FlowFISH pipeline README describes the guide-design columns in order, including a fifth field named `score`, and explicitly states that this guide-design score is not used by the pipeline. The blank fifth field in the downloaded quantification TSVs is consistent with that design-score field.

Therefore:
- Do not interpret a blank fifth field as a missing Flow-FISH expression measurement.
- Do not replace blanks with zero.
- Do not discard guides solely because this field is blank.
- Retain the field as missing until the complete 17-column merged-file schema is explicitly mapped.

The pipeline's downstream guide filtering uses guide sequence length, off-target score, sum of cells, and number of observed bins; its conversion script does not use the guide-design `score` field. The exact column mapping for every field in the ENCODE 17-column TSV must still be documented from the original file schema and pipeline lineage before quantitative modeling.

## BinA counterpart located

The related functional-characterization series `ENCSR101JKC` identifies `ENCSR308OSK` as the K562 C19orf43 binA Flow-FISH experiment, linked to analysis `ENCAN068EET`. Its reported inventory contains eight guide-quantification TSVs:

| Biological replicate | PCR replicate 1 | PCR replicate 2 | PCR replicate 3 | PCR replicate 4 |
|---|---|---|---|---|
| 1 | ENCFF409JKF (2,308,202; 69fab2c5d514a9175de42bf2865a61da) | ENCFF578SHH (2,307,452; f1921f020c7f87c5b5381698103036c5) | ENCFF026QAO (2,307,165; 77991d87678a2d9a703b459699fa0661) | ENCFF116UUT (2,307,577; 0d63276a137cbb56734f442ee91264db) |
| 2 | ENCFF386PMA (2,305,501; 554b5473c184357ff10156796b5f4f3a) | ENCFF675XRK (2,305,647; 2223b01f1e6faffc892eb3e5e3395938) | ENCFF505OUX (2,307,565; b6541a8cd7a0e3460e972eeeac62419d) | ENCFF288ZDV (2,307,806; 8b912f5f3cabaaf7a76e60c28b8f2d20) |

The aliases identify these as binA files. Their mapping to two biological replicates and four PCR replicates is confirmed by the individual ENCODE file records. All eight records were individually checked on 2026-12-26: each is released, TSV, guide quantifications, hg19, with the biological and technical replicate fields matching the aliases. Exact byte sizes and MD5 checksums are recorded in `data/manifests/encode_encsr308osk.json`. The binA files are metadata-cleared for download; local checksum verification remains pending. The related series also lists binC, binD, binE, and binF experiments; they are candidate additional sorted fractions, not yet part of the verified binA/binB intake.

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

Field-5 missingness by classification is structured. In binA, each of four files (ENCFF288ZDV, ENCFF386PMA, ENCFF505OUX, ENCFF675XRK) has 35 missing field-5 values, all classified as targeting / NA; the other four files have none. In binB, each of four files (ENCFF295VEI, ENCFF690MAS, ENCFF825WSH, ENCFF918IIP) has 61 missing values: 58 targeting / NA and 3 negative_control / NA; the other four files have none. The user output reports counts by class, not the exact identities of missing keys. Next verify missing-key set concordance across PCR replicates and compare field-5 values for the same keys across all technical replicates. Do not impute or filter on this field before its lineage and semantics are confirmed.

The paired guide universe is structurally complete across binA and binB. Quantitative analysis remains blocked pending exact 17-column schema mapping, bin definitions, pipeline normalization/fraction combination, and replicate-level value provenance.
