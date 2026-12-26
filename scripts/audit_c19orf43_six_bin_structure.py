#!/usr/bin/env python3
"""Audit the six-bin C19orf43 Flow-FISH guide-quantification TSVs.

Reads the A, B, and C-F manifests, locates files by ENCODE accession under
data/raw/encode, and reports row widths, blank fields, duplicate guide keys,
and guide-key overlap across PCR replicates and sorted fractions. It does not
interpret numeric fields or aggregate PCR measurements.
"""
from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(".")
MANIFESTS = {
    "A": ROOT / "data/manifests/encode_encsr308osk.json",
    "B": ROOT / "data/manifests/encode_encsr650guq.json",
    "C-F": ROOT / "data/manifests/encode_c19orf43_bins_c_to_f.json",
}
RAW_ROOT = ROOT / "data/raw/encode"
KEY_INDEXES = (3, 6, 11, 12, 13, 14, 15, 16)  # 1-based fields 4, 7, 12-17


def load_manifest_records():
    records = []
    for label, path in MANIFESTS.items():
        if not path.is_file():
            raise FileNotFoundError(
                f"Missing {label} manifest: {path}. "
                "Generate the C-F manifest with its builder first."
            )
        manifest = json.loads(path.read_text(encoding="utf-8"))
        for item in manifest.get("data_files", []):
            # Prefer explicit per-file metadata, then experiment-level metadata.
            # Some ENCODE analysis manifests (notably ENCAN591FIN / bin B)
            # omit the experiment-level bin and per-file fraction. In that case,
            # accept only the exact, documented alias patterns used by this
            # dataset; never infer a fraction from file order or accession.
            explicit_fraction = item.get("fraction")
            experiment_fraction = manifest.get("experiment", {}).get("bin")
            alias = item.get("alias", "")
            alias_matches = re.findall(
                r"(?:^|-)bin([A-F])(?:-|_)", alias
            ) + re.findall(
                r"^C19orf43-\\d+-([A-F])-\\d+\\.guide_level_per_rep\\.tsv$",
                alias,
            )
            alias_fractions = set(alias_matches)
            if len(alias_fractions) > 1:
                raise ValueError(
                    f"Conflicting alias fraction metadata for {item.get('accession')}: {alias}"
                )
            alias_fraction = next(iter(alias_fractions), None)
            candidates = {
                str(x) for x in
                (explicit_fraction, experiment_fraction, alias_fraction) if x
            }
            if len(candidates) != 1:
                raise ValueError(
                    f"Missing or conflicting fraction metadata for "
                    f"{item.get('accession')}: {sorted(candidates)}; alias={alias!r}"
                )
            fraction = candidates.pop()
            records.append({
                "fraction": str(fraction),
                "accession": item["accession"],
                "bio": str(item["biological_replicates"][0]),
                "pcr": str(item["technical_replicates"][0]),
                "expected_size": item.get("file_size"),
                "expected_md5": item.get("md5sum"),
            })
    return records


def locate(accession: str) -> Path:
    matches = list(RAW_ROOT.glob(f"**/{accession}.tsv"))
    if len(matches) != 1:
        raise FileNotFoundError(
            f"{accession}: expected exactly one local TSV, found {len(matches)}"
        )
    return matches[0]


def audit_file(record):
    path = locate(record["accession"])
    widths = Counter()
    blanks = Counter()
    keys = set()
    duplicates = 0
    rows = 0
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        for row in reader:
            rows += 1
            widths[len(row)] += 1
            for i, value in enumerate(row):
                if value == "":
                    blanks[i + 1] += 1
            if len(row) > max(KEY_INDEXES):
                key = tuple(row[i] for i in KEY_INDEXES)
                if key in keys:
                    duplicates += 1
                keys.add(key)
    return {
        **record,
        "path": str(path),
        "rows": rows,
        "field_widths": dict(sorted(widths.items())),
        "blank_fields_1based": dict(sorted(blanks.items())),
        "unique_composite_keys": len(keys),
        "duplicate_composite_keys": duplicates,
        "_keys": keys,
    }


def main():
    records = load_manifest_records()
    if len(records) != 48:
        raise RuntimeError(f"Expected 48 manifest records, found {len(records)}")
    identities = [(r["fraction"], r["bio"], r["pcr"]) for r in records]
    if len(set(identities)) != 48:
        raise RuntimeError("Duplicate fraction/biological/PCR manifest assignments")

    audits = [audit_file(r) for r in records]
    fractions = {}
    for fraction in "ABCDEF":
        group = [a for a in audits if a["fraction"] == fraction]
        if len(group) != 8:
            raise RuntimeError(f"Fraction {fraction}: expected 8 files, found {len(group)}")
        fractions[fraction] = group

    fraction_summary = {}
    for fraction, group in fractions.items():
        key_sets = [a["_keys"] for a in group]
        intersection = set.intersection(*key_sets)
        union = set.union(*key_sets)
        fraction_summary[fraction] = {
            "files": len(group),
            "row_counts": sorted(set(a["rows"] for a in group)),
            "field_width_patterns": {
                json.dumps(a["field_widths"], sort_keys=True)
                for a in group
            },
            "all_eight_key_sets_identical": all(s == key_sets[0] for s in key_sets),
            "common_keys_all_eight": len(intersection),
            "union_keys_all_eight": len(union),
            "duplicate_keys_total": sum(a["duplicate_composite_keys"] for a in group),
        }
        fraction_summary[fraction]["field_width_patterns"] = sorted(
            fraction_summary[fraction]["field_width_patterns"]
        )

    cross_fraction = {}
    for left in "ABCDEF":
        for right in "ABCDEF":
            if left < right:
                lkeys = set.union(*(a["_keys"] for a in fractions[left]))
                rkeys = set.union(*(a["_keys"] for a in fractions[right]))
                cross_fraction[f"{left}-{right}"] = {
                    "shared_keys": len(lkeys & rkeys),
                    "left_only": len(lkeys - rkeys),
                    "right_only": len(rkeys - lkeys),
                }

    file_output = []
    for a in audits:
        item = {k: v for k, v in a.items() if k != "_keys"}
        file_output.append(item)

    report = {
        "dataset": "K562 C19orf43 CRISPRi Flow-FISH",
        "files_audited": len(audits),
        "key_definition_1based_fields": [4, 7, 12, 13, 14, 15, 16, 17],
        "fraction_summary": fraction_summary,
        "cross_fraction_key_overlap": cross_fraction,
        "files": file_output,
        "interpretation_limit": (
            "Structural identity audit only. Does not establish field-5 semantics, "
            "sort parameters, expression effects, or MLE readiness."
        ),
    }
    out = ROOT / "results/encode_c19orf43_six_bin_structural_audit.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(f"Files audited: {len(audits)}")
    for fraction in "ABCDEF":
        s = fraction_summary[fraction]
        print(
            f"Bin {fraction}: files={s['files']}, row_counts={s['row_counts']}, "
            f"identical_keys={s['all_eight_key_sets_identical']}, "
            f"common_keys={s['common_keys_all_eight']}, "
            f"duplicate_keys={s['duplicate_keys_total']}"
        )
    print("Cross-fraction key overlap:")
    for pair, values in cross_fraction.items():
        print(
            f"  {pair}: shared={values['shared_keys']}, "
            f"left_only={values['left_only']}, right_only={values['right_only']}"
        )
    print(f"Report: {out}")


if __name__ == "__main__":
    main()
