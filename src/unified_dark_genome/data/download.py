"""Checksum-verified downloads for released ENCODE files."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

BASE_URL = "https://www.encodeproject.org"


def download_record(record: dict, destination: Path) -> dict:
    """Download one ENCODE file and verify its declared size and MD5 before saving."""
    accession = record.get("accession")
    href = record.get("href")
    expected_md5 = record.get("md5sum")
    expected_size = record.get("file_size")
    if not accession or not href or not expected_md5 or expected_size is None:
        raise ValueError("Record requires accession, href, md5sum, and file_size")
    if record.get("status") != "released" or record.get("no_file_available", False):
        raise ValueError(f"{accession} is not an available released file")

    url = urljoin(BASE_URL, href)
    request = Request(url, headers={"User-Agent": "unified-dark-genome/0.1"})
    try:
        with urlopen(request, timeout=90) as response:
            content = response.read()
    except (HTTPError, URLError, TimeoutError) as exc:
        raise RuntimeError(f"ENCODE download failed for {accession}: {exc}") from exc

    observed_size = len(content)
    observed_md5 = hashlib.md5(content).hexdigest()
    if observed_size != int(expected_size):
        raise RuntimeError(
            f"{accession} size mismatch: expected {expected_size}, got {observed_size}"
        )
    if observed_md5.lower() != expected_md5.lower():
        raise RuntimeError(
            f"{accession} MD5 mismatch: expected {expected_md5}, got {observed_md5}"
        )

    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_name(destination.name + ".part")
    try:
        temporary.write_bytes(content)
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)

    return {
        "accession": accession,
        "path": str(destination),
        "size_bytes": observed_size,
        "md5sum": observed_md5,
        "verified": True,
        "source_url": url,
    }


def download_manifest(manifest_path: Path, output_dir: Path) -> list[dict]:
    """Download all manifest files in order; stop immediately on any verification error."""
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    records = manifest.get("data_files", [])
    if not records:
        raise ValueError("Manifest contains no data_files")
    results = []
    for record in records:
        accession = record["accession"]
        results.append(download_record(record, output_dir / f"{accession}.tsv"))
    return results
