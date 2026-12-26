#!/usr/bin/env python3
"""Build an ENCODE manifest for C19orf43 Flow-FISH bins C-F."""
import json
from pathlib import Path
from urllib.request import Request, urlopen

BASE = "https://www.encodeproject.org"
BINS = {"C": "ENCSR972IXB", "D": "ENCSR435XPQ",
        "E": "ENCSR680YMO", "F": "ENCSR060KBF"}

def get(path):
    req = Request(BASE + path, headers={
        "Accept": "application/json",
        "User-Agent": "UnifiedDarkGenome-research/1.0"})
    with urlopen(req, timeout=60) as response:
        return json.loads(response.read())

records = []
for fraction, accession in BINS.items():
    experiment = get(
        f"/functional-characterization-experiments/{accession}/"
        "?format=json&frame=embedded")
    files = experiment.get("files", [])
    selected = []
    for item in files:
        if not isinstance(item, dict):
            raise RuntimeError(
                f"{accession}: non-embedded file reference {item!r}; "
                "refusing to create an incomplete manifest")
        aliases = " | ".join(item.get("aliases", []))
        if (item.get("status") == "released"
            and item.get("file_format") == "tsv"
            and item.get("output_type") == "guide quantifications"
            and item.get("assembly") == "hg19"
            and f"-bin{fraction}-" in aliases):
            selected.append(item)

    if len(selected) != 8:
        raise RuntimeError(
            f"Bin {fraction}: expected 8 matching TSVs, found {len(selected)}")

    seen = set()
    for f in selected:
        bio = f.get("biological_replicates", [])
        tech = f.get("technical_replicates", [])
        if len(bio) != 1 or len(tech) != 1:
            raise RuntimeError(f"Unexpected replicate metadata: {f.get('accession')}")
        key = (bio[0], tech[0])
        if key in seen:
            raise RuntimeError(f"Duplicate replicate {key} in bin {fraction}")
        seen.add(key)
        if not f.get("md5sum") or f.get("file_size") is None:
            raise RuntimeError(f"Missing checksum/size: {f.get('accession')}")
        records.append({
            "accession": f["accession"],
            "file_format": "tsv",
            "output_type": "guide quantifications",
            "assembly": "hg19",
            "status": "released",
            "alias": aliases_for(f),
            "biological_replicates": bio,
            "technical_replicates": tech,
            "href": f.get("href") or
                    f"/files/{f['accession']}/@@download/{f['accession']}.tsv",
            "md5sum": f["md5sum"],
            "file_size": f["file_size"],
            "fraction": fraction,
            "experiment_accession": accession,
        })
    expected = {(b, f"{b}_{p}") for b in (1, 2) for p in range(1, 5)}
    observed = {(r["biological_replicates"][0],
                 r["technical_replicates"][0]) for r in records
                if r["fraction"] == fraction}
    if observed != expected:
        raise RuntimeError(f"Bin {fraction}: unexpected replicate layout {observed}")
    print(f"Bin {fraction}: 8 TSVs; replicate layout verified.")

def aliases_for(file_record):
    return " | ".join(file_record.get("aliases", []))

manifest = {
    "manifest_version": "1.0.0",
    "dataset_id": "ENCODE_C19orf43_K562_FlowFISH_bins_C_to_F",
    "title": "K562 C19orf43 CRISPRi Flow-FISH guide quantifications, bins C-F",
    "provider": "ENCODE Consortium",
    "series_accession": "ENCSR101JKC",
    "bins": BINS,
    "data_files": records,
    "acquisition": {
        "metadata_retrieved_on": "2026-12-26",
        "download_status": "pending",
        "notes": [
            "Fractions C-F belong to the same K562 C19orf43 Flow-FISH series as A and B.",
            "Eight guide-quantification TSVs per fraction: two biological replicates and four PCR replicates each.",
            "Raw files are excluded from Git; only this manifest is committed."
        ]
    },
    "analysis_readiness": {
        "ready_for_quantitative_analysis": False,
        "blocking_requirements": [
            "Verify complete six-bin local acquisition and checksums",
            "Obtain the matching Flow-FISH sort-parameter file",
            "Resolve exact 17-column TSV schema and field-5 provenance",
            "Reproduce upstream biological-replicate PCR aggregation and MLE"
        ]
    }
}
path = Path("data/manifests/encode_c19orf43_bins_c_to_f.json")
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
print(f"Wrote {path} with {len(records)} file records.")
