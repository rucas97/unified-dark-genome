"""Inspect ENCODE experiment and linked analysis metadata without downloading data."""
from __future__ import annotations

import argparse
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

BASE_URL = "https://www.encodeproject.org"


def fetch_json(url: str) -> dict:
    request = Request(url, headers={
        "Accept": "application/json",
        "User-Agent": "unified-dark-genome/0.1",
    })
    try:
        with urlopen(request, timeout=45) as response:
            return json.load(response)
    except (HTTPError, URLError, TimeoutError) as exc:
        raise RuntimeError(f"ENCODE metadata request failed for {url}: {exc}") from exc


def _resolve_item(item: object, collection: str) -> dict | None:
    if isinstance(item, dict):
        return item
    if isinstance(item, str) and item.startswith(f"/{collection}/"):
        return fetch_json(urljoin(BASE_URL, item + "?format=json&frame=embedded"))
    return None


def fetch_experiment(accession: str) -> dict:
    if not accession.startswith("ENCSR"):
        raise ValueError("Expected an ENCODE experiment accession (ENCSR...)")
    payload = fetch_json(f"{BASE_URL}/experiments/{accession}/?format=json&frame=embedded")
    analyses = []
    for raw_analysis in payload.get("analyses", []):
        analysis = _resolve_item(raw_analysis, "analyses")
        if analysis is not None:
            analyses.append(analysis)
    payload["_linked_analysis_records"] = analyses
    return payload


def summarize(payload: dict) -> dict:
    files_by_accession: dict[str, dict] = {}
    analysis_summaries = []
    sources = [("experiment", payload)]
    sources.extend(
        (("analysis", analysis) for analysis in payload.get("_linked_analysis_records", []))
    )

    for source_type, source in sources:
        for raw_item in source.get("files", []):
            item = _resolve_item(raw_item, "files")
            if item is None or not item.get("accession"):
                continue
            accession = item["accession"]
            files_by_accession[accession] = {
                "accession": accession,
                "file_format": item.get("file_format"),
                "output_type": item.get("output_type"),
                "output_category": item.get("output_category"),
                "file_type": item.get("file_type"),
                "assembly": item.get("assembly", source.get("assembly")),
                "status": item.get("status"),
                "md5sum": item.get("md5sum"),
                "md5sum_base64": item.get("cloud_metadata", {}).get("md5sum_base64"),
                "file_size": item.get("file_size"),
                "href": item.get("href"),
                "aliases": item.get("aliases", []),
                "biological_replicates": item.get("biological_replicates", []),
                "technical_replicates": item.get("technical_replicates", []),
                "replicate": item.get("replicate"),
                "dataset": item.get("dataset"),
                "derived_from": item.get("derived_from", []),
                "superseded_by": item.get("superseded_by", []),
                "no_file_available": item.get("no_file_available", False),
                "audit": item.get("audit", {}),
                "metadata_source": source_type,
            }
        if source_type == "analysis":
            analysis_summaries.append({
                "accession": source.get("accession"),
                "assembly": source.get("assembly"),
                "status": source.get("status"),
                "title": source.get("title"),
                "file_count": len(source.get("files", [])),
            })

    files = sorted(files_by_accession.values(), key=lambda item: item["accession"])
    return {
        "accession": payload.get("accession"),
        "assay_title": payload.get("assay_title"),
        "target": payload.get("target"),
        "biosample_summary": payload.get("biosample_summary"),
        "biosample_ontology": payload.get("biosample_ontology"),
        "status": payload.get("status"),
        "date_released": payload.get("date_released"),
        "replicates": payload.get("replicates", []),
        "linked_analyses": analysis_summaries,
        "files": files,
        "file_count": len(files),
        "note": "Metadata inventory only; inspect output type, assembly, audit, replicate mapping, checksums, and schema before analysis.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accession", nargs="?", default="ENCSR650GUQ")
    args = parser.parse_args()
    try:
        result = summarize(fetch_experiment(args.accession))
    except (ValueError, RuntimeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
