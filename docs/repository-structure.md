# Repository Structure

## 1. Recommended Root Structure

```text
dc-newsletter/
  AGENTS.md
  README.md
  CODEX_START_PROMPT.md
  docs/
  scripts/
  data/
  public/
  outputs/
  src/
  package.json
  pnpm-lock.yaml
  pnpm-workspace.yaml
  pyproject.toml
  requirements.txt
  .github/workflows/deploy.yml
  .env.example
  .gitignore
```

## 2. `docs/`

Project planning and implementation documents.

```text
docs/
  project-spec.md
  automation-plan.md
  source-strategy.md
  keyword-taxonomy.md
  data-schema.md
  output-formats.md
  github-pages.md
  codex-workflow.md
  repository-structure.md
```

## 3. `scripts/`

Automation scripts.

```text
scripts/
  collect/
    collect_rss.py
    collect_search.py
    collect_browser.py
    daily_collect.py
  extract/
    extract_article.py
    extract_metadata.py
    extract_thumbnail.py
  rank/
    deduplicate.py
    score_candidates.py
    select_weekly_articles.py
  generate/
    renderers.py
    build_weekly_draft.py
    generate_smart_ep_html.py
    generate_notion_markdown.py
    generate_public_json.py
    generate_web_preview.py
    generate_outputs.py
  utils/
    dates.py
    urls.py
    text.py
    files.py
    logging.py
```

## 4. `data/`

Internal data store.

```text
data/
  sources/
    sources.json
    rss_feeds.json
    search_queries.json
  raw/
    YYYY-MM-DD/
  processed/
    YYYY-MM-DD.json
    weekly/
      YYYY-MM-DD_YYYY-MM-DD.json
      selection-YYYY-MM-DD_YYYY-MM-DD.json
  newsletters/
    YYYY-MM-DD.json
```

`data/raw` may include full article text. Do not publish it directly.

## 5. `public/`

GitHub Pages public assets.

```text
public/
  data/
    index.json
    newsletters/
      YYYY-MM-DD.json  # approved issues only
      .gitkeep
  images/
    articles/
    sections/
```

Only public-safe, approved summaries and image assets should be placed here. Draft newsletter JSON should remain outside `public/data/newsletters/`.

## 6. `outputs/`

Generated copy/paste outputs.

```text
outputs/
  review/
    YYYY-MM-DD-candidates.md
  smart-ep/
    YYYY-MM-DD.html
  notion/
    YYYY-MM-DD.md
  web/
    YYYY-MM-DD.html
```

## 7. `src/`

React frontend.

```text
src/
  main.tsx
  App.tsx
  components/
  pages/
  lib/
  styles/
```

## 8. Configuration Files

`.env.example` should include placeholders only.

```text
SEARCH_USER_AGENT=
COLLECT_DELAY_SECONDS=3
GITHUB_PAGES_BASE_URL=
```

Never commit `.env`.
