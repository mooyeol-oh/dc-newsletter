"""Collect candidate articles from configured RSS and Atom feeds."""

from __future__ import annotations

import argparse
import hashlib
import logging
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from xml.etree import ElementTree

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2]))

from scripts.utils.dates import now_local_iso, parse_feed_datetime
from scripts.utils.files import PROJECT_ROOT, ensure_dir, read_json, write_json, write_text
from scripts.utils.logging import configure_logging
from scripts.utils.text import normalize_whitespace, strip_html
from scripts.utils.urls import canonicalize_url, url_slug

LOGGER = logging.getLogger(__name__)
DEFAULT_USER_AGENT = "dc-newsletter/0.1 polite RSS collector"


@dataclass(frozen=True)
class FeedEntry:
    title: str
    link: str
    published_at: str | None
    summary_html: str
    guid: str | None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Collect candidate articles from RSS feeds.")
    parser.add_argument("--date", required=True, help="Collection date in YYYY-MM-DD format.")
    parser.add_argument("--sources", default="data/sources/sources.json")
    parser.add_argument("--limit-per-source", type=int, default=10)
    return parser.parse_args()


def clean_xml_text(value: str) -> str:
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", value)


def fetch_url(url: str, timeout: int = 20) -> bytes:
    user_agent = os.getenv("SEARCH_USER_AGENT") or DEFAULT_USER_AGENT
    request = Request(url, headers={"User-Agent": user_agent, "Accept": "*/*"})
    with urlopen(request, timeout=timeout) as response:
        return response.read()


def decode_response(payload: bytes) -> str:
    for encoding in ("utf-8", "utf-8-sig", "euc-kr", "cp949", "gb18030", "big5"):
        try:
            return payload.decode(encoding)
        except UnicodeDecodeError:
            continue
    return payload.decode("utf-8", errors="replace")


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def child_text(element: ElementTree.Element, names: set[str]) -> str | None:
    for child in list(element):
        if local_name(child.tag) in names:
            text = "".join(child.itertext()).strip()
            if text:
                return text
    return None


def child_attr(element: ElementTree.Element, child_name: str, attr_name: str) -> str | None:
    for child in list(element):
        if local_name(child.tag) == child_name:
            value = child.attrib.get(attr_name)
            if value:
                return value
    return None


def parse_feed(xml_text: str) -> list[FeedEntry]:
    root = ElementTree.fromstring(clean_xml_text(xml_text).encode("utf-8"))
    root_name = local_name(root.tag)

    if root_name == "rss":
        channel = next((child for child in list(root) if local_name(child.tag) == "channel"), root)
        return [parse_rss_item(item) for item in channel if local_name(item.tag) == "item"]

    if root_name == "feed":
        return [parse_atom_entry(entry) for entry in root if local_name(entry.tag) == "entry"]

    raise ValueError(f"Unsupported feed root: {root.tag}")


def parse_rss_item(item: ElementTree.Element) -> FeedEntry:
    title = child_text(item, {"title"}) or "Untitled"
    link = child_text(item, {"link"}) or child_text(item, {"guid"}) or ""
    summary_html = child_text(item, {"description", "encoded", "summary", "content"}) or ""
    published_at = parse_feed_datetime(child_text(item, {"pubdate", "published", "updated", "date"}))
    guid = child_text(item, {"guid"})
    return FeedEntry(
        title=normalize_whitespace(title),
        link=link.strip(),
        published_at=published_at,
        summary_html=summary_html,
        guid=guid,
    )


def parse_atom_entry(entry: ElementTree.Element) -> FeedEntry:
    title = child_text(entry, {"title"}) or "Untitled"
    link = child_attr(entry, "link", "href") or child_text(entry, {"link"}) or ""
    summary_html = child_text(entry, {"summary", "content"}) or ""
    published_at = parse_feed_datetime(child_text(entry, {"published", "updated"}))
    guid = child_text(entry, {"id"})
    return FeedEntry(
        title=normalize_whitespace(title),
        link=link.strip(),
        published_at=published_at,
        summary_html=summary_html,
        guid=guid,
    )


def candidate_id(collection_date: str, source_id: str, canonical_url: str, title: str) -> str:
    seed = canonical_url or f"{source_id}:{title}"
    digest = hashlib.sha256(seed.encode("utf-8")).hexdigest()[:12]
    return f"{collection_date}-{source_id}-{digest}"


def collect_source(
    source: dict[str, Any], collection_date: str, limit: int
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rss_url = source.get("rss_url")
    if not source.get("enabled", True) or source.get("requires_login") or not rss_url:
        return [], {"source_id": source.get("id"), "status": "skipped", "reason": "disabled_or_no_rss"}

    LOGGER.info("Collecting %s", source["name"])
    raw_base = ensure_dir(PROJECT_ROOT / "data" / "raw" / collection_date / source["id"])

    try:
        feed_text = decode_response(fetch_url(rss_url))
        write_text(raw_base / "feed.xml", feed_text)
        entries = parse_feed(feed_text)
    except (HTTPError, URLError, TimeoutError, ValueError, ElementTree.ParseError) as exc:
        LOGGER.warning("Failed to collect feed %s: %s", rss_url, exc)
        return [], {
            "source_id": source.get("id"),
            "source_name": source.get("name"),
            "status": "failed",
            "rss_url": rss_url,
            "error": str(exc),
        }

    candidates: list[dict[str, Any]] = []
    filtered_entries = [
        entry
        for entry in entries
        if entry.published_at is None or entry.published_at >= collection_date
    ]

    for entry in filtered_entries[:limit]:
        if not entry.link:
            continue

        canonical_url = canonicalize_url(entry.link, source.get("base_url"))
        slug = url_slug(canonical_url)
        article_html_path = raw_base / f"{slug}.html"
        article_text_path = raw_base / f"{slug}.txt"

        html_text = ""
        extracted_text = strip_html(entry.summary_html)
        fetch_error = None

        try:
            html_text = decode_response(fetch_url(canonical_url))
            extracted_text = strip_html(html_text) or extracted_text
            write_text(article_html_path, html_text)
        except (HTTPError, URLError, TimeoutError, ValueError) as exc:
            fetch_error = str(exc)

        write_text(article_text_path, extracted_text)

        candidate = {
            "id": candidate_id(collection_date, source["id"], canonical_url, entry.title),
            "canonical_url": canonical_url,
            "source_url": entry.link,
            "title_original": entry.title,
            "title_ko": None,
            "source_name": source["name"],
            "source_id": source["id"],
            "source_type": source["source_type"],
            "source_priority": source["priority"],
            "language": source["language"],
            "country_or_region": source["country_or_region"],
            "published_at": entry.published_at,
            "collected_at": now_local_iso(),
            "section_candidates": source["sections"],
            "selected_section": None,
            "thumbnail": None,
            "raw": {
                "feed_path": str((raw_base / "feed.xml").relative_to(PROJECT_ROOT)).replace("\\", "/"),
                "html_path": str(article_html_path.relative_to(PROJECT_ROOT)).replace("\\", "/")
                if html_text
                else None,
                "text_path": str(article_text_path.relative_to(PROJECT_ROOT)).replace("\\", "/"),
                "text_sha256": hashlib.sha256(extracted_text.encode("utf-8")).hexdigest()
                if extracted_text
                else None,
            },
            "summary": {
                "ko_short": None,
                "ko_bullets": [],
                "excerpt_original": strip_html(entry.summary_html)[:500] or None,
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
            "needs_review": source["source_type"] in {"trusted_personal_article", "unknown"}
            or source["language"] == "zh"
            or bool(fetch_error),
            "notes": f"article_fetch_error={fetch_error}" if fetch_error else "",
        }
        candidates.append(candidate)

    return candidates, {
        "source_id": source.get("id"),
        "source_name": source.get("name"),
        "status": "ok",
        "rss_url": rss_url,
        "entry_count": len(entries),
        "filtered_entry_count": len(filtered_entries),
        "candidate_count": len(candidates),
    }


def main() -> None:
    configure_logging()
    args = parse_args()
    sources = read_json(PROJECT_ROOT / args.sources)

    all_candidates: list[dict[str, Any]] = []
    run_log: list[dict[str, Any]] = []
    for source in sources:
        candidates, log_entry = collect_source(source, args.date, args.limit_per_source)
        all_candidates.extend(candidates)
        run_log.append(log_entry)

    processed_path = PROJECT_ROOT / "data" / "processed" / f"{args.date}.json"
    write_json(
        processed_path,
        {
            "collection_date": args.date,
            "collector": "rss",
            "candidate_count": len(all_candidates),
            "candidates": all_candidates,
            "run_log": run_log,
        },
    )
    LOGGER.info("Wrote %s candidates to %s", len(all_candidates), processed_path)


if __name__ == "__main__":
    main()
