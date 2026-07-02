"""Shared render helpers for newsletter output generators."""

from __future__ import annotations

from html import escape
from pathlib import Path
from typing import Any

from scripts.utils.files import PROJECT_ROOT, read_json, write_json, write_text

LANGUAGE_LABELS = {
    "ko": "한국어",
    "en": "영어",
    "zh": "중국어",
    None: "언어 확인 필요",
}

SOURCE_TYPE_LABELS = {
    "official_announcement": "공식 발표",
    "industry_media": "전문 매체",
    "government_or_association": "정부·협회",
    "global_contractor_case": "건설사 사례",
    "general_news": "일반 뉴스",
    "trusted_personal_article": "전문가 글",
    "unknown": "검토 필요",
    None: "출처 유형 확인 필요",
}


def load_issue(issue_id: str) -> dict[str, Any]:
    return read_json(PROJECT_ROOT / "data" / "newsletters" / f"{issue_id}.json")


def issue_is_approved(issue: dict[str, Any]) -> bool:
    review = issue.get("review") or {}
    return bool(review.get("approved")) and issue.get("status") == "approved"


def is_draft(issue: dict[str, Any]) -> bool:
    return not issue_is_approved(issue)


def language_label(value: str | None) -> str:
    return LANGUAGE_LABELS.get(value, value or "언어 확인 필요")


def source_type_label(value: str | None) -> str:
    return SOURCE_TYPE_LABELS.get(value, value or "출처 유형 확인 필요")


def text(value: Any) -> str:
    if value is None:
        return ""
    return str(value)


def html(value: Any) -> str:
    return escape(text(value), quote=True)


def output_path(*parts: str) -> Path:
    return PROJECT_ROOT / "outputs" / Path(*parts)


def write_output(path: Path, content: str) -> Path:
    write_text(path, content)
    return path


def article_url(article: dict[str, Any]) -> str:
    return text(article.get("url") or article.get("canonical_url") or article.get("source_url"))


def public_article(article: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": article.get("id"),
        "section": article.get("section"),
        "title_ko": article.get("title_ko"),
        "title_original": article.get("title_original"),
        "source_name": article.get("source_name"),
        "source_type": article.get("source_type"),
        "language": article.get("language"),
        "published_at": article.get("published_at"),
        "url": article_url(article),
        "thumbnail": article.get("thumbnail"),
        "summary_ko": article.get("summary_ko"),
        "gsenc_view": article.get("gsenc_view"),
        "tags": article.get("tags") or [],
        "needs_review": article.get("needs_review", False),
    }


def public_featured_issue(featured: dict[str, Any]) -> dict[str, Any]:
    return {
        "article_id": featured.get("article_id"),
        "title_ko": featured.get("title_ko"),
        "source_name": featured.get("source_name"),
        "published_at": featured.get("published_at"),
        "language": featured.get("language"),
        "url": featured.get("url"),
        "thumbnail": featured.get("thumbnail"),
        "summary_ko": featured.get("summary_ko"),
        "gsenc_application_view": featured.get("gsenc_application_view"),
        "needs_review": featured.get("needs_review", False),
    }


def public_issue(issue: dict[str, Any]) -> dict[str, Any]:
    safe_issue = {
        "issue_id": issue.get("issue_id"),
        "newsletter_name": issue.get("newsletter_name"),
        "issue_title": issue.get("issue_title"),
        "publisher": issue.get("publisher"),
        "author_label": issue.get("author_label"),
        "slogan": issue.get("slogan"),
        "period": issue.get("period"),
        "published_at": issue.get("published_at"),
        "status": issue.get("status"),
        "review": issue.get("review"),
        "featured_issue": public_featured_issue(issue.get("featured_issue") or {}),
        "sections": [],
        "research_insight": issue.get("research_insight"),
    }
    for section in issue.get("sections", []):
        safe_section = {
            "id": section.get("id"),
            "number": section.get("number"),
            "name": section.get("name"),
            "summary": section.get("summary"),
            "articles": [public_article(article) for article in section.get("articles", [])],
        }
        safe_issue["sections"].append(safe_section)
    return safe_issue


def write_public_issue(issue: dict[str, Any]) -> Path:
    issue_id = issue["issue_id"]
    path = PROJECT_ROOT / "public" / "data" / "newsletters" / f"{issue_id}.json"
    write_json(path, public_issue(issue))
    update_public_index(issue)
    return path


def update_public_index(issue: dict[str, Any]) -> Path:
    index_path = PROJECT_ROOT / "public" / "data" / "index.json"
    if index_path.exists():
        index = read_json(index_path)
    else:
        index = {"issues": []}

    issues = [item for item in index.get("issues", []) if item.get("issue_id") != issue["issue_id"]]
    issues.insert(
        0,
        {
            "issue_id": issue["issue_id"],
            "period_label": issue.get("period", {}).get("label"),
            "title": issue.get("issue_title") or issue.get("newsletter_name"),
            "newsletter_name": issue.get("newsletter_name"),
            "featured_title": issue.get("featured_issue", {}).get("title_ko"),
            "published_at": issue.get("published_at"),
            "url": f"#/issues/{issue['issue_id']}",
        },
    )
    index["issues"] = issues
    write_json(index_path, index)
    return index_path
