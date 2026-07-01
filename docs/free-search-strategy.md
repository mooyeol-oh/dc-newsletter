# Free Search Strategy

## 목적

Phase 2의 기본 수집은 RSS가 있는 소스만 사용한다. 검색 결과와 무료 검색 API는 RSS로 놓치는 후보를 보강하기 위한 보조 채널로 둔다.

## 우선순위

```text
1. RSS 수집 결과
2. 공식 블로그/프레스룸의 사이트 검색 또는 RSS
3. 무료 검색 API
4. 무료 검색 결과 페이지
5. Codex 수동 검색 프롬프트 기반 후보 보강
```

## 무료 검색 API 후보

### GDELT 2.1 Doc API

- 장점: 무료, 뉴스 검색에 적합, 언어/기간/키워드 검색 가능
- 용도: 글로벌 뉴스 후보 보강
- 주의: 결과 품질이 검색어에 크게 좌우되므로 사람이 검토해야 한다.

예시:

```text
https://api.gdeltproject.org/api/v2/doc/doc?query="construction robotics"&mode=artlist&format=json&maxrecords=25
```

### Crossref API

- 장점: 무료, 학술/보고서성 자료 탐색 가능
- 용도: Research Insight 후보 보강
- 주의: 일반 뉴스보다 연구자료에 적합하다.

예시:

```text
https://api.crossref.org/works?query=construction%20digital%20twin&rows=20
```

### arXiv API

- 장점: 무료, AI/robotics/BIM 관련 연구 탐색 가능
- 용도: Research Insight 보조 후보
- 주의: 건설 실무 적용 사례보다 연구 데모가 많다.

예시:

```text
https://export.arxiv.org/api/query?search_query=all:construction%20robotics&start=0&max_results=10
```

## 무료 검색 결과 페이지

검색 결과 페이지 수집은 낮은 빈도와 제한된 요청량으로만 사용한다.

원칙:

- 로그인 우회 금지
- robots/약관상 명백히 금지된 방식 금지
- 짧은 시간 대량 요청 금지
- 실패하면 URL과 검색어만 기록
- 검색 결과에서 직접 원문 전문을 공개하지 않음

## Phase 2 적용 범위

Phase 2에서는 검색어와 검색 프롬프트를 준비하고, GDELT 기반 보조 수집기를 별도 실행 가능한 형태로 둔다. 자동 daily collection은 RSS 중심으로 유지한다.

검색 기반 후보 수집기는 이후 다음 방식으로 확장한다.

```text
scripts/collect/collect_search.py
  1. data/sources/search_queries.json 로드
  2. GDELT 무료 API 호출
  3. 결과 URL 정규화
  4. RSS 후보와 같은 candidate schema로 저장
  5. source_type 또는 needs_review 표시
```

현재 구현 메모:

- `scripts/collect/collect_search.py`는 GDELT 보조 수집기를 제공한다.
- 네트워크 상태에 따라 SSL timeout이 발생할 수 있으므로 `--max-queries`로 작은 단위 실행을 권장한다.
- 중국어 후보는 초기 안정성을 위해 Google News 중국어 검색 RSS도 함께 사용한다.
