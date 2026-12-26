# Reproducibility and data governance

## Environment

The project targets Python 3.11+ initially. Dependencies should remain minimal until the model and data requirements are settled. Use pinned or bounded versions for released analyses and record the operating system, Python version, package lockfile, random seeds, and hardware for computationally sensitive runs.

## Data policy

- Do not commit large raw datasets or human genomic data to Git.
- Use manifests containing accession, URL, release, assembly, assay, biosample, license/terms, checksums, and preprocessing provenance.
- Respect source terms, access controls, consent restrictions, and controlled-access requirements.
- Never place identifiable or controlled-access data in public repository artifacts.
- Store derived data only when redistribution is permitted.
- Make genome assembly conversion explicit and validate coordinate transformations.

## Computational reproducibility

- Set and record random seeds.
- Use deterministic settings where supported.
- Separate configuration from code.
- Log model and dataset versions.
- Preserve train/validation/test partitions.
- Avoid data leakage across overlapping genomic windows and related biosamples.
- Save environment and command provenance for each result.
- Include smoke tests that run on ordinary hardware.

## Result structure

Every published result should include:
- configuration file;
- dataset manifest version;
- code commit;
- software environment;
- random seed(s);
- logs and metrics;
- uncertainty estimates;
- baseline and ablation outputs;
- clear statement of whether the result is exploratory or confirmatory.

## Privacy and ethics

The initial project uses public reference resources. Any future human-subject or controlled-access data use requires a separate ethics, consent, governance, and access review.
