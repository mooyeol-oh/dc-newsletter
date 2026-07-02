# AGENTS.md

## Project Identity

Project name: `dc-newsletter`

Newsletter name: `Weekly Digital Construction Hot Topics`

Publishing unit: `디지털건설팀`

Author label: `GS건설 디지털건설팀 오무열`

Main slogan:

```text
Smart Construction · BIM · Reality Capture · GIS
```

Primary goal:

- 디지털건설·스마트건설 분야의 최신 기술 동향과 글로벌 실무 적용 사례를 매일 자동 수집한다.
- 주간 단위로 후보 기사를 랭킹하고 사람이 검토할 수 있는 초안을 생성한다.
- 최종 승인된 데이터를 기반으로 다음 산출물을 생성한다.
  - GitHub Pages용 JSON 기반 웹페이지
  - SMART EP 게시판 붙여넣기용 HTML
  - Notion 붙여넣기용 Markdown
- 최우선 결과물은 `GitHub Pages`에 자동 배포되는 웹페이지이다.

## Operating Environment

Default local path:

```text
F:\dev\dc-newsletter
```

Development tools:

- Codex Windows App
- VS Code
- GitHub
- GitHub Pages

Frontend stack:

- Vite
- React
- TypeScript

Automation stack:

- Python preferred for collection, extraction, normalization, ranking, and content generation.
- Browser automation is allowed.
- Playwright is preferred over Selenium unless project constraints require Selenium.
- RSS-first collection is preferred.
- Search engine result page collection is allowed.
- Login-required sources are excluded.

Deployment:

- GitHub repository.
- Automatic deployment to github.io via GitHub Actions.
- Public access using the default github.io domain.

## Newsletter Sections

Use the following fixed section taxonomy. Do not create overlapping sections unless explicitly requested.

```text
01. Featured Issue
02. BIM & Digital Engineering
03. Reality Capture & Digital Survey
04. CDE & GIS
05. Smart Site & Safety Intelligence
06. Construction Automation & Robotics
07. AI & Workflow Intelligence
08. Research Insight
```

### Section Classification Rules

`Featured Issue`

- Use for the single most important issue of the week.
- Select one article, official announcement, report, or field case that best represents the week.
- This section must include a stronger interpretation block than normal article cards.

`BIM & Digital Engineering`

- Use for BIM, digital engineering, ISO 19650, model-based coordination, model-based quantity takeoff, design review, BIM education, BIM management, and BIM standardization.
- If the article is mainly about BIM model process, BIM standard, or model-based engineering, classify here.

`Reality Capture & Digital Survey`

- Use for laser scanning, mobile LiDAR, drones, drone mapping, Matterport, 360 cameras, Portal Cam, Scan-to-BIM, point clouds, and site reality digitization.
- If the article is mainly about capturing physical site conditions as digital geometry or imagery, classify here.

`CDE & GIS`

- Use for Common Data Environment, Autodesk Construction Cloud, electronic drawings, document management, BIM data platforms, GIS, geospatial platforms, dashboards, project data integration, and project-level data governance.
- If the article is mainly about integrating, managing, visualizing, or operating project data, classify here.

`Smart Site & Safety Intelligence`

- Use for AI CCTV, computer vision safety monitoring, worker location tracking devices, IoT site sensors, smart safety systems, smart site operation, concrete delivery tracking, environment sensors, equipment tracking, access control, and real-time site monitoring.
- This is the correct default section for topics such as:
  - AI CCTV
  - 현장 작업자 위치 파악 디바이스
  - IoT 기반 현장 데이터 취득
  - 작업자 위험구역 감지
  - 장비 위치 추적
  - 온습도, 분진, 소음, 진동 등 환경 센서
  - 스마트 안전 웨어러블
  - 실시간 레미콘 운송정보

`Construction Automation & Robotics`

- Use for construction robots, material handling robots, humanoid robots for construction, quadruped robots, autonomous equipment, robotic layout, 3D printing, automated construction systems, and physical AI.
- If the core of the article is a machine physically performing or supporting construction work, classify here.

`AI & Workflow Intelligence`

- Use for LLM, RAG, AI agents, AI-based document automation, report generation, drawing review automation, cost estimate automation, contract review automation, construction workflow automation, and knowledge work automation.
- Do not classify every AI article here. Classify by the target work domain first.
- Examples:
  - AI CCTV -> `Smart Site & Safety Intelligence`
  - AI point cloud analysis -> `Reality Capture & Digital Survey`
  - AI BIM clash review -> `BIM & Digital Engineering`
  - AI report generation -> `AI & Workflow Intelligence`

`Research Insight`

- Use as the weekly synthesis section.
- Include observations, GS건설 application implications, 디지털건설팀 perspective, and possible research project themes.
- This section should not introduce many new articles. It should synthesize the selected weekly articles.

## Tone and Writing Rules

Target readers:

- 전사 공유용 readers.
- Non-specialists should be able to understand the content.
- The newsletter should still contain practical insight for digital construction practitioners.

Tone:

- 담백하고 전문적인 전사 공유형.
- Avoid hype.
- Avoid overstating research maturity or commercial readiness.
- Distinguish clearly between actual field application, pilot/PoC, product announcement, research demo, and speculative concept.

Writing style:

- Use Korean as the final newsletter language.
- English and Chinese source content must be translated into Korean.
- Use 평서형 as the main style.
- Use 일부 명사형 종결 only where it improves newsletter readability, labels, and summary headers.
- Avoid overly technical explanations unless they are necessary for practical understanding.
- Avoid exposing collection mechanisms such as RSS, search API, or scraping in reader-facing summaries unless that mechanism itself is the subject of the article.

Article card structure:

```text
기사 제목
출처 · 날짜 · 언어
핵심 요약
종합건설사 적용 관점에서는
원문 보기
```

Weekly synthesis structure:

```text
이번 주 관찰 포인트
연구과제 아이디어
```

## Source Policy

Languages:

- Korean
- English
- Chinese

Source priority:

```text
1. 기업 공식 블로그 / 제품 발표
2. 전문 매체
3. 정부·협회·표준기관
4. 글로벌 건설사·기술사례
5. 일반 뉴스
6. 신뢰도 높은 인물의 블로그, 아티클, 에세이, LinkedIn article/post 등
```

Collection strategy:

- Prefer RSS and official feeds when available.
- Use official product blogs and press rooms before secondary news coverage.
- Use search engine result pages when RSS is unavailable.
- Use browser automation when static HTTP collection is insufficient.
- Exclude login-required sources from automatic collection.
- Chinese sources are included.

Selection criteria:

```text
- 실제 현장 적용 사례 우선
- 공식 발표 또는 신뢰도 높은 출처 우선
- 디지털건설/스마트건설 관련성
- 단순 AI 일반 뉴스 제외
- 언어·지역 다양성
```

Interpretation criteria:

```text
- 종합건설사 적용 가능성
- 연구과제 후보 여부
```

Important separation:

- Do not use `GS건설 연구과제화 가능성` as the primary article selection criterion. This avoids narrowing the source pool too early.
- Use research potential later in the interpretation and `Research Insight` sections.

## Copyright and Public Output Rules

The project may store article full text locally or in internal project data for summarization and review. However:

- Do not publish full article text to the public GitHub Pages unless the source license explicitly allows it.
- Public outputs should include title, source, date, URL, summary, brief excerpt, thumbnail when allowed, and project-generated interpretation.
- Avoid long verbatim quotations.
- Store raw full text separately from public generated outputs.
- Prefer metadata and generated summaries for public web rendering.

Recommended distinction:

```text
data/raw/       내부 처리용 원문 또는 추출 텍스트
data/processed/ 정규화·요약·랭킹 데이터
public/data/    GitHub Pages에서 공개 가능한 JSON
```

## Image Policy

Allowed:

- Article source thumbnails.
- Official blog/product announcement images.
- Locally downloaded images stored in the repository when allowed.
- Section-level default icon cards when no reliable image exists.

Not allowed by default:

- Unrelated free stock images when they are not from the news source.
- Login-required images.
- Images with unclear rights if they are republished publicly.

Fallback:

- Use section-specific icon/gradient cards.
- GitHub Pages must remain readable even without thumbnails.

## Automation Workflow

Daily workflow:

```text
1. Collect candidate news by section.
2. Extract metadata, text, thumbnail URL, source, published date, language, and URL.
3. Save raw and normalized candidate data.
4. Deduplicate by canonical URL and title similarity.
5. Store section-level candidates.
```

Weekly workflow:

```text
1. Aggregate candidates for the target week.
2. Rank articles by source priority, field-application relevance, credibility, recency, and language/region diversity.
3. Select one Featured Issue.
4. Select 1–2 articles per section.
5. Generate a draft newsletter JSON.
6. Generate SMART EP HTML, Notion Markdown, and web app data.
7. Human reviews draft and edits data if needed.
8. Commit and push to GitHub.
9. GitHub Pages auto-deploys.
```

Automation target level:

- Initial target: Level 3.

```text
Level 3 = 자동 수집 + 후보 랭킹 + 초안 생성 + 사람이 검토 + HTML/Markdown/Web data 생성 + Git push 배포
```

Do not implement full automatic publication without human review unless explicitly requested later.

## Recommended Repository Structure

```text
dc-newsletter/
  AGENTS.md
  README.md
  docs/
    project-spec.md
    automation-plan.md
    source-strategy.md
    keyword-taxonomy.md
    data-schema.md
    output-formats.md
    github-pages.md
    codex-workflow.md
  scripts/
    collect/
    extract/
    rank/
    generate/
    utils/
  data/
    sources/
    raw/
    processed/
    newsletters/
  public/
    data/
    images/
  outputs/
    smart-ep/
    notion/
    web/
  src/
    components/
    pages/
    lib/
    styles/
  .github/workflows/deploy.yml
  package.json
  pyproject.toml
```

## Implementation Principles for Codex

When modifying this project:

1. Preserve the fixed section taxonomy unless the user explicitly changes it.
2. Keep generated public content in Korean.
3. Keep raw collected text separate from public outputs.
4. Use JSON as the single source of truth for each issue.
5. Generate SMART EP HTML, Notion Markdown, and web content from the same JSON data.
6. Prefer deterministic scripts over manual copy-paste.
7. Avoid hardcoding secrets or API keys.
8. Use `.env` for local configuration and never commit it.
9. Keep browser automation polite: reasonable delays, low request volume, no login bypassing.
10. Do not scrape sources that explicitly block automated access in a way that violates usage terms.
11. If an article cannot be safely extracted, store URL and metadata only.
12. If source credibility is unclear, mark it as `needs_review`.
13. If a source is a blog, LinkedIn post, essay, or personal article, classify the source type accordingly.
14. Every selected article must have a source URL.
15. Every generated interpretation should be clearly separated from source summary.

## Commands Placeholder

These commands are placeholders and should be implemented after the repository is initialized.

```powershell
# Collect daily candidates
python scripts/collect/daily_collect.py --date 2026-07-01

# Build weekly draft
python scripts/generate/build_weekly_draft.py --week 2026-06-29_2026-07-05

# Generate outputs
python scripts/generate/generate_outputs.py --issue 2026-07-05

# Run frontend locally
npm install
npm run dev

# Build GitHub Pages
npm run build
```

## Definition of Done

A weekly issue is complete when:

- `data/newsletters/YYYY-MM-DD.json` exists.
- The issue includes one Featured Issue.
- Each major section has 1–2 selected articles where available.
- All English and Chinese materials are translated into Korean for the final content.
- SMART EP HTML is generated.
- Notion Markdown is generated.
- GitHub Pages site renders the issue detail page.
- Public output does not expose full copyrighted article text.
- Human review status is marked as approved.
