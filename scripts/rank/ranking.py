"""Shared ranking and selection logic for weekly draft generation."""

from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
from dataclasses import dataclass
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

from scripts.utils.dates import parse_iso_date
from scripts.utils.files import PROJECT_ROOT, read_json, write_json
from scripts.utils.text import normalize_whitespace

SECTION_ORDER = [
    ("bim-digital-engineering", "02", "BIM & Digital Engineering"),
    ("reality-capture-digital-survey", "03", "Reality Capture & Digital Survey"),
    ("cde-gis", "04", "CDE & GIS"),
    ("smart-site-safety-intelligence", "05", "Smart Site & Safety Intelligence"),
    ("construction-automation-robotics", "06", "Construction Automation & Robotics"),
    ("ai-workflow-intelligence", "07", "AI & Workflow Intelligence"),
]

SECTION_KEYWORDS = {
    "BIM & Digital Engineering": [
        "bim",
        "building information modeling",
        "iso 19650",
        "model-based",
        "model based",
        "digital engineering",
        "clash",
        "quantity takeoff",
        "ifc",
        "revit",
        "bim施工",
        "建筑信息模型",
        "디지털 엔지니어링",
        "간섭",
        "수량산출",
    ],
    "Reality Capture & Digital Survey": [
        "reality capture",
        "lidar",
        "laser scan",
        "drone",
        "uav",
        "point cloud",
        "scan to bim",
        "geospatial",
        "mapping",
        "gnss",
        "digital twin",
        "라이다",
        "드론",
        "포인트클라우드",
        "점군",
        "无人机",
        "激光扫描",
        "点云",
    ],
    "CDE & GIS": [
        "cde",
        "common data environment",
        "gis",
        "arcgis",
        "geospatial",
        "dashboard",
        "data platform",
        "document management",
        "digital twin",
        "공통데이터환경",
        "전자도면",
        "데이터 플랫폼",
        "工程gis",
        "项目数据",
    ],
    "Smart Site & Safety Intelligence": [
        "smart site",
        "smart construction site",
        "safety",
        "cctv",
        "computer vision",
        "worker tracking",
        "iot",
        "sensor",
        "wearable",
        "real-time monitoring",
        "concrete delivery",
        "스마트현장",
        "스마트 안전",
        "작업자 위치",
        "센서",
        "레미콘",
        "智慧工地",
        "智能工地",
        "人员定位",
    ],
    "Construction Automation & Robotics": [
        "robot",
        "robotics",
        "automation",
        "autonomous",
        "gpr",
        "underground",
        "layout robot",
        "3d printing",
        "humanoid",
        "quadruped",
        "physical ai",
        "construction robot",
        "로봇",
        "건설로봇",
        "자동화",
        "휴머노이드",
        "지하구조물",
        "建筑机器人",
        "施工机器人",
        "人形机器人",
    ],
    "AI & Workflow Intelligence": [
        "llm",
        "rag",
        "ai agent",
        "workflow",
        "document automation",
        "drawing review",
        "report automation",
        "cost estimation",
        "contract review",
        "업무 자동화",
        "도면 검토",
        "보고서",
        "문서 자동화",
        "大语言模型",
        "图纸审查",
    ],
}

FIELD_APPLICATION_KEYWORDS = [
    "case study",
    "jobsite",
    "project",
    "pilot",
    "deployment",
    "implemented",
    "field",
    "construction site",
    "contractor",
    "현장",
    "시범",
    "적용",
    "프로젝트",
    "도입",
    "施工现场",
    "项目",
    "应用",
]

GENERIC_AI_PENALTY_KEYWORDS = [
    "animal",
    "healthcare",
    "consumer",
    "gaming",
    "music",
    "movie",
    "동물",
    "게임",
    "영상 생성",
]

CONSTRUCTION_CONTEXT_KEYWORDS = [
    "construction",
    "contractor",
    "jobsite",
    "infrastructure",
    "aec",
    "bim",
    "gis",
    "geospatial",
    "digital twin",
    "underground",
    "gpr",
    "건설",
    "현장",
    "시공",
    "인프라",
    "지하구조물",
    "공사",
    "施工",
    "建筑",
    "工地",
    "工程",
]

SOURCE_SCORE = {
    "official_announcement": 35,
    "government_or_association": 32,
    "industry_media": 26,
    "global_contractor_case": 30,
    "general_news": 16,
    "trusted_personal_article": 14,
    "unknown": 8,
}


@dataclass(frozen=True)
class WeeklyWindow:
    start: date
    end: date

    @classmethod
    def from_strings(cls, start: str, end: str) -> "WeeklyWindow":
        return cls(start=parse_iso_date(start), end=parse_iso_date(end))

    def contains(self, value: str | None) -> bool:
        if not value:
            return True
        try:
            parsed = parse_iso_date(value)
        except ValueError:
            return True
        return self.start <= parsed <= self.end

    def recency_score(self, value: str | None) -> int:
        if not value:
            return 4
        try:
            parsed = parse_iso_date(value)
        except ValueError:
            return 4
        if parsed < self.start or parsed > self.end:
            return 0
        span = max((self.end - self.start).days, 1)
        age = (self.end - parsed).days
        return max(4, 18 - round((age / span) * 10))


def load_candidates_for_range(start: str, end: str) -> list[dict[str, Any]]:
    window = WeeklyWindow.from_strings(start, end)
    candidates: list[dict[str, Any]] = []
    processed_dir = PROJECT_ROOT / "data" / "processed"
    for path in sorted(processed_dir.glob("*.json")):
        if path.name.startswith("search-"):
            continue
        data = read_json(path)
        collection_date = data.get("collection_date")
        if collection_date and not window.contains(collection_date):
            continue
        candidates.extend(data.get("candidates", []))
    return [candidate for candidate in candidates if window.contains(candidate.get("published_at"))]


def deduplicate_candidates(candidates: list[dict[str, Any]]) -> list[dict[str, Any]]:
    by_url: dict[str, dict[str, Any]] = {}
    for candidate in candidates:
        key = candidate.get("canonical_url") or candidate.get("source_url") or candidate.get("id")
        existing = by_url.get(key)
        if existing is None or candidate_quality(candidate) > candidate_quality(existing):
            by_url[key] = candidate

    deduped: list[dict[str, Any]] = []
    for candidate in sorted(by_url.values(), key=lambda item: item.get("title_original") or ""):
        title = normalize_title(candidate.get("title_original") or "")
        duplicate = False
        for existing in deduped:
            existing_title = normalize_title(existing.get("title_original") or "")
            if title and existing_title and SequenceMatcher(None, title, existing_title).ratio() >= 0.92:
                duplicate = True
                if candidate_quality(candidate) > candidate_quality(existing):
                    deduped.remove(existing)
                    deduped.append(candidate)
                break
        if not duplicate:
            deduped.append(candidate)

    return deduped


def candidate_quality(candidate: dict[str, Any]) -> int:
    score = SOURCE_SCORE.get(candidate.get("source_type"), 0)
    if candidate.get("raw", {}).get("html_path"):
        score += 4
    if candidate.get("published_at"):
        score += 3
    if not candidate.get("needs_review"):
        score += 2
    return score


def normalize_title(value: str) -> str:
    return "".join(ch.lower() for ch in normalize_whitespace(value) if ch.isalnum() or ch.isspace())


def text_blob(candidate: dict[str, Any]) -> str:
    parts = [
        candidate.get("title_original") or "",
        candidate.get("summary", {}).get("excerpt_original") or "",
    ]
    return " ".join(parts).lower()


def keyword_score(blob: str, keywords: list[str], weight: int) -> tuple[int, list[str]]:
    hits = [keyword for keyword in keywords if keyword.lower() in blob]
    return min(len(hits) * weight, weight * 6), hits[:8]


def best_section(candidate: dict[str, Any]) -> tuple[str, int, list[str]]:
    blob = text_blob(candidate)
    declared_sections = set(candidate.get("section_candidates") or [])
    best_name = next(iter(declared_sections), "AI & Workflow Intelligence")
    best_score = -1
    best_hits: list[str] = []

    for section_name, keywords in SECTION_KEYWORDS.items():
        score, hits = keyword_score(blob, keywords, 8)
        if section_name in declared_sections and hits:
            score += 10
        elif section_name in declared_sections:
            score += 4
        if score > best_score:
            best_name = section_name
            best_score = score
            best_hits = hits

    return best_name, max(best_score, 0), best_hits


def score_candidates(candidates: list[dict[str, Any]], start: str, end: str) -> list[dict[str, Any]]:
    window = WeeklyWindow.from_strings(start, end)
    language_counts = defaultdict(int)
    for candidate in candidates:
        language_counts[candidate.get("language") or "unknown"] += 1

    scored: list[dict[str, Any]] = []
    for candidate in candidates:
        item = deepcopy(candidate)
        blob = text_blob(item)
        selected_section, relevance_score, relevance_hits = best_section(item)
        field_score, field_hits = keyword_score(blob, FIELD_APPLICATION_KEYWORDS, 5)
        source_score = SOURCE_SCORE.get(item.get("source_type"), 8)
        recency_score = window.recency_score(item.get("published_at"))
        language = item.get("language") or "unknown"
        diversity_score = 10 if language_counts[language] <= 3 else 6

        penalty = 0
        penalty_hits = [keyword for keyword in GENERIC_AI_PENALTY_KEYWORDS if keyword in blob]
        if penalty_hits:
            penalty += 12
        if item.get("source_type") == "general_news":
            penalty += 4
        if item.get("notes"):
            penalty += 3
        if relevance_score < 16:
            penalty += 18
        if selected_section == "Construction Automation & Robotics" and not has_construction_context(blob):
            penalty += 28

        total_score = max(
            0,
            source_score
            + field_score
            + relevance_score
            + recency_score
            + diversity_score
            - penalty,
        )

        item["selected_section"] = selected_section
        item["scores"] = {
            "source_score": source_score,
            "field_application_score": field_score,
            "digital_construction_relevance_score": relevance_score,
            "recency_score": recency_score,
            "diversity_score": diversity_score,
            "penalty_score": penalty,
            "total_score": total_score,
            "score_reasons": build_score_reasons(
                source_score,
                field_hits,
                relevance_hits,
                item.get("published_at"),
                language,
                penalty_hits,
            ),
        }
        scored.append(item)

    return sorted(scored, key=lambda item: item["scores"]["total_score"], reverse=True)


def build_score_reasons(
    source_score: int,
    field_hits: list[str],
    relevance_hits: list[str],
    published_at: str | None,
    language: str,
    penalty_hits: list[str],
) -> list[str]:
    reasons = [f"source_score={source_score}", f"language={language}"]
    if published_at:
        reasons.append(f"published_at={published_at}")
    if field_hits:
        reasons.append("field_hits=" + ", ".join(field_hits))
    if relevance_hits:
        reasons.append("section_hits=" + ", ".join(relevance_hits))
    if penalty_hits:
        reasons.append("penalty_hits=" + ", ".join(penalty_hits))
    return reasons


def select_weekly_articles(scored: list[dict[str, Any]], per_section: int = 2) -> dict[str, Any]:
    selected_by_section: dict[str, list[dict[str, Any]]] = {name: [] for _, _, name in SECTION_ORDER}
    used_ids: set[str] = set()
    featured = choose_featured_issue(scored, used_ids)
    if featured:
        used_ids.add(featured["id"])

    for candidate in scored:
        if not is_selectable(candidate):
            continue
        section = candidate.get("selected_section")
        if section not in selected_by_section:
            continue
        if len(selected_by_section[section]) >= per_section:
            continue
        if candidate["id"] in used_ids:
            continue
        selected_by_section[section].append(candidate)
        used_ids.add(candidate["id"])

    return {
        "featured_issue": featured,
        "sections": selected_by_section,
        "unused_candidates": [item for item in scored if item["id"] not in used_ids],
    }


def choose_featured_issue(scored: list[dict[str, Any]], used_ids: set[str]) -> dict[str, Any] | None:
    preferred = []
    fallback = []
    for candidate in scored:
        if candidate["id"] in used_ids:
            continue
        if not is_selectable(candidate):
            continue
        title_blob = text_blob(candidate)
        if any(word in title_blob for word in FIELD_APPLICATION_KEYWORDS):
            preferred.append(candidate)
        fallback.append(candidate)
    return (preferred or fallback)[0] if (preferred or fallback) else None


def is_selectable(candidate: dict[str, Any]) -> bool:
    scores = candidate.get("scores", {})
    if scores.get("total_score", 0) < 45:
        return False
    if scores.get("digital_construction_relevance_score", 0) < 16:
        return False
    if candidate.get("selected_section") == "Construction Automation & Robotics":
        return has_construction_context(text_blob(candidate))
    return True


def has_construction_context(blob: str) -> bool:
    return any(keyword in blob for keyword in CONSTRUCTION_CONTEXT_KEYWORDS)


def write_weekly_ranked(start: str, end: str, candidates: list[dict[str, Any]]) -> Path:
    path = PROJECT_ROOT / "data" / "processed" / "weekly" / f"{start}_{end}.json"
    write_json(
        path,
        {
            "period": {"start": start, "end": end},
            "candidate_count": len(candidates),
            "candidates": candidates,
        },
    )
    return path
