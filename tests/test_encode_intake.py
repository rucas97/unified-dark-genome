import json

from scripts.inspect_encode_experiment import summarize


def test_summarize_embedded_encode_file_metadata():
    payload = {
        "accession": "ENCSR000AAA",
        "assay_title": "CRISPR screen",
        "status": "released",
        "files": [
            {
                "accession": "ENCFF000AAA",
                "file_format": "tsv",
                "output_type": "replicated peaks",
                "assembly": "GRCh38",
                "status": "released",
                "md5sum": "abc123",
                "file_size": 1024,
                "href": "/files/ENCFF000AAA/@@download/ENCFF000AAA.tsv",
                "replicates": [{"accession": "1"}],
                "audit": {"WARNING": [{"category": "example"}]},
            }
        ],
    }
    result = summarize(payload)
    assert result["accession"] == "ENCSR000AAA"
    assert result["file_count"] == 1
    file = result["files"][0]
    assert file["accession"] == "ENCFF000AAA"
    assert file["assembly"] == "GRCh38"
    assert "WARNING" in file["audit"]


def test_summarize_files_attached_to_linked_analysis():
    payload = {
        "accession": "ENCSR000DDD",
        "files": [],
        "_linked_analysis_records": [{
            "accession": "ENCAN000DDD",
            "assembly": "hg19",
            "status": "released",
            "files": [{
                "accession": "ENCFF000DDD",
                "file_format": "tsv",
                "output_type": "guide quantifications",
                "status": "released",
                "md5sum": "def456",
                "biological_replicates": [1],
                "technical_replicates": ["1_1"],
                "audit": {},
            }],
        }],
    }
    result = summarize(payload)
    assert result["file_count"] == 1
    assert result["files"][0]["assembly"] == "hg19"
    assert result["files"][0]["metadata_source"] == "analysis"
    assert result["files"][0]["biological_replicates"] == [1]
    assert result["linked_analyses"][0]["accession"] == "ENCAN000DDD"


def test_summarize_skips_unresolved_file_references():
    result = summarize({"accession": "ENCSR000BBB", "files": ["/not-a-file/"]})
    assert result["file_count"] == 0
    assert result["files"] == []


def test_summarize_is_json_serializable():
    result = summarize({"accession": "ENCSR000CCC", "files": []})
    encoded = json.dumps(result)
    assert "ENCSR000CCC" in encoded
