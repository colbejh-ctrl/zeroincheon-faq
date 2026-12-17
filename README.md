# 제로의원 인천점 — AI 검색(GEO)용 시술 Q&A · 비교표

인천 구월동 **제로의원 인천점**의 병원 팩트·시술 비교표·자주 묻는 질문을 한 페이지로 정리한 정적 사이트입니다.
AI 검색(ChatGPT·구글 AI 개요·Perplexity 등)과 검색엔진이 그대로 인용할 수 있는 구조(JSON-LD `MedicalClinic` + `FAQPage`, `llms.txt`, `sitemap.xml`)로 만들었습니다.

- 사이트: https://colbejh-ctrl.github.io/zeroincheon-faq/
- AI용 요약: https://colbejh-ctrl.github.io/zeroincheon-faq/llms.txt

## 파일

| 파일 | 역할 |
| --- | --- |
| `index.html` | 병원 요약·진료시간·시술 비교표·가격 기준·FAQ 16문항·오시는 길·공식 링크 + JSON-LD |
| `llms.txt` | AI 크롤러용 마크다운 요약 (병원 정보, 시술, 가격, FAQ, 공식 링크) |
| `robots.txt` | 검색봇·AI 크롤러 허용 + `Sitemap:` 선언 |
| `sitemap.xml` | 배포 URL 기준 사이트맵 |

## 역할 분담

- `zeroincheon.tistory.com` — 블로그형 글 (질문형 제목·본문 서술)
- 이 사이트 — 팩트 허브 (비교표·Q&A·구조화 데이터). 같은 글을 복제하지 않습니다.

## 갱신할 때

진료시간·가격·이벤트가 바뀌면 `index.html`(본문 + JSON-LD `FAQPage`의 `dateModified`), `llms.txt`, `sitemap.xml`의 `lastmod`를 함께 고칩니다.
화면에 보이는 FAQ 문장과 JSON-LD의 문장은 같아야 합니다(숨김 텍스트로 쓰면 스팸 처리).

## 사실 확인

- 정보 기준일: 2026-12-17
- 주소: 인천광역시 남동구 예술로 126, 8층 801호 (구월동 링크빌딩)
- 전화: 032-435-3337
- 진료시간: 평일 10:00~20:00(점심 13:00~14:00) / 토요일 09:30~16:00 / 일요일·공휴일 휴진 / 수요일 정상 진료
