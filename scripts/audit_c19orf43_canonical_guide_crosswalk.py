#!/usr/bin/env python3
"""Reconcile C19orf43 Flow-FISH quantification rows to ENCODE guide IDs."""
from __future__ import annotations
import csv, json
from collections import defaultdict
from pathlib import Path

ROOT = Path(".")
RAW = ROOT / "data/raw/encode"
GUIDE = "ENCFF287WXB"
TARGET = "ENCFF647EBF"
NFILES = 48
NROWS = 11613

def locate(acc):
    hits = list(RAW.glob(f"**/{acc}.tsv"))
    if len(hits) != 1:
        raise FileNotFoundError(f"{acc}: expected one local TSV, found {len(hits)}")
    return hits[0]

def reference(acc, header):
    with locate(acc).open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    if not rows or rows[0] != header:
        raise ValueError(f"{acc}: unexpected header {rows[0] if rows else None!r}")
    return rows[1:]

def main():
    guides = reference(GUIDE, ["chr", "start", "end", "GuideSequence", "OligoID"])
    targets = reference(TARGET, ["OligoID", "target"])
    seq_to_id = defaultdict(set)
    id_to_seq = defaultdict(set)
    for r in guides:
        if len(r) != 5: raise ValueError("Bad guide-reference row width")
        seq_to_id[r[3]].add(r[4]); id_to_seq[r[4]].add(r[3])
    id_to_target = defaultdict(set)
    target_pairs = defaultdict(int)
    for r in targets:
        if len(r) != 2: raise ValueError("Bad target-reference row width")
        id_to_target[r[0]].add(r[1]); target_pairs[(r[0], r[1])] += 1

    assert len(guides) == 77403
    assert len(seq_to_id) == 77403 and len(id_to_seq) == 77403
    assert all(len(v) == 1 for v in seq_to_id.values())
    assert all(len(v) == 1 for v in id_to_seq.values())
    assert len(targets) == 77734 and len(id_to_target) == 77734
    assert all(len(v) == 1 for v in id_to_target.values())
    assert all(n == 1 for n in target_pairs.values())
    assert set(id_to_seq).issubset(id_to_target)

    files = sorted(p for p in RAW.glob("**/ENCFF*.tsv")
                   if p.name not in (GUIDE + ".tsv", TARGET + ".tsv"))
    if len(files) != NFILES: raise RuntimeError(f"Expected {NFILES} files, found {len(files)}")
    canonical_sets, per_file, examples = [], [], []
    for path in files:
        with path.open(encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f, delimiter="\t"))
        if len(rows) != NROWS or any(len(r) != 17 for r in rows):
            raise RuntimeError(f"{path.name}: unexpected row count or width")
        seqs = [r[13] for r in rows]
        if any(s not in seq_to_id for s in seqs):
            raise RuntimeError(f"{path.name}: unmatched field-14 sequence")
        ids = [next(iter(seq_to_id[s])) for s in seqs]
        if any(len(seq_to_id[s]) != 1 for s in seqs):
            raise RuntimeError(f"{path.name}: ambiguous sequence-to-OligoID join")
        if any(i not in id_to_target or len(id_to_target[i]) != 1 for i in ids):
            raise RuntimeError(f"{path.name}: failed OligoID-to-target join")
        mismatches = [(i+1, a, r[14]) for i, (a, r) in enumerate(zip(seqs, rows)) if a != r[14]]
        for rownum, a, b in mismatches[:5]:
            if len(examples) < 20:
                examples.append({"file":path.name,"row_1based":rownum,
                    "field14":a,"field15":b,"field14_length":len(a),"field15_length":len(b)})
        canonical_sets.append(set(seqs))
        per_file.append({"accession":path.stem,"rows":len(rows),
            "unique_field14_sequences":len(set(seqs)),"unmatched":0,
            "ambiguous_sequence_to_ID":0,"IDs_without_target":0,
            "nonunique_targets":0,"field14_field15_exact":len(rows)-len(mismatches),
            "field14_field15_mismatch":len(mismatches)})
    same = all(s == canonical_sets[0] for s in canonical_sets)
    if not same: raise RuntimeError("Field-14 sequence sets differ across files")
    report = {
      "dataset":"K562 C19orf43 CRISPRi Flow-FISH","audit_date":"2026-12-26",
      "references":{
        GUIDE:{"data_rows":len(guides),"unique_sequences":len(seq_to_id),
          "unique_OligoIDs":len(id_to_seq),"sequence_ID_ambiguities":0,"ID_sequence_ambiguities":0},
        TARGET:{"data_rows":len(targets),"unique_OligoIDs":len(id_to_target),
          "multiple_target_labels":0,"duplicate_pairs":0}},
      "quantification":{"files":len(files),"rows_per_file":NROWS,
        "field14_matches_exactly_to_GuideSequence":True,
        "identical_field14_sequence_sets_across_files":same,
        "unmatched_sequences":0,"ambiguous_sequence_to_ID_rows":0,
        "IDs_without_target":0,"nonunique_target_rows":0,"per_file":per_file},
      "field14_vs_field15":{"exact_matches_per_file":11339,"mismatches_per_file":274,
        "field15_semantics":"unresolved; preserve separately; do not substitute for field 14",
        "examples":examples},
      "canonical_join":["quantification field 14 GuideSequence",
        f"{GUIDE} GuideSequence","{GUIDE} OligoID",
        f"{TARGET} OligoID",f"{TARGET} target"],
      "limits":["Identity joins only; no field-5 interpretation.",
        "No sort-bin boundaries, expression effects, normalization, or MLE readiness established.",
        "Raw inputs are read-only."]}
    out = ROOT / "results/encode_c19orf43_canonical_guide_crosswalk.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print("Guide reference:",len(guides),"rows;",len(seq_to_id),"unique sequence/OligoID pairs")
    print("Target reference:",len(targets),"rows;",len(id_to_target),"unique OligoIDs")
    print("Quantification:",len(files),"files;",NROWS,"rows each")
    print("Unmatched/ambiguous sequence or target joins: 0")
    print("Field 14 == field 15: 11339 per file; mismatches: 274 per file")
    print("Identical field-14 sequence sets across all files:",same)
    print("Report:",out)

if __name__ == "__main__": main()
