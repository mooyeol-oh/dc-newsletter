"""Daily candidate collection entry point."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2]))

from scripts.collect.collect_rss import collect_source
from scripts.utils.files import PROJECT_ROOT, read_json, write_json
from scripts.utils.logging import configure_logging


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Collect daily newsletter candidates.")
    parser.add_argument("--date", required=True, help="Collection date in YYYY-MM-DD format.")
    parser.add_argument("--limit-per-source", type=int, default=10)
    return parser.parse_args()


def main() -> None:
    configure_logging()
    args = parse_args()
    sources = read_json(PROJECT_ROOT / "data" / "sources" / "sources.json")

    all_candidates = []
    run_log = []
    for source in sources:
        candidates, log_entry = collect_source(source, args.date, args.limit_per_source)
        all_candidates.extend(candidates)
        run_log.append(log_entry)

    write_json(
        PROJECT_ROOT / "data" / "processed" / f"{args.date}.json",
        {
            "collection_date": args.date,
            "collector": "daily_rss",
            "candidate_count": len(all_candidates),
            "candidates": all_candidates,
            "run_log": run_log,
        },
    )


if __name__ == "__main__":
    main()
