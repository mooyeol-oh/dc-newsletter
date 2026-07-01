"""Generate a standalone local HTML preview for QA."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2]))

from scripts.generate.generate_smart_ep_html import render_smart_ep
from scripts.generate.renderers import load_issue, output_path, write_output


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate standalone web HTML preview.")
    parser.add_argument("--issue", required=True)
    return parser.parse_args()


def render_web_preview(issue: dict) -> str:
    smart_ep_body = render_smart_ep(issue)
    return smart_ep_body.replace(
        "<body style=\"margin:0;padding:0;background:#f5f7f5;\">",
        "<body style=\"margin:0;padding:0;background:#e7ece8;\">",
        1,
    )


def main() -> None:
    args = parse_args()
    issue = load_issue(args.issue)
    path = output_path("web", f"{args.issue}.html")
    write_output(path, render_web_preview(issue))
    print(f"Wrote web preview HTML to {path}")


if __name__ == "__main__":
    main()
