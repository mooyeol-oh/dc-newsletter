# Source Strategy

## 1. 언어 범위

수집 대상 언어:

```text
한국어 + 영어 + 중국어
```

최종 뉴스레터 콘텐츠는 한국어로 제공한다.

- 영어 원문: 한국어 번역 요약 제공
- 중국어 원문: 한국어 번역 요약 제공
- 필요 시 원문 언어 배지를 표시한다.

## 2. 소스 우선순위

```text
1. 기업 공식 블로그 / 제품 발표
2. 전문 매체
3. 정부·협회·표준기관
4. 글로벌 건설사·기술사례
5. 일반 뉴스
6. 신뢰도 높은 인물의 블로그, 아티클, 에세이 등
```

LinkedIn article/post도 신뢰도 높은 인물 또는 기관의 글일 경우 후보에 포함할 수 있다. 단, 로그인 필요 콘텐츠는 자동 수집 대상에서 제외하고 수동 후보 입력으로 처리한다.

## 3. 수집 대상 예시

### 기업 공식 블로그 / 제품 발표

- Autodesk Construction Cloud Blog
- Bentley Systems Blog
- Trimble Construction Blog
- Hexagon Geosystems Blog
- Leica Geosystems Blog
- Esri Blog
- DroneDeploy Blog
- Matterport Blog
- OpenSpace Blog
- Procore Blog
- Nemetschek Group
- Graphisoft
- Oracle Construction and Engineering
- Buildots
- Dusty Robotics
- HP SitePrint
- Boston Dynamics
- DJI Enterprise
- Unitree Robotics
- FARO

### 전문 매체

- ENR
- Construction Dive
- Construction Technology
- BuiltWorlds
- Smart Cities Dive
- Geo Week News
- Commercial UAV News
- BIMplus
- AEC Magazine
- Engineering News-Record
- The Robot Report
- Robotics 24/7
- AI타임스
- 로봇신문
- 캐드앤그래픽스
- 디지털투데이
- 헬로티

### 정부·협회·표준기관

- buildingSMART International
- ISO 관련 공개 자료
- NIST
- CDBB archive 또는 관련 UK digital built environment sources
- 국토교통부
- 스마트건설지원센터
- 한국건설기술연구원
- 한국도로공사 스마트건설 관련 발표
- 중국 주택도농건설부 관련 발표
- 싱가포르 BCA
- UK Government construction innovation sources

### 글로벌 건설사·기술사례

- Skanska
- Bouygues Construction
- Vinci Construction
- Turner Construction
- Bechtel
- DPR Construction
- Mortenson
- Laing O'Rourke
- Gammon Construction
- China State Construction Engineering Corporation
- Kajima
- Obayashi
- Shimizu

### 중국어 소스 예시

- 智慧工地 관련 전문 매체
- 建筑机器人 관련 기업 블로그
- 工程数字化 관련 정부·협회 발표
- BIM施工 및 工程GIS 관련 기술 기사
- 无人机工地测绘, 点云施工 관련 사례

## 4. 소스 메타데이터 관리

각 소스는 `data/sources/sources.yml` 또는 `data/sources/sources.json`에 관리한다.

권장 필드:

```json
{
  "id": "autodesk-construction-cloud-blog",
  "name": "Autodesk Construction Cloud Blog",
  "language": "en",
  "country_or_region": "US",
  "source_type": "official_blog",
  "priority": 1,
  "base_url": "https://construction.autodesk.com/blog/",
  "rss_url": null,
  "sections": ["BIM & Digital Engineering", "CDE & GIS"],
  "enabled": true,
  "requires_login": false,
  "notes": "Official Autodesk construction product blog"
}
```

## 5. 원문 전문 저장 정책

원문 전문은 내부 처리와 요약 검토를 위해 저장할 수 있다. 다만 공개 웹앱에는 원문 전문을 노출하지 않는다.

저장 구분:

```text
data/raw/       내부 처리용 원문 전문 저장
data/processed/ 정규화된 후보 기사 저장
public/data/    공개 가능한 요약 데이터만 저장
```

## 6. 신뢰도 표시

각 후보 기사에는 신뢰도 또는 출처 유형을 표시한다.

```text
official_announcement
industry_media
government_or_association
global_contractor_case
general_news
trusted_personal_article
unknown
```

`unknown` 또는 `trusted_personal_article`은 자동 선정 전에 사람이 검토한다.
