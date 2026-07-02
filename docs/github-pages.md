# GitHub Pages Plan

## 1. Hosting Goal

The primary publishing target is a public GitHub Pages site under the default `github.io` domain.

Configuration:

```text
Hosting: GitHub Pages / github.io
Repository: GitHub
Deployment: automatic deployment via GitHub Actions
Domain: default github.io domain
Authentication: public
```

Recommended URL pattern:

```text
User or organization site: https://<owner>.github.io/
Project site:              https://<owner>.github.io/<repo>/
```

Current project URL:

```text
https://mooyeol-oh.github.io/dc-newsletter/
```

Current deployment status:

```text
Repository: https://github.com/mooyeol-oh/dc-newsletter
Public data on main: generated for issue 2026-07-05
GitHub Pages URL: https://mooyeol-oh.github.io/dc-newsletter/
Phase 6 status: complete
Latest verified deployment: 63e3837 Fix issue detail research topics rendering
Verified workflow run: 28515007284
Verified result: build success, deploy success, site/public JSON URLs return 200 OK
Verified issue detail route: https://mooyeol-oh.github.io/dc-newsletter/#/issues/2026-07-05 renders content
```

Deployment notes:

- Repository Settings -> Pages must use GitHub Actions as the source.
- Earlier failures were caused by GitHub Pages being disabled for the repository.
- After enabling Pages manually, the `Deploy GitHub Pages` workflow completed successfully.
- A later issue-detail white screen was caused by missing `research_topics[].related_sections` data; the React component now tolerates missing values and the first issue JSON includes related sections.
- Keep issue index URLs base-safe for project-site routing. Use hash-only issue links such as `#/issues/2026-07-05` or generate links inside the React app from `issue_id`.

If the project is deployed as a GitHub Pages project site, configure the Vite `base` path to match the repository name, for example:

```ts
// vite.config.ts
export default defineConfig({
  base: '/dc-newsletter/',
  plugins: [react()],
})
```

## 2. Frontend Stack

```text
Vite + React + TypeScript
```

Recommended package baseline:

```text
react
react-dom
vite
typescript
@vitejs/plugin-react
```

Optional later:

```text
lucide-react
fuse.js
clsx
zod
```

## 3. Web App Information Architecture

Initial pages:

```text
/                 Home or latest issue
/issues           Newsletter issue list
/issues/:issueId  Issue detail
```

Second phase:

```text
/search           Search page
/tags/:tag        Tag page
/sections/:id     Section archive
```

For GitHub Pages project sites, client-side routing must be handled carefully. Prefer one of the following in the initial version:

```text
Option A: Hash routing, e.g. /#/issues/2026-07-05
Option B: Static generated paths with a 404 fallback
```

## 4. Suggested Frontend Structure

```text
src/
  main.tsx
  App.tsx
  components/
    Layout.tsx
    IssueCard.tsx
    SectionBlock.tsx
    ArticleCard.tsx
    FeaturedIssue.tsx
    ResearchInsight.tsx
    NewsletterPreview.tsx
  pages/
    HomePage.tsx
    IssuesPage.tsx
    IssueDetailPage.tsx
  lib/
    newsletter.ts
    dates.ts
    sections.ts
  styles/
    global.css
    newsletter.css
```

## 5. Public Data Structure

```text
public/
  data/
    index.json
    newsletters/
      2026-07-05.json  # approved issues only
  images/
    articles/
    sections/
```

Draft issues are not published under `public/data/newsletters/`. Until an issue is approved, `public/data/index.json` may intentionally contain an empty issue list.

`public/data/index.json` example:

```json
{
  "issues": [
    {
      "issue_id": "2026-07-05",
      "period_label": "2026.06.29 - 2026.07.05",
      "title": "Weekly Digital Construction Hot Topics",
      "featured_title": "대표 이슈 제목",
      "published_at": "2026-07-07",
      "url": "/#/issues/2026-07-05"
    }
  ]
}
```

If hash routing is used, the public URL can be generated as:

```text
/#/issues/2026-07-05
```

## 6. GitHub Actions Workflow

The repository should include a GitHub Actions workflow file.

Recommended path:

```text
.github/workflows/deploy.yml
```

Workflow steps:

```text
1. Checkout repository
2. Set up Node.js
3. npm install
4. npm run build
5. Upload dist/ as a Pages artifact
6. Deploy the artifact to GitHub Pages
```

Recommended GitHub Actions approach:

```text
- Use GitHub Pages environment
- Use actions/upload-pages-artifact
- Use actions/deploy-pages
- Use the default GITHUB_TOKEN permissions
```

Secrets:

- A separate deployment token is usually not required when using GitHub Pages with GitHub Actions in the same repository.
- If a custom deployment method is used, store any token in GitHub Actions secrets.
- Never commit deployment tokens or credentials.

## 7. Public Content Warning

Because the site is public:

- Do not expose `data/raw`.
- Do not expose full article text.
- Publish only approved newsletter JSON under `public/data/newsletters/`.
- Publish summaries and project-generated interpretation only.
- Confirm image usage before committing downloaded images.
- Use local thumbnails only when rights are acceptable for public reposting.

## 8. Recommended Initial Branch Strategy

```text
main only at first
```

Workflow:

```text
local review -> commit -> push main -> GitHub Actions workflow -> GitHub Pages deploy
```

Later:

```text
dev branch + pull request + reviewer approval
```
