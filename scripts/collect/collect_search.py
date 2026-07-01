"""Collect supplemental candidates from free search APIs.

This collector is intentionally separate from daily RSS collection. It is useful
for manual candidate expansion after RSS collection has produced a baseline.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any
from urllib.parse import quote_plus
from urllib.request import Request, urlopen

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2]))

from scripts.utils.dates import now_local_iso
from scripts.utils.files import PROJECT_ROOT, ensure_dir, read_json, write_json, write_text
from scripts.utils.urls import canonicalize_url

GDELT_ENDPOINT = "https://api.gdeltproject.org/api/v2/doc/doc"
DEFAULT_USER_AGENT = "dc-newsletter/0.1 free search collector"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Collect supplemental candidates from free search APIs.")
    parser.add_argument("--date", required=True, help="Collection date in YYYY-MM-DD format.")
    parser.add_argument("--provider", choices=["gdelt"], default="gdelt")
    parser.add_argument("--language", choices=["ko", "en", "zh", "all"], default="all")
    parser.add_argument("--limit-per-query", type=int, default=10)
    parser.add_argument("--max-queries", type=int, default=None)
    return parser.parse_args()


def fetch_json(url: str) -> dict[str, Any]:
    request = Request(url, headers={"User-Agent": DEFAULT_USER_AGENT, "Accept": "application/json"})
    with urlopen(request, timeout=10) as response:
        return json.loads(response.read().decode("utf-8", errors="replace"))


def candidate_id(collection_date: str, provider: str, canonical_url: str) -> str:
    digest = hashlib.sha256(canonical_url.encode("utf-8")).hexdigest()[:12]
    return f"{collection_date}-{provider}-{digest}"


def gdelt_date(value: str | None) -> str | None:
    if not value or len(value) < 8:
        return None
    return f"{value[:4]}-{value[4:6]}-{value[6:8]}"


def iter_queries(language: str) -> list[tuple[str, str, str]]:
    query_config = read_json(PROJECT_ROOT / "data" / "sources" / "search_queries.json")
    rows: list[tuple[str, str, str]] = []
    for section in query_config:
        languages = section["languages"]
        selected_languages = languages.keys() if language == "all" else [language]
        for lang in selected_languages:
            for query in languages.get(lang, []):
                rows.append((section["section"], lang, query))
    return rows


def collect_gdelt(
    collection_date: str, language: str, limit_per_query: int, max_queries: int | None
) -> dict[str, Any]:
    raw_dir = ensure_dir(PROJECT_ROOT / "data" / "raw" / collection_date / "search-gdelt")
    candidates: list[dict[str, Any]] = []
    run_log: list[dict[str, Any]] = []
    seen_urls: set[str] = set()

    queries = iter_queries(language)
    if max_queries is not None:
        queries = queries[:max_queries]

    for section, query_language, query in queries:
        url = (
            f"{GDELT_ENDPOINT}?query={quote_plus(query)}"
            f"&mode=artlist&format=json&maxrecords={limit_per_query}&sort=datedesc"
        )
        safe_name = hashlib.sha256(f"{query_language}:{query}".encode("utf-8")).hexdigest()[:12]
        try:
            payload = fetch_json(url)
            write_text(raw_dir / f"{safe_name}.json", json.dumps(payload, ensure_ascii=False, indent=2))
        except Exception as exc:  # noqa: BLE001 - external API failures should not stop the run
            run_log.append(
                {
                    "provider": "gdelt",
                    "query": query,
                    "language": query_language,
                    "section": section,
                    "status": "failed",
                    "error": str(exc),
                }
            )
            continue

        articles = payload.get("articles", [])
        run_log.append(
            {
                "provider": "gdelt",
                "query": query,
                "language": query_language,
                "section": section,
                "status": "ok",
                "result_count": len(articles),
            }
        )

        for article in articles:
            article_url = article.get("url")
            if not article_url:
                continue
            canonical_url = canonicalize_url(article_url)
            if canonical_url in seen_urls:
                continue
            seen_urls.add(canonical_url)

            candidates.append(
                {
                    "id": candidate_id(collection_date, "gdelt", canonical_url),
                    "canonical_url": canonical_url,
                    "source_url": article_url,
                    "title_original": article.get("title") or "Untitled",
                    "title_ko": None,
                    "source_name": article.get("domain") or "GDELT result",
                    "source_id": "gdelt-search",
                    "source_type": "general_news",
                    "source_priority": 5,
                    "language": query_language,
                    "country_or_region": article.get("sourcecountry"),
                    "published_at": gdelt_date(article.get("seendate")),
                    "collected_at": now_local_iso(),
                    "section_candidates": [section],
                    "selected_section": None,
                    "thumbnail": None,
                    "raw": {
                        "feed_path": None,
                        "html_path": None,
                        "text_path": None,
                        "text_sha256": None,
                    },
                    "summary": {
                        "ko_short": None,
                        "ko_bullets": [],
                        "excerpt_original": None,
                    },
                    "scores": {
                        "source_score": 0,
                        "field_application_score": 0,
                        "digital_construction_relevance_score": 0,
                        "recency_score": 0,
                        "diversity_score": 0,
                        "total_score": 0,
                    },
                    "status": "candidate",
                    "needs_review": True,
                    "notes": f"Supplemental GDELT search result for query: {query}",
                }
            )

    return {
        "collection_date": collection_date,
        "collector": "search_gdelt",
        "candidate_count": len(candidates),
        "candidates": candidates,
        "run_log": run_log,
    }


def main() -> None:
    args = parse_args()
    if args.provider == "gdelt":
        result = collect_gdelt(args.date, args.language, args.limit_per_query, args.max_queries)
    else:
        raise ValueError(f"Unsupported provider: {args.provider}")
    write_json(PROJECT_ROOT / "data" / "processed" / f"search-{args.date}.json", result)


if __name__ == "__main__":
    main()
