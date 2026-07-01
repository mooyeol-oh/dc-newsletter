"""Generate Notion-friendly Markdown from a newsletter JSON issue."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2]))

from scripts.generate.renderers import (
    article_url,
    is_draft,
    language_label,
    load_issue,
    output_path,
    source_type_label,
    text,
    write_output,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate Notion Markdown output.")
    parser.add_argument("--issue", required=True)
    return parser.parse_args()


def render_article(article: dict) -> list[str]:
    lines = [
        f"### {text(article.get('title_ko'))}",
        "",
        f"- 출처: {text(article.get('source_name'))}",
        f"- 날짜: {text(article.get('published_at'))}",
        f"- 언어: {language_label(article.get('language'))}",
        f"- 출처 유형: {source_type_label(article.get('source_type'))}",
        f"- 검토 필요: {'예' if article.get('needs_review') else '아니오'}",
        f"- 링크: {article_url(article)}",
        "",
        f"요약: {text(article.get('summary_ko'))}",
        "",
        "**GS건설 적용 관점에서는**  ",
        text(article.get("gsenc_view")),
        "",
    ]
    return lines


def render_notion(issue: dict) -> str:
    lines = [
        f"# {text(issue.get('newsletter_name'))}",
        "",
        f"기간: {text(issue.get('period', {}).get('label'))}  ",
        f"작성: {text(issue.get('author_label'))}  ",
        f"슬로건: {text(issue.get('slogan'))}",
        "",
    ]
    if is_draft(issue):
        lines.extend(
            [
                "> 검토용 초안입니다. 공개 전 원문 확인과 사람 승인이 필요합니다.",
                "",
            ]
        )

    featured = issue.get("featured_issue", {})
    lines.extend(
        [
            "## 이번 주 대표 이슈",
            "",
            f"### {text(featured.get('title_ko'))}",
            "",
            f"- 출처: {text(featured.get('source_name'))}",
            f"- 날짜: {text(featured.get('published_at'))}",
            f"- 언어: {language_label(featured.get('language'))}",
            f"- 링크: {text(featured.get('url'))}",
            "",
            f"요약: {text(featured.get('summary_ko'))}",
            "",
            "**디지털건설팀 관점**  ",
            text(featured.get("dc_team_view")),
            "",
            "**GS건설 적용 관점에서는**  ",
            text(featured.get("gsenc_application_view")),
            "",
            "**후속 연구과제 후보**  ",
            text(featured.get("research_potential")),
            "",
        ]
    )

    for section in issue.get("sections", []):
        lines.extend([f"## {text(section.get('name'))}", "", text(section.get("summary")), ""])
        articles = section.get("articles", [])
        if not articles:
            lines.extend(["_추천 후보 없음. 추가 수집 또는 수동 검토가 필요하다._", ""])
            continue
        for article in articles:
            lines.extend(render_article(article))

    research = issue.get("research_insight", {})
    lines.extend(
        [
            "## Research Insight",
            "",
            "### 이번 주 관찰 포인트",
            "",
            text(research.get("weekly_observation")),
            "",
            "### GS건설 적용 가능성",
            "",
            text(research.get("gsenc_application")),
            "",
            "### 후속 연구과제 후보",
            "",
        ]
    )
    topics = research.get("research_topics", [])
    if topics:
        for topic in topics:
            lines.extend([f"- {text(topic.get('title'))}: {text(topic.get('description'))}"])
    else:
        lines.append("_선정 기사 검토 후 작성한다._")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    args = parse_args()
    issue = load_issue(args.issue)
    path = output_path("notion", f"{args.issue}.md")
    write_output(path, render_notion(issue))
    print(f"Wrote Notion Markdown to {path}")


if __name__ == "__main__":
    main()
