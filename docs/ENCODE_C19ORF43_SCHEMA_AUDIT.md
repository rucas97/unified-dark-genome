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

## Important limits / open questions

1. The eight experiment-level processed files identified so far are binB only. Do not assume binA exists within this experiment's direct file list.
2. Resolve the corresponding binA experiment or dataset through the related functional-characterization series and aliases, then retrieve its own analysis/file metadata.
3. Confirm exact 17-column TSV field names and their positional mapping; headerless files must not be interpreted from examples alone.
4. Preserve biological replicate and PCR replicate structure. Aggregate PCR-level evidence within biological replicate before population-level inference.
5. Keep all coordinates on hg19 unless an explicit, validated conversion is performed.

## Upstream documentation

- EngreitzLab CRISPRi-FlowFISH workflow: https://github.com/EngreitzLab/crispri-flowfish
- Pipeline README guide-design schema: `score` is documented as not used by the pipeline.
- Pipeline conversion script: https://github.com/EngreitzLab/crispri-flowfish/blob/master/workflow/scripts/convert_to_real_space.py
- ENCODE analysis: https://www.encodeproject.org/analyses/ENCAN591FIN/
- ENCODE experiment: https://www.encodeproject.org/functional-characterization-experiments/ENCSR650GUQ/
