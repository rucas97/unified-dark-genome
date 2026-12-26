"""Download and checksum-verify the files listed in an ENCODE manifest."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from unified_dark_genome.data.download import download_manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("data/manifests/encode_encsr650guq.json"),
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("data/raw/encode/ENCSR650GUQ"),
    )
    args = parser.parse_args()
    results = download_manifest(args.manifest, args.output_dir)
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
