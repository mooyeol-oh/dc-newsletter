"""Select featured and section articles for a weekly issue."""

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
    select_weekly_articles,
)
from scripts.utils.files import PROJECT_ROOT, write_json


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Select weekly newsletter articles.")
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)
    parser.add_argument("--per-section", type=int, default=2)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    candidates = deduplicate_candidates(load_candidates_for_range(args.start, args.end))
    scored = score_candidates(candidates, args.start, args.end)
    selection = select_weekly_articles(scored, args.per_section)
    path = PROJECT_ROOT / "data" / "processed" / "weekly" / f"selection-{args.start}_{args.end}.json"
    write_json(path, {"period": {"start": args.start, "end": args.end}, **selection})
    print(f"Wrote weekly selection to {path}")


if __name__ == "__main__":
    main()
