"""Print ENCODE experiment and linked-analysis metadata as JSON."""
from __future__ import annotations

import argparse
import json
import sys

from unified_dark_genome.data.encode import fetch_experiment, summarize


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
