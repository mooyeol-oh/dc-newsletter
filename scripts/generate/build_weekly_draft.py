"""Build a human-review weekly newsletter draft from ranked candidates."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2]))

from scripts.rank.ranking import (
    SECTION_ORDER,
    deduplicate_candidates,
    load_candidates_for_range,
    score_candidates,
    select_weekly_articles,
    write_weekly_ranked,
)
from scripts.utils.files import PROJECT_ROOT, write_json, write_text

SECTION_SUMMARIES = {
    "BIM & Digital Engineering": "BIM, 디지털 엔지니어링, 모델 기반 협업과 표준화 등 관련 동향을 살펴본다.",
    "Reality Capture & Digital Survey": "LiDAR, 드론, 포인트클라우드, Scan-to-BIM 등 현장 데이터 취득 관련 동향을 살펴본다.",
    "CDE & GIS": "CDE, GIS, 데이터 플랫폼, 프로젝트 대시보드와 데이터 거버넌스 등 관련 동향을 살펴본다.",
    "Smart Site & Safety Intelligence": "AI CCTV, IoT 센서, 작업자 위치 추적, 스마트 안전 등 현장 운영 관련 동향을 살펴본다.",
    "Construction Automation & Robotics": "건설로봇, 자동화 장비, 3D 프린팅, 피지컬 AI 등 건설 자동화 관련 동향을 살펴본다.",
    "AI & Workflow Intelligence": "문서, 도면, 보고서, 계약, 견적 등 지식 업무 자동화 관련 동향을 살펴본다.",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build a weekly newsletter draft.")
    parser.add_argument("--start", required=True, help="Issue period start date in YYYY-MM-DD format.")
    parser.add_argument("--end", required=True, help="Issue period end date in YYYY-MM-DD format.")
    parser.add_argument("--issue", default=None, help="Issue ID. Defaults to --end.")
    parser.add_argument("--per-section", type=int, default=2)
    return parser.parse_args()


def article_public_stub(candidate: dict[str, Any]) -> dict[str, Any]:
    excerpt = candidate.get("summary", {}).get("excerpt_original")
    title = candidate.get("title_original") or "제목 확인 필요"
    score_reasons = candidate.get("scores", {}).get("score_reasons", [])
    return {
        "id": candidate["id"],
        "section": candidate.get("selected_section"),
        "title_ko": f"[번역 필요] {title}",
        "title_original": title,
        "source_name": candidate.get("source_name"),
        "source_type": candidate.get("source_type"),
        "language": candidate.get("language"),
        "published_at": candidate.get("published_at"),
        "url": candidate.get("canonical_url") or candidate.get("source_url"),
        "thumbnail": None,
        "summary_ko": placeholder_summary(excerpt),
        "gsenc_view": "검토 후 종합건설사 적용 관점을 작성한다.",
        "tags": candidate.get("section_candidates") or [],
        "needs_review": candidate.get("needs_review", False),
        "score": candidate.get("scores", {}).get("total_score", 0),
        "score_reasons": score_reasons,
        "review_note": "Phase 3 자동 선정 후보. 요약·번역·해석은 후속 단계에서 작성한다.",
    }


def featured_stub(candidate: dict[str, Any] | None) -> dict[str, Any]:
    if candidate is None:
        return {
            "article_id": None,
            "title_ko": "대표 이슈 후보 없음",
            "source_name": None,
            "published_at": None,
            "language": None,
            "url": None,
            "thumbnail": None,
            "summary_ko": "선정 가능한 후보가 부족하다.",
            "dc_team_view": "후보 추가 수집 후 작성한다.",
            "gsenc_application_view": "후보 추가 수집 후 작성한다.",
            "research_potential": "후보 추가 수집 후 작성한다.",
            "score": 0,
            "score_reasons": [],
        }

    title = candidate.get("title_original") or "제목 확인 필요"
    return {
        "article_id": candidate["id"],
        "title_ko": f"[번역 필요] {title}",
        "source_name": candidate.get("source_name"),
        "published_at": candidate.get("published_at"),
        "language": candidate.get("language"),
        "url": candidate.get("canonical_url") or candidate.get("source_url"),
        "thumbnail": None,
        "summary_ko": placeholder_summary(candidate.get("summary", {}).get("excerpt_original")),
        "dc_team_view": "검토 후 주요 시사점을 작성한다.",
        "gsenc_application_view": "검토 후 종합건설사 적용 관점을 작성한다.",
        "research_potential": "검토 후 후속 연구과제 후보 여부를 작성한다.",
        "score": candidate.get("scores", {}).get("total_score", 0),
        "score_reasons": candidate.get("scores", {}).get("score_reasons", []),
    }


def placeholder_summary(excerpt: str | None) -> str:
    if excerpt:
        clipped = excerpt[:260].strip()
        return f"요약·번역 필요. 원문 발췌: {clipped}"
    return "요약·번역 필요. 원문 확인 후 작성한다."


def build_draft(
    issue_id: str,
    start: str,
    end: str,
    selection: dict[str, Any],
    scored_count: int,
) -> dict[str, Any]:
    sections = []
    for section_id, number, name in SECTION_ORDER:
        articles = [article_public_stub(candidate) for candidate in selection["sections"].get(name, [])]
        sections.append(
            {
                "id": section_id,
                "number": number,
                "name": name,
                "summary": SECTION_SUMMARIES[name],
                "articles": articles,
                "review_note": "선정 기사가 없거나 부족하면 후보 수집 또는 수동 추가가 필요하다."
                if not articles
                else "",
            }
        )

    return {
        "issue_id": issue_id,
        "newsletter_name": "Weekly Digital Construction Hot Topics",
        "issue_title": "이번 주 디지털건설 주요 동향",
        "publisher": "디지털건설팀",
        "author_label": "GS건설 디지털건설팀 오무열",
        "slogan": "Smart Construction · BIM · Reality Capture · GIS",
        "period": {
            "start": start,
            "end": end,
            "label": f"{start.replace('-', '.')} - {end.replace('-', '.')}",
        },
        "published_at": None,
        "status": "draft",
        "review": {
            "reviewer": None,
            "reviewed_at": None,
            "approved": False,
            "notes": "Phase 3 draft. 요약·번역·해석은 후속 단계에서 작성한다.",
        },
        "phase3_metadata": {
            "candidate_count": scored_count,
            "selection_method": "deterministic_keyword_scoring",
            "summary_translation_status": "deferred",
        },
        "featured_issue": featured_stub(selection.get("featured_issue")),
        "sections": sections,
        "research_insight": {
            "weekly_observation": "선정 기사 검토 후 이번 주 관찰 포인트를 작성한다.",
            "gsenc_application": "선정 기사 검토 후 연구과제 아이디어를 작성한다.",
            "research_topics": [],
            "review_note": "Phase 3에서는 Research Insight를 자동 생성하지 않는다.",
        },
    }


def write_review_report(
    issue_id: str,
    start: str,
    end: str,
    selection: dict[str, Any],
    scored: list[dict[str, Any]],
) -> Path:
    lines = [
        f"# Weekly Draft Review - {issue_id}",
        "",
        f"- 기간: {start} - {end}",
        f"- 전체 후보: {len(scored)}",
        "- 상태: Phase 3 자동 랭킹 및 초안 생성",
        "- 주의: 요약·번역·해석은 후속 단계에서 작성",
        "",
        "## Featured Issue 후보",
        "",
    ]
    featured = selection.get("featured_issue")
    if featured:
        lines.extend(article_lines(featured))
    else:
        lines.append("- 후보 없음")
    lines.append("")

    lines.append("## 섹션별 추천")
    lines.append("")
    for _, number, name in SECTION_ORDER:
        lines.append(f"### {number}. {name}")
        articles = selection["sections"].get(name, [])
        if not articles:
            lines.append("")
            lines.append("- 추천 후보 없음")
            lines.append("")
            continue
        for article in articles:
            lines.extend(article_lines(article))
            lines.append("")

    lines.append("## 상위 미선정 후보")
    lines.append("")
    for article in selection.get("unused_candidates", [])[:10]:
        lines.extend(article_lines(article))
        lines.append("")

    path = PROJECT_ROOT / "outputs" / "review" / f"{issue_id}-candidates.md"
    write_text(path, "\n".join(lines).rstrip() + "\n")
    return path


def article_lines(article: dict[str, Any]) -> list[str]:
    reasons = article.get("scores", {}).get("score_reasons", [])
    return [
        f"- 제목: {article.get('title_original')}",
        f"- 출처: {article.get('source_name')} / {article.get('language')} / {article.get('published_at')}",
        f"- 추천 섹션: {article.get('selected_section')}",
        f"- 점수: {article.get('scores', {}).get('total_score', 0)}",
        f"- 검토 필요: {article.get('needs_review', False)}",
        f"- 선정 이유: {'; '.join(reasons) if reasons else '점수 근거 없음'}",
        f"- URL: {article.get('canonical_url') or article.get('source_url')}",
    ]


def main() -> None:
    args = parse_args()
    issue_id = args.issue or args.end
    candidates = deduplicate_candidates(load_candidates_for_range(args.start, args.end))
    scored = score_candidates(candidates, args.start, args.end)
    write_weekly_ranked(args.start, args.end, scored)
    selection = select_weekly_articles(scored, args.per_section)
    draft = build_draft(issue_id, args.start, args.end, selection, len(scored))

    newsletter_path = PROJECT_ROOT / "data" / "newsletters" / f"{issue_id}.json"
    selection_path = PROJECT_ROOT / "data" / "processed" / "weekly" / f"selection-{args.start}_{args.end}.json"
    write_json(newsletter_path, draft)
    write_json(selection_path, {"period": {"start": args.start, "end": args.end}, **selection})
    report_path = write_review_report(issue_id, args.start, args.end, selection, scored)

    print(f"Wrote draft newsletter to {newsletter_path}")
    print(f"Wrote selection data to {selection_path}")
    print(f"Wrote review report to {report_path}")


if __name__ == "__main__":
    main()
