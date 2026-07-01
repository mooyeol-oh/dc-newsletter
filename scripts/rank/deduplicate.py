"""Deduplicate collected candidates for a weekly period."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2]))

from scripts.rank.ranking import deduplicate_candidates, load_candidates_for_range, write_weekly_ranked


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Deduplicate weekly newsletter candidates.")
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    candidates = load_candidates_for_range(args.start, args.end)
    deduped = deduplicate_candidates(candidates)
    path = write_weekly_ranked(args.start, args.end, deduped)
    print(f"Loaded {len(candidates)} candidates, wrote {len(deduped)} deduplicated candidates to {path}")


if __name__ == "__main__":
    main()
