# Output Formats

## 1. Output Overview

The project generates three output types from the weekly newsletter JSON.

```text
1. GitHub Pages output
2. SMART EP HTML output
3. Notion Markdown output
```

Mail output is excluded from the initial scope.

## 2. GitHub Pages Output

Primary target:

```text
GitHub Pages
```

Frontend:

```text
Vite + React + TypeScript
```

UI direction:

```text
웹앱 전용 카드 UI + 뉴스레터 HTML 미리보기
```

Pages:

```text
/                       최신호 또는 목록 페이지
/issues                 전체 뉴스레터 목록
/issues/:issueId        주간 뉴스레터 상세 페이지
```

2nd phase:

```text
검색 기능
태그 기능
섹션 필터
언어 필터
소스 유형 필터
```

GitHub Pages public data must not expose raw full article text.

Current Phase 4 rule:

```text
Only approved issues are written to public/data by default.
Draft issues generate SMART EP HTML, Notion Markdown, and local web preview only.
Use --allow-draft-public only for local QA when public JSON is needed before approval.
```

Recommended public data path:

```text
public/data/newsletters/YYYY-MM-DD.json
public/images/articles/...
```

## 3. SMART EP HTML Output

Purpose:

- SMART EP 게시판 본문에 CDO 뉴스레터처럼 전체 HTML을 붙여넣기 위한 출력물.

Constraints:

- Use table-based layout.
- Use inline styles as much as possible.
- Avoid JavaScript.
- Avoid iframe.
- External links must open in new tab where possible.
- Images should use local/static URLs if available.
- Use a design optimized for the SMART EP editor and portal rendering.

Recommended visual style:

```text
남색 + 청록 + 그린
Smart Construction · BIM · Reality Capture · GIS
기술 현장감 있는 카드형 레이아웃
```

Recommended structure:

```text
Header
At a Glance
Featured Issue
BIM & Digital Engineering
Reality Capture & Digital Survey
CDE & GIS
Smart Site & Safety Intelligence
Construction Automation & Robotics
AI & Workflow Intelligence
Research Insight
Footer
```

Article card:

```text
언어 배지
출처 유형 배지
제목
출처 · 날짜
핵심 요약
종합건설사 적용 관점에서는
원문 보기
```

Output path:

```text
outputs/smart-ep/YYYY-MM-DD.html
```

If the issue is not approved, the generated HTML includes a visible draft notice.

## 4. Notion Markdown Output

Purpose:

- Notion에 붙여넣기 좋은 Markdown 문서 생성.

Initial mode:

```text
Markdown 복사용
```

Recommended structure:

```markdown
# 지리공간 데이터와 스마트 현장 운영의 확장

뉴스레터: Weekly Digital Construction Hot Topics
기간: 2026.06.29 - 2026.07.05
작성: GS건설 디지털건설팀 오무열
슬로건: Smart Construction · BIM · Reality Capture · GIS

## 이번 주 대표 이슈

## BIM & Digital Engineering

## Reality Capture & Digital Survey

## CDE & GIS

## Smart Site & Safety Intelligence

## Construction Automation & Robotics

## AI & Workflow Intelligence

## Research Insight
```

Article block:

```markdown
### 기사 제목

- 출처: Source
- 날짜: YYYY-MM-DD
- 언어: 영어/중국어/한국어
- 링크: URL

요약: ...

**종합건설사 적용 관점에서는**
...
```

Output path:

```text
outputs/notion/YYYY-MM-DD.md
```

If the issue is not approved, the generated Markdown includes a visible draft notice.

## 5. Web HTML Preview

The project may also generate a standalone HTML preview for QA.

Output path:

```text
outputs/web/YYYY-MM-DD.html
```

This preview can be used to compare the SMART EP version and the GitHub Pages rendering.
