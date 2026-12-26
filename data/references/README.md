# Empirical data references

## Primary perturbation resource

- Yao D, Tycko J, Oh JW, et al. Multicenter integrated analysis of noncoding CRISPRi screens. Nature Methods. 2024;21:723–734. DOI: [10.1038/s41592-024-02216-7](https://doi.org/10.1038/s41592-024-02216-7).
- Open full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC11009116/
- ENCODE portal: https://www.encodeproject.org/
- The study reports 108 screens, >540,000 perturbations, 24.85 Mb genomic coverage, and 332 functionally confirmed CRE–gene links in K562. These are study-level facts; individual screens differ in readout, cell context, perturbation design, and replication.

## First pilot: K562 C19orf43 Flow-FISH

- Experiment: ENCSR650GUQ.
- Linked analysis: ENCAN591FIN.
- Assay/readout: CRISPRi Flow-FISH, guide quantifications.
- Biosample: K562.
- Assembly: hg19.
- Analysis record: https://www.encodeproject.org/analyses/ENCAN591FIN/
- Experiment record: https://www.encodeproject.org/functional-characterization-experiments/ENCSR650GUQ/
- Manifest: [encode_encsr650guq.json](../manifests/encode_encsr650guq.json).
- The linked analysis record exposes released guide-quantification TSVs, including files ENCFF979IHY, ENCFF693URG, ENCFF870UST, ENCFF614ZRV, ENCFF918IIP, ENCFF825WSH, ENCFF295VEI, and ENCFF690MAS. Reconcile the complete inventory and replicate metadata through the ENCODE API before use.

## Secondary candidate: MYC HCR-FlowFISH

- ENCSR580ZYW: K562 MYC full-tiling CRISPRi HCR-FlowFISH; portal summary reports two isogenic replicates and matched control ENCSR311XHA.
- Elements reference: ENCSR414XQE.
- GEO cross-reference listed by ENCODE: GSE322380.
- Portal record: https://www.encodeproject.org/functional-characterization-experiments/ENCSR580ZYW/
- Manifest: [encode_encsr580zyw.json](../manifests/encode_encsr580zyw.json).
- This remains secondary pending confirmation of suitable processed files.

## Interpretation and use

ENCODE screens include different perturbation modalities, readouts, target genes, cell contexts, and study designs. Treat these as separate strata. Check per-file audit status, assembly, checksum, replicate provenance, schema, and ENCODE data-use terms before downloading or redistributing. The project does not bundle third-party raw data.
