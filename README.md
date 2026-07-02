# Weekly Digital Construction Hot Topics

`Weekly Digital Construction Hot Topics`는 GS건설 디지털건설팀 관점에서 디지털건설·스마트건설 최신 기술 동향과 글로벌 실무 적용 사례를 주간 단위로 수집·선별·해석하는 뉴스레터 프로젝트이다.

## 핵심 정체성

```text
Smart Construction · BIM · Reality Capture · GIS
```

이 프로젝트는 단순한 뉴스 큐레이션이 아니라, 다음 목적을 가진다.

1. 최신 디지털건설·스마트건설 기술 동향 파악
2. 글로벌 실무 적용 사례 모니터링
3. 종합건설사 적용 가능성 검토
4. 연구과제 아이디어 도출
5. 웹 기반 지식 축적 및 전사 공유

## 발행 정보

| 항목 | 내용 |
|---|---|
| 뉴스레터명 | Weekly Digital Construction Hot Topics |
| 발행 주체 | 디지털건설팀 |
| 대상 독자 | 전사 공유용 |
| 발행 주기 | 주간 |
| 첫 발행 기간 | 2026.06.29 - 2026.07.05 |
| 작성자 표기 | GS건설 디지털건설팀 오무열 |
| 메인 슬로건 | Smart Construction · BIM · Reality Capture · GIS |

## 섹션 구성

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

## 최종 산출물

이 프로젝트는 하나의 주간 뉴스 JSON 데이터를 기준으로 여러 출력물을 생성한다.

```text
1. GitHub Pages용 데이터 및 웹페이지
2. SMART EP 게시판 붙여넣기용 HTML
3. Notion 붙여넣기용 Markdown
```

메일 붙여넣기용 콘텐츠는 초기 범위에서 제외한다.

## 운영 방식

매일:

- RSS 중심 뉴스 자동 수집
- 무료 검색 API/검색 결과는 보조 수집 채널로 별도 실행
- 섹션별 후보 저장
- 원문·메타데이터·썸네일 후보 수집
- 원문 전문은 `data/raw/`에 로컬 저장하고 Git 공개 대상에서 제외

매주:

- 후보 기사 자동 랭킹
- 검토용 초안 JSON 및 후보 리포트 생성
- 사람이 검토
- SMART EP HTML, Notion Markdown, 로컬 Web preview 생성
- 승인된 이슈만 GitHub Pages용 public JSON 생성
- GitHub에 Git push
- GitHub Pages 자동 배포

## 구현 방향

Frontend:

```text
Vite + React + TypeScript
```

Automation:

```text
Python + RSS baseline + supplemental free search collection + later Playwright browser automation
```

Hosting:

```text
GitHub Pages
```

Published site:

```text
https://mooyeol-oh.github.io/dc-newsletter/
```

Current deployment status:

```text
Repository push completed.
First issue public JSON generated and deployed.
GitHub Pages deployment completed through GitHub Actions.
Site URL, issue detail route, and public JSON URLs verified.
Latest verified fix: 63e3837 Fix issue detail research topics rendering.
```

Repository:

```text
GitHub
```

Local path:

```text
F:\dev\dc-newsletter
```
