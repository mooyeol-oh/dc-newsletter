"""Text helpers for newsletter automation."""

from __future__ import annotations

from html import unescape
from html.parser import HTMLParser
import re


def normalize_whitespace(value: str) -> str:
    return " ".join(value.split())


def strip_html(value: str) -> str:
    parser = TextExtractingHTMLParser()
    parser.feed(value)
    return normalize_whitespace(unescape(parser.text))


class TextExtractingHTMLParser(HTMLParser):
    """Small HTML-to-text parser good enough for raw review text."""

    def __init__(self) -> None:
        super().__init__()
        self._skip_depth = 0
        self._parts: list[str] = []

    @property
    def text(self) -> str:
        return re.sub(r"\s+", " ", " ".join(self._parts)).strip()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() in {"script", "style", "noscript", "svg", "nav", "footer"}:
            self._skip_depth += 1
        if tag.lower() in {"p", "br", "div", "section", "article", "li", "h1", "h2", "h3"}:
            self._parts.append(" ")

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in {"script", "style", "noscript", "svg", "nav", "footer"}:
            self._skip_depth = max(0, self._skip_depth - 1)
        if tag.lower() in {"p", "div", "section", "article", "li"}:
            self._parts.append(" ")

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            self._parts.append(data)
