"""Date helpers for newsletter automation."""

from __future__ import annotations

from datetime import date, datetime, timezone
from email.utils import parsedate_to_datetime


def parse_iso_date(value: str) -> date:
    return date.fromisoformat(value)


def parse_feed_datetime(value: str | None) -> str | None:
    if not value:
        return None

    stripped = value.strip()
    if not stripped:
        return None

    try:
        parsed = parsedate_to_datetime(stripped)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.date().isoformat()
    except (TypeError, ValueError):
        pass

    normalized = stripped.replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(normalized).date().isoformat()
    except ValueError:
        return None


def now_local_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")
