# Automation Plan

## 1. 최종 목표

매일 자동으로 디지털건설·스마트건설 관련 뉴스를 수집하고, 매주 후보 기사를 선별하여 사람이 검토할 수 있는 초안 데이터를 생성한다. 요약·번역·해석 생성은 초안 선정 이후 단계에서 수행한다.

```text
1. GitHub Pages용 데이터 및 페이지
2. SMART EP 게시판 붙여넣기용 HTML
3. Notion 붙여넣기용 Markdown
```

가장 중요한 목표는 `GitHub Pages`에 Push하는 것이다.

## 2. 자동화 수준

초기 목표는 `Level 3`이다.

```text
Level 3 = 자동 수집 + 후보 랭킹 + 초안 생성 + 사람 검토 + HTML/Markdown/Web data 생성 + Git push 배포
```

완전 자동 발행은 초기 범위가 아니다.

## 3. 매일 자동 수집 흐름

```text
1. 날짜별 수집 작업 시작
2. RSS 피드 수집
3. RSS가 제공하는 공식 블로그/제품 발표 후보 수집
4. 검색 결과와 무료 검색 API는 보조 채널로 별도 실행
5. 필요 시 Playwright 기반 브라우저 자동화는 후속 단계에서 실행
6. 후보 URL 정규화
7. 제목, 출처, 날짜, 언어, URL, RSS 발췌, 가능한 원문 HTML/텍스트 추출
8. 섹션 후보 분류
9. 중복 제거
10. raw/processed 데이터 저장
```

## 4. 매주 뉴스레터 생성 흐름

```text
1. 대상 주간 후보 기사 로드
2. 섹션별 후보 정리
3. 랭킹 점수 계산
4. 대표 이슈 1개 선정
5. 섹션별 1~2개 기사 선정
6. 사람이 검토할 draft JSON 생성
7. 요약·번역·해석 placeholder 유지
8. 검토용 후보 리포트 생성
9. Codex가 현재 수집된 원문과 후보 데이터를 읽고 요약, 한국어 번역, GS건설 적용 관점, Research Insight를 draft에 반영
10. SMART EP HTML, Notion Markdown, 로컬 Web preview 재생성
11. 사람 검토 및 승인
12. 승인 이후 GitHub Pages용 public JSON 생성
13. GitHub commit/push
14. GitHub Pages 자동 배포
```

## 5. 수집 방식 우선순위

```text
1. RSS
2. 공식 블로그/프레스룸/제품 발표 페이지
3. 정부·협회·표준기관 페이지
4. 전문 매체 검색 결과
5. 일반 검색엔진 결과
6. Playwright 기반 브라우저 자동화
```

## 6. 허용된 자동화 방식

- RSS 수집 허용
- 검색엔진 결과 페이지 수집 허용
- 브라우저 자동화 허용
- 중국어 소스 수집 포함
- 기사 전문 저장 허용
- 원문 썸네일 사용 허용
- 공식 블로그 이미지 사용 허용
- 이미지 로컬 다운로드 및 GitHub 저장 허용

## 7. 제외 대상

- 로그인 필요한 사이트 자동 수집 제외
- 유료 기사 전문 수집 제외
- 우회 로그인, 세션 탈취, 접근제어 회피 금지
- 단순 AI 일반 뉴스 제외
- 뉴스 출처와 무관한 무료 이미지 사용 제외
- 메일용 콘텐츠 생성은 초기 범위에서 제외

## 8. 데이터 저장 흐름

```text
data/raw/YYYY-MM-DD/<source-id>/
  - 원문 수집 결과
  - 전문 텍스트
  - 원본 HTML 일부 또는 추출 텍스트
  - 공개 웹에 직접 노출하지 않음

data/processed/YYYY-MM-DD.json
  - 정규화된 후보 기사
  - RSS 수집 결과
  - 섹션 후보 분류

data/processed/weekly/YYYY-MM-DD_YYYY-MM-DD.json
  - 주간 범위 후보
  - 중복 제거
  - 랭킹 점수
  - 추천 섹션

data/newsletters/YYYY-MM-DD.json
  - 사람이 검토할 주간 뉴스레터 데이터
  - 승인 전 draft 상태에서는 요약·번역·해석이 placeholder일 수 있음
  - Phase 5 이후에는 검토용 요약·번역·해석이 채워질 수 있음
  - 승인 후 최종 출력물의 단일 원천 데이터

public/data/newsletters/YYYY-MM-DD.json
  - GitHub Pages에서 공개 가능한 데이터
  - 전문 원문 제외
  - 승인된 이슈만 생성
```

## 9. 추천 스크립트 구성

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

## 10. 사람 검토 단계

사람 검토 단계에서는 다음을 확인한다.

- 기사 선정이 섹션 목적에 맞는지
- 단순 AI 일반 뉴스가 들어가지 않았는지
- 요약이 원문을 왜곡하지 않았는지
- 영어·중국어 번역이 자연스러운지
- GS건설 적용 관점이 과장되지 않았는지
- Research Insight가 연구과제 발굴 관점에서 의미 있는지
- 공개 웹앱에 전문 원문이 노출되지 않는지

## 11. 자동화 실행 예시

```powershell
# 매일 후보 수집
python scripts/collect/daily_collect.py --date 2026-07-01

# 주간 후보 집계 및 초안 생성
python scripts/generate/build_weekly_draft.py --start 2026-06-29 --end 2026-07-05

# Phase 5: Codex가 data/newsletters, data/processed, data/raw를 읽고
# 요약·번역·해석을 draft JSON에 직접 반영

# 검토용 출력물 생성 또는 재생성
python scripts/generate/generate_outputs.py --issue 2026-07-05

# 웹앱 빌드
pnpm run build

# 승인 후 public JSON 생성, Git push, GitHub Actions workflow 자동 배포
```
