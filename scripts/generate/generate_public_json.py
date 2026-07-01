"""Generate public GitHub Pages JSON when an issue is approved."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2]))

from scripts.generate.renderers import issue_is_approved, load_issue, write_public_issue


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate public GitHub Pages JSON output.")
    parser.add_argument("--issue", required=True)
    parser.add_argument(
        "--allow-draft",
        action="store_true",
        help="Write public JSON even if the issue is not approved. Use only for local QA.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    issue = load_issue(args.issue)
    if not issue_is_approved(issue) and not args.allow_draft:
        print(
            "Skipped public JSON generation because the issue is not approved. "
            "Use --allow-draft only for local QA."
        )
        return
    path = write_public_issue(issue)
    print(f"Wrote public JSON to {path}")


if __name__ == "__main__":
    main()
