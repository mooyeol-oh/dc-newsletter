# Data Schema

## 1. Data Principle

모든 산출물은 하나의 주간 뉴스레터 JSON을 기준으로 생성한다.

```text
newsletter JSON -> GitHub Pages
                -> SMART EP HTML
                -> Notion Markdown
```

원문 전문과 공개 데이터는 분리한다.

## 2. Candidate Article Schema

수집된 후보 기사는 다음 구조를 따른다.

```json
{
  "id": "2026-07-01-autodesk-example-001",
  "canonical_url": "https://example.com/article",
  "source_url": "https://example.com/article?utm=...",
  "title_original": "Original article title",
  "title_ko": "한국어 번역 제목",
  "source_name": "Source Name",
  "source_type": "official_announcement",
  "source_priority": 1,
  "language": "en",
  "country_or_region": "US",
  "published_at": "2026-07-01",
  "collected_at": "2026-07-01T07:00:00+09:00",
  "section_candidates": ["BIM & Digital Engineering"],
  "selected_section": null,
  "thumbnail": {
    "source_url": "https://example.com/image.jpg",
    "local_path": "public/images/articles/2026-07-01-example.jpg",
    "alt": "Article thumbnail",
    "rights_note": "source_thumbnail"
  },
  "raw": {
    "html_path": "data/raw/2026-07-01/example.html",
    "text_path": "data/raw/2026-07-01/example.txt",
    "text_sha256": "..."
  },
  "summary": {
    "ko_short": null,
    "ko_bullets": [],
    "excerpt_original": null
  },
  "scores": {
    "source_score": 0,
    "field_application_score": 0,
    "digital_construction_relevance_score": 0,
    "recency_score": 0,
    "diversity_score": 0,
    "total_score": 0,
    "score_reasons": []
  },
  "status": "candidate",
  "needs_review": false,
  "notes": ""
}
```

## 3. Weekly Newsletter Schema

최종 주간 뉴스레터 데이터는 다음 구조를 따른다.

Phase 3에서 생성되는 draft는 사람이 검토할 초안이다. 이 단계에서는 영어·중국어 번역, 한국어 요약, 종합건설사 적용 관점, Research Insight가 자동 생성되지 않을 수 있으며 placeholder 또는 검토 메모를 포함한다. Phase 5 이후에는 Codex가 현재 수집된 원문, 수집 메타데이터, processed metadata를 읽고 검토용 요약·번역·해석을 같은 draft JSON에 직접 반영한다. 이때도 `review.approved=false`를 유지하며, 공개용 JSON은 생성하지 않는다.

```json
{
  "issue_id": "2026-07-05",
  "newsletter_name": "Weekly Digital Construction Hot Topics",
  "issue_title": "지리공간 데이터와 스마트 현장 운영의 확장",
  "publisher": "디지털건설팀",
  "author_label": "GS건설 디지털건설팀 오무열",
  "slogan": "Smart Construction · BIM · Reality Capture · GIS",
  "period": {
    "start": "2026-06-29",
    "end": "2026-07-05",
    "label": "2026.06.29 - 2026.07.05"
  },
  "published_at": "2026-07-07",
  "status": "draft",
  "review": {
    "reviewer": null,
    "reviewed_at": null,
    "approved": false,
    "notes": ""
  },
  "phase5_metadata": {
    "phase": "Phase 5 - 요약·번역·해석 생성",
    "generated_at": "2026-07-01T00:00:00+09:00",
    "generation_method": "Codex가 현재 수집된 원문, RSS 발췌, processed metadata를 읽고 한국어 검토용 문안을 작성",
    "target_issue": "2026-07-05",
    "public_json_generated": false,
    "approval_status_changed": false,
    "limitations": []
  },
  "featured_issue": {
    "article_id": "article-id",
    "title_ko": "대표 이슈 제목",
    "source_name": "Source",
    "published_at": "2026-07-01",
    "language": "en",
    "url": "https://example.com",
    "thumbnail": "public/images/articles/example.jpg",
    "summary_ko": "대표 이슈 요약",
    "dc_team_view": "주요 시사점",
    "gsenc_application_view": "종합건설사 적용 관점",
    "research_potential": "연구과제화 가능성",
    "needs_review": false,
    "generation_note": "생성 또는 검토 메모"
  },
  "sections": [
    {
      "id": "bim-digital-engineering",
      "number": "02",
      "name": "BIM & Digital Engineering",
      "icon": "🏗",
      "summary": "섹션 요약",
      "articles": [
        {
          "id": "article-id",
          "section": "BIM & Digital Engineering",
          "title_ko": "한국어 제목",
          "title_original": "Original title",
          "source_name": "Source",
          "source_type": "industry_media",
          "language": "en",
          "published_at": "2026-07-01",
          "url": "https://example.com",
          "thumbnail": null,
          "summary_ko": "검토용 한국어 요약",
          "gsenc_view": "종합건설사 적용 관점",
          "tags": [],
          "needs_review": false,
          "review_note": "검토 메모",
          "generation_note": "생성 메모"
        }
      ]
    }
  ],
  "research_insight": {
    "weekly_observation": "이번 주 관찰 포인트",
    "gsenc_application": "연구과제 아이디어",
    "research_topics": [
      {
        "title": "후속 연구과제 아이디어",
        "description": "설명",
        "related_sections": ["Reality Capture & Digital Survey"]
      }
    ]
  }
}
```

## 4. Public Article Schema

GitHub Pages에 노출되는 기사 데이터는 원문 전문을 포함하지 않는다.

```json
{
  "id": "article-id",
  "section": "BIM & Digital Engineering",
  "title_ko": "한국어 제목",
  "title_original": "Original title",
  "source_name": "Source",
  "source_type": "official_announcement",
  "language": "en",
  "published_at": "2026-07-01",
  "url": "https://example.com",
  "thumbnail": "public/images/articles/example.jpg",
  "summary_ko": "3문장 이내 요약",
  "gsenc_view": "종합건설사 적용 관점",
  "tags": ["BIM", "Digital Engineering"],
  "needs_review": false
}
```

## 5. Source Type Enum

```text
official_announcement
industry_media
government_or_association
global_contractor_case
general_news
trusted_personal_article
unknown
```

## 6. Language Enum

```text
ko
en
zh
```

## 7. Section IDs

```text
featured-issue
bim-digital-engineering
reality-capture-digital-survey
cde-gis
smart-site-safety-intelligence
construction-automation-robotics
ai-workflow-intelligence
research-insight
```
