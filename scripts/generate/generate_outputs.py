"""Generate all Phase 4 newsletter outputs."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2]))

from scripts.generate.generate_notion_markdown import render_notion
from scripts.generate.generate_smart_ep_html import render_smart_ep
from scripts.generate.generate_web_preview import render_web_preview
from scripts.generate.renderers import (
    issue_is_approved,
    load_issue,
    output_path,
    write_output,
    write_public_issue,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate newsletter outputs.")
    parser.add_argument("--issue", required=True, help="Issue ID in YYYY-MM-DD format.")
    parser.add_argument("--allow-draft-public", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    issue = load_issue(args.issue)
    smart_ep_path = write_output(output_path("smart-ep", f"{args.issue}.html"), render_smart_ep(issue))
    notion_path = write_output(output_path("notion", f"{args.issue}.md"), render_notion(issue))
    web_path = write_output(output_path("web", f"{args.issue}.html"), render_web_preview(issue))

    print(f"Wrote SMART EP HTML to {smart_ep_path}")
    print(f"Wrote Notion Markdown to {notion_path}")
    print(f"Wrote web preview HTML to {web_path}")

    if issue_is_approved(issue) or args.allow_draft_public:
        public_path = write_public_issue(issue)
        print(f"Wrote public JSON to {public_path}")
    else:
        print("Skipped public JSON because issue is not approved.")


if __name__ == "__main__":
    main()
