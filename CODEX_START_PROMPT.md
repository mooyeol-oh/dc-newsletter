# Codex Start Prompt

Use this prompt in Codex Windows App when starting the project.

```text
You are working on the `dc-newsletter` project at `F:\dev\dc-newsletter`.

Read `AGENTS.md` first and follow it strictly.

Goal:
Build an automation-first newsletter system named `Weekly Digital Construction Hot Topics` for GS건설 디지털건설팀.

Main slogan:
Smart Construction · BIM · Reality Capture · GIS

Primary output:
GitHub Pages.

Additional outputs:
1. SMART EP 게시판 붙여넣기용 HTML
2. Notion 붙여넣기용 Markdown

Tech stack:
- Vite + React + TypeScript for frontend
- Python for collection, extraction, ranking, and output generation
- GitHub repository
- github.io automatic deployment

Start by creating the repository skeleton according to `docs/repository-structure.md`.
Then initialize a Vite + React + TypeScript frontend and create a sample issue page from a sample JSON.
Do not implement full crawling before the skeleton, data schema, and sample rendering are complete.

Important:
- Keep all final newsletter content in Korean.
- Keep raw full article text separate from public outputs.
- Do not expose full article text on the public GitHub Pages.
- Do not use login-required sources.
- Preserve the fixed section taxonomy in `AGENTS.md`.
```
