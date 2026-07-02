# Codex Workflow

## 1. Purpose

This document explains how Codex should be used in the `dc-newsletter` project.

Codex should help with:

- Repository initialization
- Python automation scripts
- React/Vite frontend implementation
- GitHub Actions workflow configuration
- Newsletter HTML/Markdown generation
- Debugging local Windows issues
- Iterative improvement of search, ranking, and output generation

## 2. Initial Setup Tasks for Codex

Codex should first create the repository structure.

```text
F:\dev\dc-newsletter
```

Then create:

```text
AGENTS.md
README.md
docs/
scripts/
data/
public/
outputs/
src/
```

## 3. Suggested Implementation Order

### Phase 1 — Project Skeleton

```text
1. Initialize Git repository.
2. Create AGENTS.md and docs.
3. Initialize Vite + React + TypeScript.
4. Create basic issue list and issue detail pages.
5. Add sample newsletter JSON.
6. Render sample JSON in the web app.
```

### Phase 2 — Data Pipeline

```text
1. Create source registry.
2. Create RSS collector.
3. Create supplemental free search collector.
4. Save raw HTML/text locally under data/raw.
5. Save normalized candidates under data/processed.
6. Keep data/raw excluded from Git for public repository operation.
7. Defer Playwright and richer extraction until RSS baseline is stable.
```

### Phase 3 — Ranking and Draft Generation

```text
1. Deduplicate candidates.
2. Score candidates.
3. Select weekly articles.
4. Generate weekly draft JSON.
5. Mark review status.
6. Generate review report for human selection.
7. Keep summary, translation, GS건설 interpretation, and Research Insight as placeholders until Phase 5.
```

### Phase 4 — Output Generators

```text
1. Generate SMART EP HTML.
2. Generate Notion Markdown.
3. Generate local HTML preview.
4. Generate public JSON for GitHub Pages only after human approval.
```

### Phase 5 — Summary, Translation, and Interpretation

```text
1. Codex reads the selected issue JSON, processed candidates, and locally stored raw text.
2. Generate Korean summaries for selected articles.
3. Translate or Korean-summarize English and Chinese source content.
4. Generate GS건설 application views.
5. Strengthen the Featured Issue interpretation.
6. Generate Research Insight.
7. Keep review.approved=false until human approval.
8. Regenerate SMART EP HTML, Notion Markdown, and local web preview.
9. Do not generate public JSON before approval.
```

### Phase 6 — Deployment

```text
1. Create GitHub Actions workflow.
2. Build Vite app.
3. Deploy to GitHub Pages.
4. Document deployment procedure.
```

## 4. Important Rules for Codex

- Always respect `AGENTS.md`.
- Do not change the fixed section taxonomy without explicit user approval.
- Keep generated final newsletter content in Korean.
- Treat English and Chinese sources as inputs to Korean content.
- Keep full article text out of public web data.
- Do not hardcode secrets.
- Use `.env` for local variables.
- Use `.gitignore` to exclude raw data if needed.
- Prefer small, testable scripts.
- Keep output generation deterministic.
- Use JSON as the single source of truth.

## 5. Suggested Local Commands

```powershell
# Python virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Vite app
pnpm install
pnpm run dev

# Daily collection
python scripts\collect\daily_collect.py --date 2026-06-29

# Weekly draft
python scripts\generate\build_weekly_draft.py --start 2026-06-29 --end 2026-07-05

# Generate outputs
python scripts\generate\generate_outputs.py --issue 2026-07-05

# Phase 5 content generation
# Codex reads data\newsletters, data\processed, and data\raw,
# then updates the draft JSON directly and regenerates outputs.

# Build web app
pnpm run build
```

## 6. Recommended `.gitignore`

```text
.env
.venv/
node_modules/
dist/
__pycache__/
*.pyc
.DS_Store

# Consider excluding raw full text if repository is not private
data/raw/
```

## 7. Human Review Workflow

Codex should not assume that collected and generated content is final.

Recommended review process:

```text
1. Generate draft newsletter JSON.
2. Codex enriches the draft with Korean summaries, translation, GS건설 views, and Research Insight.
3. Codex regenerates SMART EP, Notion Markdown, and local web preview.
4. User reviews selected articles and generated interpretation.
5. User edits or approves draft.
6. Approved issues generate public JSON.
7. Commit and push.
```

## 8. First Issue Context

First issue period:

```text
2026.06.29 - 2026.07.05
```

Newsletter metadata:

```text
Newsletter name: Weekly Digital Construction Hot Topics
Publisher: 디지털건설팀
Author label: GS건설 디지털건설팀 오무열
Slogan: Smart Construction · BIM · Reality Capture · GIS
```

Current first issue status:

```text
Issue: 2026-07-05
Status: approved
Phase 5: completed
Public JSON: generated
Repository push: completed
GitHub Pages URL: https://mooyeol-oh.github.io/dc-newsletter/
Phase 6: completed
Latest verified deployment: 63e3837 Fix issue detail research topics rendering
Verified workflow run: 28515007284
Verified result: build success, deploy success, site/public JSON URLs return 200 OK
Verified issue detail route: https://mooyeol-oh.github.io/dc-newsletter/#/issues/2026-07-05 renders content
Post-deployment fix: Research Insight rendering now handles missing related_sections safely, and first issue JSON includes related section tags.
```
