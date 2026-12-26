import hashlib
import json

import pytest

from unified_dark_genome.data.download import download_record, download_manifest


class FakeResponse:
    def __init__(self, content):
        self.content = content

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return self.content


def test_download_record_verifies_and_writes_atomically(tmp_path, monkeypatch):
    content = b"guide\tvalue\nA\t1.2\n"
    monkeypatch.setattr(
        "unified_dark_genome.data.download.urlopen",
        lambda *args, **kwargs: FakeResponse(content),
    )
    record = {
        "accession": "ENCFFTEST01",
        "href": "/files/ENCFFTEST01/@@download/ENCFFTEST01.tsv",
        "md5sum": hashlib.md5(content).hexdigest(),
        "file_size": len(content),
        "status": "released",
    }
    destination = tmp_path / "raw" / "ENCFFTEST01.tsv"
    result = download_record(record, destination)
    assert destination.read_bytes() == content
    assert result["verified"] is True
    assert not destination.with_name(destination.name + ".part").exists()


def test_download_record_rejects_checksum_mismatch(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "unified_dark_genome.data.download.urlopen",
        lambda *args, **kwargs: FakeResponse(b"wrong"),
    )
    record = {
        "accession": "ENCFFTEST02",
        "href": "/files/ENCFFTEST02/@@download/ENCFFTEST02.tsv",
        "md5sum": "0" * 32,
        "file_size": 5,
        "status": "released",
    }
    with pytest.raises(RuntimeError, match="MD5 mismatch"):
        download_record(record, tmp_path / "ENCFFTEST02.tsv")
    assert not (tmp_path / "ENCFFTEST02.tsv").exists()


def test_download_record_rejects_size_mismatch(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "unified_dark_genome.data.download.urlopen",
        lambda *args, **kwargs: FakeResponse(b"short"),
    )
    record = {
        "accession": "ENCFFTEST03",
        "href": "/files/ENCFFTEST03/@@download/ENCFFTEST03.tsv",
        "md5sum": hashlib.md5(b"short").hexdigest(),
        "file_size": 999,
        "status": "released",
    }
    with pytest.raises(RuntimeError, match="size mismatch"):
        download_record(record, tmp_path / "ENCFFTEST03.tsv")


def test_download_manifest_uses_manifest_records(tmp_path, monkeypatch):
    content = b"x"
    monkeypatch.setattr(
        "unified_dark_genome.data.download.urlopen",
        lambda *args, **kwargs: FakeResponse(content),
    )
    manifest = {
        "data_files": [{
            "accession": "ENCFFTEST04",
            "href": "/files/ENCFFTEST04/@@download/ENCFFTEST04.tsv",
            "md5sum": hashlib.md5(content).hexdigest(),
            "file_size": 1,
            "status": "released",
        }]
    }
    manifest_path = tmp_path / "manifest.json"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    results = download_manifest(manifest_path, tmp_path / "out")
    assert len(results) == 1
    assert results[0]["verified"] is True
