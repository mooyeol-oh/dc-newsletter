"""Score weekly candidates using deterministic ranking rules."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2]))

from scripts.rank.ranking import (
    deduplicate_candidates,
    load_candidates_for_range,
    score_candidates,
    write_weekly_ranked,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Score weekly newsletter candidates.")
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    candidates = deduplicate_candidates(load_candidates_for_range(args.start, args.end))
    scored = score_candidates(candidates, args.start, args.end)
    path = write_weekly_ranked(args.start, args.end, scored)
    print(f"Wrote {len(scored)} scored candidates to {path}")


if __name__ == "__main__":
    main()
