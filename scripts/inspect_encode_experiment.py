"""Inspect ENCODE experiment metadata and enumerate candidate files.

This script intentionally performs metadata inspection only. It does not download
large data files or silently select a preferred output. Review file metadata and
audits before updating a project manifest or downloading data.
"""
from __future__ import annotations

import argparse
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen


BASE_URL = "https://www.encodeproject.org"


def fetch_json(url: str) -> dict:
    request = Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "unified-dark-genome/0.1",
        },
    )
    try:
        with urlopen(request, timeout=45) as response:
            return json.load(response)
    except (HTTPError, URLError, TimeoutError) as exc:
        raise RuntimeError(f"ENCODE metadata request failed for {url}: {exc}") from exc


def fetch_experiment(accession: str) -> dict:
    if not accession.startswith("ENCSR"):
        raise ValueError("Expected an ENCODE experiment accession (ENCSR...)")
    url = f"{BASE_URL}/experiments/{accession}/?format=json&frame=embedded"
    return fetch_json(url)


def _resolve_file(item: object) -> dict | None:
    if isinstance(item, dict):
        return item
    if isinstance(item, str) and item.startswith("/files/"):
        return fetch_json(urljoin(BASE_URL, item + "?format=json&frame=embedded"))
    return None


def summarize(payload: dict) -> dict:
    files = []
    for raw_item in payload.get("files", []):
        item = _resolve_file(raw_item)
        if item is None:
            continue
        files.append({
            "accession": item.get("accession"),
            "file_format": item.get("file_format"),
            "output_type": item.get("output_type"),
            "file_type": item.get("file_type"),
            "assembly": item.get("assembly"),
            "status": item.get("status"),
            "md5sum": item.get("md5sum"),
            "file_size": item.get("file_size"),
            "href": item.get("href"),
            "replicate_accessions": [
                replicate.get("accession")
                for replicate in item.get("replicates", [])
                if isinstance(replicate, dict) and replicate.get("accession")
            ],
            "audit": item.get("audit", {}),
        })
    return {
        "accession": payload.get("accession"),
        "assay_title": payload.get("assay_title"),
        "target": payload.get("target"),
        "biosample_summary": payload.get("biosample_summary"),
        "biosample_ontology": payload.get("biosample_ontology"),
        "status": payload.get("status"),
        "date_released": payload.get("date_released"),
        "replicates": payload.get("replicates", []),
        "files": files,
        "file_count": len(files),
        "note": "Metadata inventory only; inspect file output_type, assembly, audit, replicate mapping, and schema before analysis.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accession", nargs="?", default="ENCSR580ZYW")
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
