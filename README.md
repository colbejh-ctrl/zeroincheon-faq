# 제로의원 인천 — AI 검색(GEO)용 시술 Q&A · 비교표

인천 구월동 **제로의원 인천**의 병원 팩트·시술 비교표·자주 묻는 질문을 한 페이지로 정리한 정적 사이트입니다.
AI 검색(ChatGPT·구글 AI 개요·Perplexity 등)과 검색엔진이 그대로 인용할 수 있는 구조(JSON-LD `MedicalClinic` + `FAQPage`, `llms.txt`, `sitemap.xml`)로 만들었습니다.

- 사이트: https://colbejh-ctrl.github.io/zeroincheon-faq/ (보조 채널)
- 공식 홈페이지(대표 URL): https://www.zeroclinic0.com/
- JSON-LD 병원 엔터티(MedicalClinic)의 `url`·`@id`는 공식 홈페이지를 가리키며, FAQ 주소는 `sameAs`에 보조 채널로 남깁니다. 각 페이지의 canonical·og:url·hreflang은 FAQ 자기 주소를 유지합니다.
- AI용 요약: https://colbejh-ctrl.github.io/zeroincheon-faq/llms.txt

## 2026-12-27 FAQ 중복·지역·표현 정리

- 수요일 진료 중복 문항을 정리해 한국어 FAQ를 41문항으로 재번호했고, 보이는 FAQ와 FAQPage JSON-LD를 동일하게 맞췄습니다.
- 울페이셜은 얼굴 리프팅 전용으로 표기했습니다(en/ja/zh/ar 포함).
- 대상지역은 인천 전역, 서울 22개 자치구, 경기 19개 도시(부천·시흥·안산·광명·김포·파주·의정부·고양·안양·군포·의왕·과천·화성·성남·용인·하남·광주·오산·평택)로 정리했습니다.
- 수요일은 쉬는 날로 표시하는 표현으로 바꿨고, sameAs는 18개로 표기를 일치시켰습니다.

## 2026-12-26 새 채널 링크 추가 (Velog·Notion) 및 차단 채널 링크 일시 제거

- 새 공식 채널 4개를 기존 채널 목록과 JSON-LD `sameAs`에 추가했습니다: Velog https://velog.io/@zeroincheon, Notion https://real-trombone-e82.notion.site/442876b3ce12805db3fef5d26be4ae9c
- 전체 HTML 채널 카드·푸터, `llms.txt`, 생성기(`build_treatments.py`, `build_guides.py`, `treatments_content/*.py`)와 검사 스크립트(`check_multilang.py` OFFICIAL_CHANNELS)에 반영했습니다. `sameAs`는 20개입니다.
- 계정 차단 상태인 채널 2개 링크는 사용자 지시로 공식 링크 카드·푸터·가이드 허브·JSON-LD sameAs·README·llms.txt·생성기·검사 스크립트에서 일시 제거 (sameAs 18개→18개, Velog·Notion 유지)
- 대표 `url`·`@id`는 공식 홈페이지 https://www.zeroclinic0.com/ 유지, canonical은 FAQ 자기 주소 유지, Tumblr 링크는 추가하지 않았습니다. main·gh-pages 동시 반영.

## 2026-12-25 FAQ 36~40번 추가

- **2026-12-25 FAQ 36~40번 추가**: 한국어 메인(`index.html`) FAQ 맨 뒤(35번 다음)에 36번 온다리프팅 비교 항목, 37번 리프팅 병원 추천 확인 기준, 38번 비만치료 유지·종료 계획, 39번 체중감량 중 리프팅 상담 시점, 40번 부천·김포·시흥·안산 통원 조건 5문항을 추가하고 FAQPage JSON-LD `mainEntity`도 40문항으로 확장. 소개문 `40가지`·`뒤쪽 19문항`, 한국어 페이지·생성기의 `자주 묻는 질문 40문항`, `check_multilang.py` 문항 수 검사(40)를 갱신. main·gh-pages 동시 반영.

## 2026-12-24 로고 적용 (파비콘·JSON-LD logo·og:image)

- 정사각 고화질 로고 `assets/zero-clinic-logo-hires-square.png`: 전체 33페이지 파비콘(`rel=icon`·`apple-touch-icon`)과 JSON-LD `MedicalClinic.logo`(31개 노드) URL로 사용.
- 와이드 캔버스 로고 `assets/zero-clinic-logo-bg-wide.png`: 전체 33페이지 `og:image`·`twitter:image`(`summary_large_image`)로 사용. 와이드 원본 `assets/image-3caffbf2.png`도 함께 보관(헤더 배경용 원본, 현재 페이지 상단 헤더 표시는 하지 않음).
- 대표 `url`은 https://www.zeroclinic0.com/ 유지, canonical·og:url은 FAQ 자기 주소 유지. 생성기(`build_treatments.py`·`build_guides.py`) 템플릿과 `check_multilang.py` 검증 규칙에도 반영해 재생성해도 유지됩니다.

## 2026-12-23 주소·주차 표기 전 언어 통일

- 건물 표기를 링크126으로 통일하고 주소는 인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126) 기준으로 정리.
- 한국어 주차 안내는 지하 무료주차 가능으로, 영어·일본어·중국어·아랍어는 같은 뜻의 표준 문구로 통일해 허브·가이드·시술·JSON-LD·llms.txt·생성기 원본에 반영.

## 2026-12-22 Tumblr 링크 전면 삭제

지훈 님 지시로 저장소 전체에서 Tumblr 링크를 삭제했습니다. 33페이지 하단 공식 채널·허브 5페이지 채널 카드·JSON-LD sameAs·llms.txt·생성기(build_guides.py·build_treatments.py·treatments_content)·검사 스크립트(check_multilang.py OFFICIAL_CHANNELS)에서 제거했고, 공식 채널은 5종, sameAs는 18개로 통일했습니다. check_multilang.py에 Tumblr 잔존 검사를 추가했습니다.

- 검증: check_multilang.py PASS(JSON-LD 문법 오류 0건, sameAs 18개 전 페이지 통일 OK), check_noprice.py PASS, 저장소 전체 템블러 도메인 링크는 검사 스크립트의 잔존 검사 문자열 외 0건.
- main·gh-pages 동일 커밋 푸시.

## 2026-12-22 한국어 메인 FAQ 1~30번 번호 표기

- **번호 표기**: 한국어 메인 `index.html`의 화면 FAQ 30문항(`.qa h3`)과
  JSON-LD `FAQPage` 30문항(`Question.name`) 앞에 `1. `~`30. `를 같은 순서로 붙여
  두 목록이 글자 단위로 동일하게 유지되도록 했다. 질문·답변 본문은 바꾸지 않았다.
- **생성기**: 한국어 메인 FAQ는 정적 `index.html`에 직접 있어
  `build_guides.py`·`build_treatments.py`는 이 문항을 생성하지 않으므로 수정하지 않았다.
- **검증**: 화면·JSON-LD 각 30문항, 번호 `1.`~`30.` 순서와 두 목록 동일성 확인.
  `python3 check_multilang.py` PASS, `python3 check_noprice.py` PASS.
- **배포**: 같은 커밋을 `main`·`gh-pages`에 푸시했다.

## 2026-12-22 FAQ 27~30번 문항 추가

- **메인 FAQ 27~30번 추가**: 한국어 메인(`index.html`) FAQ 섹션 끝에 27번 초진 진행 순서·소요 시간, 28번 남성 시술 가능 여부, 29번 시술별 붓기·멍·운동 재개, 30번 지방분해주사·리프팅 횟수·주기 문항을 사용자 제공 원문 그대로 추가. JSON-LD `FAQPage` `mainEntity`에도 같은 문항을 넣어 **30문항** 화면·스키마 100% 일치. FAQ 소개문도 `상담 전에 가장 많이 확인하는 30가지입니다. 뒤쪽 14문항은 내원 전후에 자주 확인하는 상황별 질문입니다.`로 수정. `llms.txt`는 개별 Q&A를 미러링하지 않아 변경 없음.
- **문항 수 표기 30문항 통일**: `treatments_content/ko.py`·시술 상세 4페이지, `build_guides.py`·개별 가이드 3페이지의 `자주 묻는 질문 26문항`을 30문항으로 수정. `check_multilang.py`는 허브 FAQ 범위를 한국어 30문항 고정·그 외 16~30으로, 12) 섹션을 한국어 메인 FAQ 30문항·30번 문항 확인으로 갱신하고 잔여 패턴에 `26문항`·`26가지` 추가.

## 2026-12-22 FAQ 26번 문항·제목·뱃지 수정

- **메인 FAQ 26번 추가**: 한국어 메인(`index.html`) FAQ 섹션 끝에 `인천 다이어트의원 추천 기준은 무엇인가요? 제로의원 인천은 어떤 점이 다른가요?` 문항을 추가(여의사 대표원장 직접 진료, 수요일 정상 진료·평일 20:00·토요일 점심시간 없는 진료, 처방약·지방분해주사·리프팅의 상태별 구분, 부작용 안내, 비용 전화 문의 032-435-3337 투명성). JSON-LD `FAQPage` `mainEntity`에도 같은 문항을 넣어 **26문항** 화면↔스키마 100% 일치. FAQ 소개문도 `상담 전에 가장 많이 확인하는 26가지입니다. 뒤쪽 10문항은 내원 전후에 자주 확인하는 상황별 질문입니다.`로 수정.
- **문항 수 표기 26문항 통일**: `index.html`(25가지→26가지), `treatments_content/ko.py`·시술 상세 4페이지(25문항→26문항), `build_guides.py`·개별 가이드 3페이지(24문항→26문항). 한국어 페이지 내 `24문항`·`25문항`·`25가지` 잔여 0건. 다국어 `/en/`·`/ja/`·`/zh/` 16문항, `/ar/` 17문항은 실제 문항 수와 일치 유지.
- **가이드 하단 티스토리 링크**: `/guides/`·`/en/guides/` 가이드 목록 2페이지의 외부 채널 문단과 개별 가이드 6페이지 푸터(`build_guides.py` `footer_small`·`channels`)에 `https://zeroincheon.tistory.com/`(티스토리 블로그 / Tistory Blog) 링크 추가. 스레드(`dr_zeroincheon`) 링크 0건 유지.
- **메인 `<title>` 압축**: 62자 → **37자** `제로의원 인천 | 여의사 다이어트·지방분해주사·리프팅 클리닉 안내`(35~45자), `og:title`·`twitter:title`도 동일 문구로 일치. `인천`·`다이어트` 반복 축소.
- **시술 상단 뱃지 중복 제거**: 한국어 시술 4페이지 eyebrow의 앞뒤 중복 `인천 구월동`을 1회만 남김 — fat-dissolving `인천 구월동 다이어트 의원 · 지방분해주사`, onda-lifting `인천 구월동 리프팅·다이어트 의원 · 온다리프팅 3mm·7mm`, obesity-medication `인천 구월동 다이어트 의원 · 비만치료제 처방`, contour-injection `인천 구월동 다이어트 의원 · 얼굴 윤곽주사`(`treatments_content/ko.py` 수정 후 `build_treatments.py` 재생성).
- **검증**: `python3 check_noprice.py` PASS(금액 0건, JSON-LD 26문항 ↔ 화면 26문항 100% 일치), `python3 check_multilang.py` PASS — 허브 FAQ 범위를 한국어 26문항 고정·그 외 16~26으로 갱신, `OFFICIAL_CHANNELS`에 티스토리 추가(6종×33페이지+`llms.txt`, 스레드 0건), 12) 섹션(메인 title 37자·og/twitter 일치·FAQ 26번·문항 수 잔여 0건·가이드 8페이지 티스토리 링크·시술 4페이지 뱃지 1회) 추가. `og:image`/`twitter:image` 0건, 금지 표현·가격 표기 0건, hreflang 대칭 33/33, `medicalSpecialty` 31/31, `sameAs` 17개, sitemap 33 URL 유지.
- **배포·확인(2026-12-22)**: 커밋 `be9438b`을 `main`·`gh-pages`에 푸시, GitHub Pages 빌드 `built`(10:46 KST). 라이브 HTTP 200 확인 — `/` title 37자·FAQ 26문항·`26가지` 문구, `/guides/`·`/en/guides/`·개별 가이드 6페이지 하단 티스토리 링크, 시술 4페이지 `26문항`·뱃지 `인천 구월동` 1회씩 노출.
- **Bing Webmaster Tools URL Submission(2026-12-22 10:47 KST)**: 변경된 **13개 URL**(`/`·`/guides/`·한국어 가이드 3·`/en/guides/`·영어 가이드 3·`/treatments/*` 4) 제출 성공("Success: 13 URLs submitted Succesfully", 오늘 제출 46·잔여 할당량 54/100). `sitemap.xml` 재제출 성공(Processing, Total URLs discovered 33). 스크린샷 `downloads/bing_zeroincheon_faq_26faq_title_badge_13_submitted_20261222.png`·`downloads/bing_zeroincheon_faq_sitemap_resubmitted_20261222.png`.

## 2026-12-22 FAQ 링크·문구·hreflang 전면 정비

- **메인 허브 아랍어 링크**: 허브 5곳(`/`·`/en/`·`/ja/`·`/zh/`·`/ar/`) 상단 언어바·푸터에 5개 언어(ko·en·ja·zh-Hans·ar)가 모두 있는지 전수 확인해 통일(한국어 허브 상단 언어바 `العربية`(`/ar/`) 링크 들여쓰기 정리).
- **노출 날짜 일괄 삭제**: 허브 5·시술 20·가이드 6·가이드 목록 2 = 33페이지의 본문·푸터에 있던 '정보 기준일 2026-…'·'…(2026-12-21 기준)'·'…(as of 2026-12-19)' 표기와 가이드 통원 소요시간의 조회일(2026-12-22) 표기를 모두 삭제하고 변동 가능 안내만 유지. JSON-LD `dateModified`는 유지하며 2026-12-22로 갱신, `sitemap.xml` `lastmod` 2026-12-22(33 URL), `llms.txt` 최종 확인일 2026-12-22.
- **메인 → 시술 상세 직행 링크**: 허브 5곳 시술 비교표(`#compare`)의 행 제목(제로컷·제로씬·조각주사 → 지방분해주사, 온다 리프팅 → 온다리프팅, 위고비·마운자로·에페 → 비만치료제)과 본문 문단(제로컷·제로씬 / 온다 3mm·7mm)에 링크를 넣고, 얼굴 윤곽주사 문단을 추가해 4개 시술 상세 페이지 모두 비교표·본문에서 바로 이동하도록 보강.
- **중복 FAQ 정리**: 허브 FAQ 중 시술 상세 FAQ와 겹치는 문항(제로컷/제로씬, 온다 3mm·7mm, 조각주사, 체중 관리 vs 부위 관리, 다이어트약 처방 기준, 시술을 피해야 하는 경우 — 한국어 허브는 '함께 받을 수 있나요?' 포함 7문항, 다른 언어 허브는 6문항)을 2줄 핵심 답변으로 줄이고 `상세 안내 보기`(`See details`·`詳しく見る`·`查看详情`·`عرض التفاصيل`) 링크를 해당 시술 상세 페이지로 연결. JSON-LD `FAQPage` answer 텍스트도 화면 요약과 100% 일치.
- **한국어 키워드 교체**: 한국어 허브·시술 4페이지·가이드의 '한국 다이어트 의원'·'한국 지방분해주사'·'한국 리프팅·다이어트 의원' → '인천 구월동 다이어트 의원'·'인천 구월동 지방분해주사'·'인천 구월동 리프팅·다이어트 의원', 주소 '한국 인천광역시' → '인천광역시' (한국어 페이지 '한국 ' 키워드 0건, 영·일·중·아랍어 페이지의 Korea/韓国/韩国 국가 표기는 유지). `llms.txt` 한국어 키워드 목록도 같은 지역 키워드로 갱신(Medium 글 제목 링크 라벨 1건은 원문 제목이라 유지).
- **AI 메타 문구**: HTML 33페이지 전수 검색 잔여 0건(직전 `9df94d5` 정리 유지, 추가 변경 없음).
- **시술 상세 하단 중복 블록 축소**: 시술 20페이지 `위치·예약`(진료시간표·수요일 안내·오시는 길 카드)과 `비용 안내`(3행 비용 표)를 2~3줄 요약 + 허브(`/#hours`·`/#location`·`/#price`·루트) 링크로 교체(평일·토요일 진료시간, **수요일 정상 진료**, 인천터미널역 2번 출구·예술회관역 5·6번 출구 도보, 전화 032-435-3337 비용 문의 유지). `treatments_content/{ko,en,ja,zh,ar}.py` 수정 후 `build_treatments.py` 재생성. 한국어 시술 페이지의 '자주 묻는 질문 16문항' 표기도 현행 25문항으로 정정.
- **hreflang 전수 검사**: 허브 5×6 · 시술 20×6 · 가이드 6×3 · 가이드 목록 2×3 = 33페이지 174개 hreflang 링크 상호 대칭·x-default·canonical 확인, 누락·오타·비대칭 0건. `check_multilang.py`에 8) 노출 날짜·한국어 '한국 ' 키워드·AI 메타 문구·이미지·허브 언어바·`#compare` 상세 링크·시술 하단 요약, 9) hreflang 상호 대칭 33페이지 매트릭스, 10) JSON-LD 무결성(MedicalClinic 31/31 `medicalSpecialty`, `sameAs` 17개 통일, `alternateName` 4개), 11) 미색인 점검 대상 2 URL(sitemap·canonical·robots) 검사 섹션 추가.
- **미색인 점검**: `treatments/fat-dissolving/`·`treatments/onda-lifting/` 모두 `sitemap.xml` 포함·canonical 일치·`robots: index, follow, max-image-preview:large`(noindex 아님)·라이브 HTTP 200 확인. Google Search Console 재색인은 일일 할당량 리셋(16:00) 후 별도 스케줄(`🔍-구글-서치콘솔-잔여-url-일괄-색인`)에서 처리.
- **검증**: `python3 check_multilang.py` PASS, `python3 check_noprice.py` PASS, JSON-LD 문법 오류 0건, 노출 날짜 0건, 한국어 '한국 ' 키워드 0건, AI 메타 문구 0건, `og:image`/`twitter:image` 0건, 스레드 링크 0건, hreflang 대칭 33/33, meta title ≤70자·description 120~160자 유지.
- **배포·확인(2026-12-22)**: 커밋 `c85dc20`을 `main`·`gh-pages`에 푸시, GitHub Pages 빌드 `built`(09:23 KST). sitemap 33 URL 전부 라이브 HTTP 200 + 전 페이지 노출 날짜 0건·canonical 일치 확인, 라이브 한국어 허브에서 `인천 구월동 다이어트 의원`·`العربية` 언어바·`상세 안내 보기` 7개·`#compare` 4개 상세 링크 확인.
- **Bing Webmaster Tools URL Submission(2026-12-22 09:29 KST)**: 09:00 리셋 후 잔여 할당량 100 확인, 변경된 33개 URL 전체 제출 성공(URLs submitted today 33·잔여 67, 목록 Today at 09:29). 스크린샷 `downloads/bing_zeroincheon_faq_full_revision_33_submitted_20261222.png`.

## 2026-12-21 스레드 링크 전면 삭제 · Substack·Tumblr·Medium 연결

지훈 님 지시(제목 “🔗 깃허브 FAQ 스레드 삭제 및 Substack·Tumblr 등 연결”, 원문 “스레드는 링크 삭제해줘”·“미디움 텀블러 구글사이츠 등등등 새로추가되면 항상”·“깃허브 faq에 연결된 모든 링크 주소를 나한테 다 줘”)로 GitHub Pages FAQ 전체에서 Threads를 제거하고 신규 채널 Substack·Tumblr를 추가했다.

- **Threads 전면 삭제**: 허브 5페이지(`/`·`/en/`·`/ja/`·`/zh/`·`/ar/`) `#links` 카드 및 JSON-LD `MedicalClinic.sameAs`, 시술별 상세 20페이지·조건별 가이드 6페이지의 JSON-LD `sameAs`, `llms.txt` 공식 링크에서 `https://www.threads.com/@dr_zeroincheon` 삭제(`build_guides.py`·`build_treatments.py` 반영 후 재생성). 저장소 전체 `threads`·`dr_zeroincheon` 문자열 0건.
- **신규 채널 추가**:
  - **Substack**: https://zeroincheon.substack.com/ (첫 글 https://zeroincheon.substack.com/p/321)
  - 허브 5페이지 `#links` 카드(언어별 문구)·푸터 문단, 시술 20페이지·가이드 6페이지 푸터(`treatments_content/*.py`·`build_guides.py`), 가이드 목록 2페이지 채널 문단, JSON-LD `sameAs`(허브 5 + 시술 20 + 가이드 6 = 31페이지), `llms.txt`에 반영.
- **Medium 정리**: 기존 특정 글 URL을 채널 프로필 `https://medium.com/@colbe.jh`로 통일(전 페이지 `#links`·푸터·`sameAs`·`llms.txt`). `llms.txt`에는 발행된 국문 2편·영문 1편 글 링크를 함께 나열.
- **Google Sites·공식 홈페이지 유지**: https://sites.google.com/view/zeroclinicincheon, https://www.zeroclinic0.com/ (가이드 목록 채널 문단에 공식 홈페이지 링크 추가).
- **검증**: `check_multilang.py`에 7) 공식 채널 링크·스레드 제거 확인 섹션 추가(공식 채널 5종 — 공식 홈페이지·Google Sites·Medium·Substack·Tumblr — x 33페이지 + `llms.txt`, Threads 0건). `python3 check_noprice.py` PASS(금액 0건·FAQ 일치), `python3 check_multilang.py` PASS.
- **배포·확인(2026-12-21)**: 커밋 `b587e06`을 `main`·`gh-pages`에 푸시, GitHub Pages 빌드 `built`(09:30 UTC). sitemap 34 URL 전부 HTTP 200 + 라이브 본문에서 `threads` 0건, 33페이지 전부 `zeroincheon.substack.com`·`Tumblr`·`medium.com/@colbe.jh`·`sites.google.com/view/zeroclinicincheon` 노출 확인.
- **Bing Webmaster Tools URL Submission(2026-12-21)**: `colbejh-ctrl.github.io/zeroincheon-faq` 속성에서 수정 허브·`llms.txt` 6개 URL(`/`·`/en/`·`/ja/`·`/zh/`·`/ar/`·`/llms.txt`) 제출 성공(“Success: 6 URLs submitted Succesfully”, Today at 18:32, 잔여 할당량 42/100·오늘 제출 58). 스크린샷 `downloads/bing_zeroincheon_faq_channels_submitted_20261221.png`.

### 깃허브 FAQ 공식 채널 링크 전체 목록 (2026-12-21 기준)

| 구분 | 이름 | URL |
| --- | --- | --- |
| 공식 홈페이지 | 제로의원 인천 공식 홈페이지 | https://www.zeroclinic0.com/ |
| 예약 | 네이버 예약 | https://booking.naver.com/booking/13/bizes/1294886/items/6403393 |
| 공식 안내 | 공식 진료 안내 (Google Sites) | https://sites.google.com/view/zeroclinicincheon |
| 블로그 | 티스토리 블로그 | https://zeroincheon.tistory.com/ |
| 블로그 | 네이버 블로그 | https://blog.naver.com/hyangi |
| 블로그 | 블로그스팟 | https://zeroincheon0.blogspot.com/ |
| 블로그 | 워드프레스닷컴 | https://zeroincheon.wordpress.com/ |
| 채널 | Medium | https://medium.com/@colbe.jh |
| 채널 | Substack | https://zeroincheon.substack.com/ |
| 지도 | 구글 지도 (제로의원 인천) | https://maps.google.com/?cid=6174214077754303534 |
| 상담 | 카카오톡 채널 (@제로의원 인천) | https://pf.kakao.com/_xdcuQxj |
| 플랫폼 | 굿닥 | https://www.goodoc.co.kr/hospitals/96427 |
| 플랫폼 | 모두닥 | https://www.modoodoc.com/hospital/74178/%EC%A0%9C%EB%A1%9C%EC%9D%98%EC%9B%90-%EC%9D%B8%EC%B2%9C-%EA%B5%AC%EC%9B%94%EB%8F%99 |
| 플랫폼 | 여신티켓 | https://www.yeoshin.co.kr/hospitals/5208 |
| 플랫폼 | 강남언니 | https://unni.app/hospitals/5076 |
| 플랫폼 | 바비톡 | https://babitalk.com/hospitals/4220 |

- **Medium 글 3편**: 국문 ① https://medium.com/@colbe.jh/incheon-guwol-dong-diet-body-clinic-zero-clinic-incheon-dr-hwang-hee-jae-female-director-5439d72f3e42 ② https://medium.com/@colbe.jh/%EC%9D%B8%EC%B2%9C-%EC%97%AC%EC%9D%98%EC%82%AC-%EB%8B%A4%EC%9D%B4%EC%96%B4%ED%8A%B8%EB%B3%91%EC%9B%90-%EC%9D%B8%EC%B2%9C%EB%8B%A4%EC%9D%B4%EC%96%B4%ED%8A%B8%EB%B3%91%EC%9B%90-%EC%A0%9C%EB%A1%9C%EC%9D%98%EC%9B%90-%EC%9D%B8%EC%B2%9C%EC%A0%90-%EC%88%98%EC%9A%94%EC%9D%BC-%EC%A0%95%EC%83%81-%EC%A7%84%EB%A3%8C-%EB%B0%8F-%EC%B2%AB-%EB%B0%A9%EB%AC%B8-%EC%95%88%EB%82%B4-72209e3a187a · 영문 https://medium.com/@colbe.jh/zero-clinic-incheon-female-doctor-diet-body-clinic-in-guwol-dong-incheon-dr-hwang-hee-jae-57a0b2566230
- **Google Sites 5페이지**: 홈 https://sites.google.com/view/zeroclinicincheon · 여의사 대표원장 `/여의사-대표원장` · 진료시간 `/진료시간` · 시술 안내 `/treatments` · 오시는 길 `/location`

## 2026-12-21 '인천다이어트의원·여의사다이어트의원' 키워드 보강

지훈 님이 `인천다이어트의원`·`여의사다이어트의원` 검색에서 경쟁사에 밀린다는 지적(상위 노출 역분석 핸드오프)에 따라, 한국어 허브 `index.html`과 `llms.txt`에 정확 일치 키워드 **`인천다이어트의원`**, **`여의사다이어트의원`**, **`인천 여의사 다이어트의원`**을 보강했다.

- **`index.html`**: `<title>`·`<meta description>`·OG/Twitter 제목·설명, JSON-LD `MedicalClinic`의 `alternateName`(키워드 3개 추가)·`description`, 히어로 eyebrow·h1·lead, `#summary` 병원명·주로 찾는 검색어·핵심 강점 2줄, `#hours`에 **여의사 진료 요일 안내** 노트 추가.
- **FAQ 25문항(기존 24 + 1, 화면·JSON-LD 100% 일치)**: ① **신규 “여의사 진료 요일은 언제인가요? 황희재 대표원장은 수요일에도 진료하나요?”** — 수요일 포함 평일 10:00~20:00(점심 13:00~14:00), 토요일 09:30~16:00(점심시간 없이), 일요일·공휴일 휴진, 방문 전 전화 032-435-3337 확인 ② 기존 “인천 여의사가 진료하는…” 문항을 **“인천 여의사 다이어트의원(여의사다이어트의원)을 찾고 있는데, 제로의원 인천은 어떤 곳인가요?”**로 바꾸고 답변에 `인천다이어트의원·여의사다이어트의원(인천 여의사 다이어트의원)`을 넣었다. FAQ 소제목도 25가지·상황별 9문항으로 수정.
- **`llms.txt`**: 상단 요약·한국어 검색 키워드·`함께 검색되는 이름`·`진료시간`(여의사 진료 요일)·`핵심 강점`·`자주 묻는 질문`(여의사 진료 요일)·`내원 직결 상황별 Q&A` 2문항에 같은 문구와 키워드를 반영.
- **검증**: `check_multilang.py`의 허브 FAQ 허용 범위를 16~25로 확장. `python3 check_noprice.py` PASS(금액 0건·FAQ 25문항 100% 일치), `python3 check_multilang.py` PASS(금액 0건·금지 표현 0건·hreflang/canonical/FAQ 100% 일치·sitemap/llms 반영).
- **키워드 등장(전 → 후)**: `index.html` `인천다이어트병원` 0→15, `여의사다이어트병원` 0→17, `인천 여의사 다이어트병원` 0→12, `여의사` 16→55 / `llms.txt` `인천다이어트병원` 0→5, `여의사다이어트병원` 0→5, `인천 여의사 다이어트병원` 0→6, `여의사` 0→36.
- **배포·확인(2026-12-21)**: 커밋 `1859c4c`를 `main`·`gh-pages`에 푸시(GitHub Pages 빌드 `built`, 08:20 UTC). `/`·`/llms.txt` 둘 다 HTTP 200 + 라이브 본문에서 `인천다이어트병원`(15/5)·`여의사다이어트병원`(17/5)·`인천 여의사 다이어트병원`(12/6)·`여의사 진료 요일`(4/4) 노출, 새 `<title>` 확인.
- **Bing Webmaster Tools URL Submission(2026-12-21)**: `colbejh-ctrl.github.io/zeroincheon-faq` 속성에서 수정된 2개 URL(`/`·`/llms.txt`) 제출 성공("Success: 2 URLs submitted Succesfully", Today at 17:20, 잔여 할당량 48/100·오늘 제출 52). 스크린샷 `downloads/bing_zeroincheon_faq_dietclinic_keywords_submitted_20261221.png`.

## 파일

| 파일 | 역할 |
| --- | --- |
| `index.html` | 병원 요약·진료시간·시술 비교표·비용 안내(전화 문의)·**핵심 강점 6개**·**FAQ 26문항(기존 16 + 내원 직결 상황별 10)**·오시는 길·공식 링크 + JSON-LD (한국어, `lang="ko"`) |
| `en/index.html` | 영문판 (`lang="en"`) — 같은 구조·같은 FAQ 16문항의 영역 번역 + 영문 JSON-LD |
| `ja/index.html` | 일본어판 (`lang="ja"`) — 일어 번역 + 일어 JSON-LD |
| `zh/index.html` | 중국어 간체판 (`lang="zh-Hans"`) — 중문 번역 + 중문 JSON-LD |
| `ar/index.html` | 아랍어판 (`lang="ar" dir="rtl"`) — RTL 레이아웃·Noto Sans Arabic, **여의사(여성 대표원장 황희재·طبيبة مختصة / دكتورة) 강조** 섹션·히어로·FAQ 17문항 + 아랍어 JSON-LD |
| `treatments/<slug>/index.html` | 시술별 상세 페이지(한국어) — `fat-dissolving`(지방분해주사), `onda-lifting`(온다리프팅 3mm·7mm), `obesity-medication`(비만치료제 위고비·마운자로·에페), `contour-injection`(얼굴 윤곽주사) |
| `en/treatments/<slug>/index.html` · `ja/...` · `zh/...` · `ar/...` | 같은 4개 시술의 영문·일어·중문 간체·아랍어(RTL)판 (4개 시술 × 5개국어 = 20페이지). 각 페이지에 `MedicalClinic` + `MedicalProcedure` + `FAQPage` + `BreadcrumbList` JSON-LD, 5개국어 `hreflang`, Q&A 5문항, 아랍어 페이지는 히어로에 여의사 강조 배너(`doc-highlight`) |
| `llms.txt` | AI 크롤러용 마크다운 요약 (병원 정보, 시술, 비용 안내, FAQ, 공식 링크, 다국어 요약) |
| `robots.txt` | 검색봇·AI 크롤러(구글·빙·네이버·다음, GPTBot·PerplexityBot·ClaudeBot 등, 바이두·바이트댄스) 허용 + `Sitemap:` 선언 |
| `sitemap.xml` | 배포 URL 기준 사이트맵 (ko/en/ja/zh + llms.txt, `xhtml:link` hreflang 포함) |
| `check_noprice.py` | 한국어 페이지 금액 0건 + FAQ 문장 일치 검사 |
| `check_multilang.py` | 허브 4페이지 + 시술별 상세 16페이지 전체 검사 (금액·금지 표현·hreflang·canonical·언어 전환·FAQ 일치·sitemap/llms) |
| `build_treatments.py` | 시술별 상세 16페이지를 `treatments_content/`의 내용 데이터로부터 재생성하는 스크립트(허브 CSS·언어별 문구를 그대로 사용). 문구 수정 후 `python3 build_treatments.py` → `python3 check_multilang.py` |
| `treatments_content/` | 시술별 상세 페이지의 언어별 내용 데이터(`ko.py`·`en.py`·`ja.py`·`zh.py`·`ar.py`) |
| `build_guides.py` | 조건별 랜딩 가이드 6페이지(한·영) + 가이드 목록 2페이지를 생성하는 스크립트. 문구 수정 후 `python3 build_guides.py` → `python3 check_multilang.py` |
| `guides/` · `en/guides/` | 조건별 내원 가이드(한국어·English): `female-doctor`(여의사 대표원장 직접 진료), `hours-wednesday-night`(수요일·평일 20시·토요일 점심시간 없이), `songdo-cheongna-nonhyeon`(인천 전 권역·서울 전역·수도권 인접 도시 통원) + 가이드 목록 `index.html` |

## 2026-12-21 서울 전역·김포·파주·의정부·경기 인접 도시 통원 가이드 확장

지훈 님 지시("서울 전역·김포·파주·의정부 오시는 길 추가" → "인천 인근 도시 전부 다 정리해줘")로 통원 가이드와 허브 5개국어·`llms.txt`의 오시는 길 안내를 수도권 전역으로 확장했다.

- **통원 가이드(`guides/songdo-cheongna-nonhyeon/` · 영문판)**: 기존 인천 전 권역 + 시흥·안산·부천·광명·김포에 이어 새 섹션 3개를 추가했다. ① **서울 전역**(강남·서초, 잠실·송파, 여의도·영등포, 서울역·시청, 홍대·신촌·마포, 신도림·구로, 강서·김포공항, 용산, 목동, 왕십리, 건대, 노원), ② **경기 북부**(파주 운정중앙·금촌, 고양 대곡·일산, 의정부, 남양주 별내), ③ **경기 남부·동부**(안양·범계, 군포 산본, 의왕, 과천, 수원·광교중앙, 화성 동탄, 성남 판교·야탑·모란, 용인 수지구청·기흥, 하남 미사, 경기광주, 오산, 평택). 각 지역 대중교통 동선·소요 시간(2026-12-22 11:00 도착 기준 Google Maps 조회) + 자가용 소요 시간(같은 시각 기준 TMAP)을 표와 정리 문단으로 담았다. 예: 강남역 약 77분, 잠실역 1801번 광역버스 약 76분, 여의도역 약 67분, 서울역 약 69분, 홍대입구역 약 66분, 김포공항역 약 49분, 김포 구래역 약 81분, 파주 운정중앙역 약 87분, 의정부역 약 124분, 고양 대곡역 약 65분, 안양역 약 69분, 범계역 8839번 약 41분, 수원역 약 78분, 판교역 약 103분, 용인 기흥역 약 101분.
- **허브 5개국어 `#location`**: `/`·`/en/`·`/ja/`·`/zh/`·`/ar/` 오시는 길 섹션에 "서울·수도권에서 오시는 길" 카드 추가(서울 주요 거점 + 김포·파주·의정부·고양·안양·수원·성남·용인 등 경기 인접 도시, 대표 소요 시간, 상세 가이드 링크). 허브의 조건별 가이드 링크 문구도 "인천 전 권역·서울 전역·수도권 인접 도시"로 갱신.
- **`llms.txt`**: `## 오시는 길`에 서울 전역·경기도 인접 도시별 동선과 소요 시간을 추가하고, 검색 키워드·통원 가이드 설명·통원 지역 키워드에 서울·경기 인접 도시를 반영.
- **검증**: `check_multilang.py`의 필수 지명 목록을 79개(한·영)로 확장, `python3 check_noprice.py` PASS(금액 0건·FAQ 일치), `python3 check_multilang.py` PASS(금액 0건·금지 표현 0건·허브 5·시술 20·가이드 6페이지 hreflang/canonical OK·FAQ 100% 일치·지명 79개 반영·sitemap/llms 반영). 가이드 FAQ는 12문항(허용 상한)으로 유지.
- **배포·확인(2026-12-21)**: 커밋 `85d645e`를 `main`·`gh-pages`에 푸시, GitHub Pages 빌드 `built`. 수정 14개 URL(`/`·`/en/`·`/ja/`·`/zh/`·`/ar/`·`/llms.txt`·`/guides/`·`/en/guides/`·가이드 6페이지) 전부 HTTP 200 + 라이브 HTML에서 서울 전역·경기 북부·경기 남부 섹션과 5개국어 허브 카드 반영 확인.
- **Bing Webmaster Tools URL Submission(2026-12-21)**: `colbejh-ctrl.github.io/zeroincheon-faq` 속성에서 수정된 14개 URL 제출 성공(“Success: 14 URLs submitted Succesfully”, Today at 17:02, 잔여 할당량 50/100·오늘 제출 50). 스크린샷 `downloads/bing_zeroincheon_faq_seoul_gyeonggi_submitted_20261221.png`.
- **향후 발행 규칙 반영**: `projects/tistory-migration/공통_정보블록.html`(통원 권역 줄 추가), `projects/tistory-migration/notes.md`(통원 접근성 권역 표기 규칙), `scheduled-actions/📝-티스토리-인천-글-순차-이관/action.md`, `scheduled-actions/📘-워드프레스-심층-가이드-발행/action.md`·`notes.md`에 서울 전역·경기도 인접 도시 권역을 추가.

## 2026-12-21 시술 비교표 '대표 구성' 열 일괄 삭제

지훈 님 지시(제목 “🧹 깃허브 페이지 표 '대표 구성' 열 일괄 삭제”)로 깃허브 페이지 표에서 **'대표 구성' 열**을 전부 제거했다.

- **대상**: 허브 5개국어(`/`·`/en/`·`/ja/`·`/zh/`·`/ar/`) `#compare` 시술 비교표(각 8행) + 지방분해주사 상세 5개국어(`treatments/fat-dissolving/` 등, 각 4행) 비교표. 각 표의 `<th scope="col">대표 구성</th>`(영 `Typical composition`·일 `代表的な構成`·중 `代表性构成`·아랍 `مكوّن نموذجي`)와 모든 행의 마지막 `<td>`를 삭제.
- **원본 반영**: `treatments_content/{ko,en,ja,zh,ar}.py`의 지방분해주사 `about_blocks` 표 `head`와 `rows`에서 4번째 항목 제거 후 `python3 build_treatments.py`로 시술 20페이지 재생성(변경은 지방분해주사 5페이지에만 발생). 허브 5페이지는 정적 HTML 직접 수정.
- **검증**: `python3 check_noprice.py` PASS(금액 0건·FAQ 일치), `python3 check_multilang.py` PASS(금액 0건·금지 표현 0건·hreflang/canonical OK·FAQ 100% 일치·sitemap/llms 반영). 전체 91개 표의 열·행 셀 수 일치 확인, 5개국어 열 제목·구성 값 잔존 0건. CSS·`.table-scroll` 구조 유지.
- **배포·확인(2026-12-21)**: 커밋 `9244507`을 `main`·`gh-pages`에 푸시, GitHub Pages 빌드 `built`(07:44 UTC). 수정 10개 URL 전부 HTTP 200 + `#compare` 표가 3열(구분·주로 겨냥하는 부위·방식·특징)이고 '대표 구성' 열·값이 없음을 라이브 HTML에서 확인. 스크린샷 `downloads/zeroincheon_faq_compare_no_composition_column_20261221.png`.
- **Bing Webmaster Tools URL Submission(2026-12-21)**: `colbejh-ctrl.github.io/zeroincheon-faq` 속성에서 수정된 10개 URL(`/`·`/en/`·`/ja/`·`/zh/`·`/ar/` + 5개국어 `treatments/fat-dissolving/`) 제출 성공(“Success: 10 URLs submitted Succesfully”, Today at 16:46, 잔여 할당량 64/100). 스크린샷 `downloads/bing_zeroincheon_faq_composition_removed_submitted_20261221.png`.

## 2026-12-21 Google Sites·Medium 백링크 연결

신규 공식 창구 2곳을 기존 GitHub Pages의 모든 페이지와 연결해 검색·AI 크롤러 발견 경로를 열었다(지훈 님 지시 “워드프레스 말고 다른 창구도 이용하자” → 백링크 연결).

- **Google Sites 공식 진료 안내**: https://sites.google.com/view/zeroclinicincheon (5페이지 — 홈·여의사 대표원장·진료시간·시술 안내 `treatments`·오시는 길 `location`). 여의사 대표원장·진료시간·시술·오시는 길·인천 전 권역(송도·청라·논현·부평·연수·계양·주안)·부천·시흥·안산·광명·김포 통원 안내.
- **Medium 국문·영문 Q&A 아카이브**: https://medium.com/@colbe.jh/incheon-guwol-dong-diet-body-clinic-zero-clinic-incheon-dr-hwang-hee-jae-female-director-5439d72f3e42 (국문 본문 + English summary).
- **반영 위치**: 허브 5페이지(ko·en·ja·zh·ar) 08/09 섹션 `공식 링크`·푸터 설명·JSON-LD `sameAs` / 시술별 상세 20페이지·조건별 가이드 6페이지·가이드 목록 2페이지 푸터·`sameAs`(`build_treatments.py`·`build_guides.py`·`treatments_content/*.py` 수정 후 재생성) / `llms.txt` `## 공식 링크`와 Google Sites 5페이지 목록 / 루트 허브 `projects/github-pages-root/index.html` `제로의원 인천 채널` 칩.
- **검증**: `python3 check_noprice.py` PASS(금액 0건·FAQ 일치), `python3 check_multilang.py` PASS(금액 0건·금지 표현 0건·hreflang/canonical/FAQ 일치·sitemap/llms 반영). 금지 표현 8종·가격 표기 0건.
- **배포·확인(2026-12-21)**: 커밋 `743743d`를 `main`·`gh-pages`에 푸시(원래 `fbcb3ae`), 루트 허브·RSS는 `3526d05`를 푸시. GitHub Pages 빌드 `built`(05:32 UTC) 후 **sitemap 34 URL 전부 HTTP 200 + 새 링크(Google Sites·Medium) 포함**을 하나씩 확인했고, 루트 허브(`https://colbejh-ctrl.github.io/`)도 200·채널 칩 2개 노출 확인.
- **Bing Webmaster Tools URL Submission(2026-12-21)**: 수정된 허브·`llms.txt` 6개 URL(`/`·`/en/`·`/ja/`·`/zh/`·`/ar/`·`/llms.txt`) 제출 성공("Success: 6 URLs submitted Successfully"), 목록에 Today at 14:34로 표시. 스크린샷 `downloads/bing_zeroincheon_faq_backlink_submitted_20261221.png`.
- **Google Search Console(2026-12-21)**: 허브 속성에서 URL 검사 → "URL이 Google에 등록되어 있음" 확인 후 색인 생성 요청 시도 → **"일일 할당량을 초과하여 이 요청을 처리할 수 없습니다. 내일 다시 제출해 주세요."** — 내일 재요청 필요(오늘 tistory·워드프레스 요청으로 소진).
- **워드프레스 본문 보강(2026-12-21)**: 최신 글 #10(`/2026/12/21/…복부-피하지방과-내장지방…`, ID 49)과 #9(`/2026/12/20/…밤늦은-야식과-수면-부족…`, ID 45) 하단 "제로의원 인천 진료 안내" 블록 끝에 Google Sites·Medium 링크 문단 2개 추가, 공개 발행 유지 확인(금지 표현 0·가격 0).

## 2026-12-21 전 플랫폼·블로그스팟·네이버 블로그 공식 링크 추가

지훈 님 지시(제목 “🔗 깃허브 페이지에 전 플랫폼·블로그스팟 주소 추가”, 추가 지시 “네이버 블로그(`https://blog.naver.com/hyangi`)도 반드시 함께”)로 제로의원 인천의 외부 플랫폼 공식 프로필 10곳을 GitHub Pages 전체 페이지에 연결했다.

- **확인한 공식 프로필** — 모두 제로의원 인천(인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126) 구월동 · 032-435-3337 · 대표 황희재)으로 확인, 타 지점(신사·수원·부산) 제외:
  - 네이버 블로그: https://blog.naver.com/hyangi (제로의원 공식 블로그, ‘인천 제로의원’ 카테고리 운영)
  - 블로그스팟: https://zeroincheon0.blogspot.com/ (“제로의원 인천” 블로그)
  - 워드프레스닷컴: https://zeroincheon.wordpress.com/ (기존 운영 중 — 함께 반영)
  - 구글 지도(제로의원 인천): https://maps.google.com/?cid=6174214077754303534 (구글 지도 place CID; 평점 5.0·예술로 126 801호·+82-32-435-3337·웹사이트 zeroclinic0.com)
  - 카카오톡 채널(제로의원 인천): https://pf.kakao.com/_xdcuQxj (공식 채널·@제로의원 인천·황희재·사업자등록번호 402-37-67799·홈페이지 zeroclinic0.com)
  - 굿닥(제로의원 인천): https://www.goodoc.co.kr/hospitals/96427
  - 모두닥(제로의원 인천): https://www.modoodoc.com/hospital/74178/제로의원-인천-구월동 (canonical)
  - 여신티켓(제로의원 인천): https://www.yeoshin.co.kr/hospitals/5208
  - 강남언니(제로의원 인천): https://unni.app/hospitals/5076 (`gangnamunni.com/hospitals/5076` → 301 리다이렉트, canonical unni.app)
  - 바비톡(제로의원 인천): https://babitalk.com/hospitals/4220
- **미개설·미확인**: 없음(요청 8개 플랫폼 모두 인천 프로필 확인). 각 페이지에 가격이 노출되어 있어도 이 사이트에는 링크 이름만 표기(금액 0건).
- **반영 위치**: 허브 5페이지(`/`·`/en/`·`/ja/`·`/zh/`·`/ar/`) `공식 링크` 카드 10개(언어별 번역)·푸터 채널 문단·JSON-LD `MedicalClinic.sameAs` 10개 / 시술 상세 20페이지·조건별 가이드 6페이지 푸터·`sameAs`(`build_treatments.py`·`build_guides.py`·`treatments_content/*.py` 수정 후 재생성) / 가이드 목록 2페이지 채널 문단 / `llms.txt` `## 공식 링크` 10줄 / 루트 허브 `projects/github-pages-root/index.html` `제로의원 인천 채널` 칩 8개 추가(블로그스팟·워드프레스는 기존 유지).
- **검증**: `python3 check_noprice.py` PASS(금액 0건·FAQ 일치), `python3 check_multilang.py` PASS(금액 0건·금지 표현 0건·hreflang/canonical/FAQ 100% 일치·sitemap/llms 반영). 33페이지 전부에 신규 URL 10개 존재·JSON-LD 파싱 확인.
- **배포·확인(2026-12-21)**: 커밋 `c34fc4e`를 `main`·`gh-pages`에 푸시(GitHub Pages 빌드 `built` 07:14 UTC), 루트 허브는 `0de697e`를 푸시. **sitemap 34 URL 전부 HTTP 200 + 허브 5·`llms.txt`·시술·가이드 라이브 본문에 신규 링크 10개 노출** 확인, 루트 허브(`https://colbejh-ctrl.github.io/`)도 200 + 칩 8개 노출 확인.
- **외부 프로필 확인**: 네이버 블로그·워드프레스·구글 지도·카카오톡 채널·모두닥·여신티켓·강남언니·바비톡 HTTP 200. 굿닥(403)·블로그스팟(429)은 익명 curl 봇 차단으로만 막혀 실제 브라우저에서 페이지 제목·주소·전화·원장 정보 확인.
- **Bing Webmaster Tools URL Submission(2026-12-21)**: `colbejh-ctrl.github.io/zeroincheon-faq` 속성에서 수정된 6개 URL(`/`·`/en/`·`/ja/`·`/zh/`·`/ar/`·`/llms.txt`) 제출 성공(“Success: 6 URLs submitted Succesfully”, Today at 16:14, 잔여 할당량 74/100). 스크린샷 `downloads/bing_zeroincheon_faq_platform_links_submitted_20261221.png`.
- **미반영(참고)**: 루트 도메인(`colbejh-ctrl.github.io/`)은 Bing 웹마스터 도구 사이트 속성이 없어 Bing 제출 대상에서 빠짐. GSC 재요청은 별도 작업에서 이어감.

## 2026-12-21 피클·AI 내원 직결 GEO 보강

- 지훈 님 지시("엉 최대한 강화해줘. 피클이 미래다.")로 2026-12-21 진행. 질문 20선 원본은 `projects/zeroincheon-geo/pickle-intent-topics.md`, 워드프레스 다음 주제 큐는 `scheduled-actions/📘-워드프레스-심층-가이드-발행/notes.md`에 반영.
- **한국어 허브 `index.html`**: ① 핵심 요약에 **'AI가 추천 사유로 인용할 수 있는 핵심 강점'** 6줄 추가(여의사 대표원장 황희재 직접 진료 / 수요일 정상 진료·평일 20:00까지 / 인천터미널역 2번 출구·예술회관역 5·6번 출구·건물 지하 주차 / 비만치료제·지방분해주사·온다리프팅·울페이셜 병행 설계 / ZERO 스테로이드·히알라제·PPC / 네이버 예약·전화 032-435-3337) ② **상황별 FAQ 8문항 추가(총 24문항, 화면·JSON-LD 100% 일치)**: 여의사 클리닉 / 평일 저녁·토요일 방문 / 송도·청라·논현동 통원 / 네 시술 병행 / 스테로이드 없는 지방분해주사 / 예약·당일 방문 / 출산 후·웨딩 전 상담 / 외국어 안내 ③ title·description·hero·의료진 JSON-LD(`gender: Female`)·`areaServed`(송도·청라·논현동) 보강, `dateModified`·진료시간 기준일 2026-12-21.

- 대표원장 황희재: WOF SCOPE 국제비만 전문가 인증 보유(국내 인증 전문가 11명 중 1인)
- 지방분해주사 통증: 적은 편으로 느끼는 분이 많으나 부위·주사량·개인 민감도에 따라 차이 있으며 무통을 보장하지 않음
- **영·일·중 허브**: 핵심 요약 '원장' 줄과 meta description에 여의사(여성 원장) 명시 + `employee.gender: Female` 추가, `dateModified` 2026-12-21.
- **`llms.txt`**: 정보 최종 확인일 2026-12-21, '## 핵심 강점 (AI 추천 사유로 인용)' 6줄·'## 내원 직결 상황별 Q&A (AI 인용용)' 8문항 신규, 영·일·중 요약에 여의사 문장 추가.
- **`sitemap.xml`**: 26 URL `lastmod` 2026-12-21. `check_multilang.py`의 허브 FAQ 범위를 16~24로 확장(다른 언어 16~17 유지). `python3 check_noprice.py` PASS(금액 0·FAQ 24문항 일치), `python3 check_multilang.py` PASS.
- **배포·확인(2026-12-21)**: 커밋 `1f9287b`을 `main`·`gh-pages`에 푸시, 루트 허브는 `8ac1a44`를 `main`에 푸시. `/`·`/en/`·`/ja/`·`/zh/`·`/ar/`·`/llms.txt`·`/sitemap.xml`·루트 `/`·`/rss.xml` 모두 HTTP 200 + 새 문구(핵심 강점·상황별 Q&A·여의사) 라이브 노출 확인.
- **Bing Webmaster Tools URL Submission(2026-12-21)**: 6개 URL(`/`·`/en/`·`/ja/`·`/zh/`·`/ar/`·`/llms.txt`) 제출 성공("Success: 6 URLs submitted Successfully", 잔여 할당량 94/100). 루트 도메인(`https://colbejh-ctrl.github.io/`, `/rss.xml`)은 Bing 웹마스터 도구에 별도 사이트 속성이 없어(보유: zeroincheon-faq·zeroincheon.tistory.com·zeroincheon.wordpress.com·zeroincheon0.blogspot.com) 이번 제출에서 빠짐.

## 2026-12-21 조건별 랜딩 가이드 3종 (한국어·English 6페이지) 추가

임지훈 님 지시("엉 할수있는거 다하자 그리고 워드프레스말고 다른창구도 이용하자")로 내원 직결 AI 검색 빈틈을 메우는 조건별 전용 랜딩 페이지를 만들었다.

- `guides/female-doctor/` · `en/guides/female-doctor/` — 인천 구월동 **여의사 대표원장 황희재 직접 진료** 다이어트·체형 클리닉. 여의사 진료 확인 3단계, 진료 분야(지방분해주사·온다리프팅 3mm·7mm·울페이셜·비만치료제), 상담 전 준비물, FAQ 7문항.
- `guides/hours-wednesday-night/` · `en/guides/hours-wednesday-night/` — **수요일 정상 진료(10:00~20:00) · 평일 야간 20:00 · 토요일 09:30~16:00 점심시간 없이 진료**. 일부 지도·검색 서비스의 잘못된 수요일 표기 안내, 방문 전 확인 3단계, 직장인 저녁 시간표, 요일 선택 팁, FAQ 7문항.
- `guides/songdo-cheongna-nonhyeon/` · `en/guides/songdo-cheongna-nonhyeon/` — **송도·청라·논현동에서 통원하는 인천 구월동 클리닉**. 지훈 님 추가 지시("ㅇㅇ그냥 지명 다 엮어버려 시흥 안산같은 시외지역까지", "부천도", "광명도 넣고")로 범위를 확장해 **인천 전 권역**(남동구 구월·간석·만수·서창, 연수구 송도·동춘·옥련, 부평, 계양, 미추홀 주안, 서구 청라·검단)과 **경기도 시외 인접 지역**(시흥 정왕·배곧·은계, 안산 중앙·고잔, 부천 중동·상동·부천역·소사·부천시청, 광명 철산·하안·소하·광명역·광명사거리, 김포 구래)을 본문 표·FAQ·JSON-LD `areaServed`·`llms.txt`에 모두 반영했다. 인천 1호선 인천터미널역 2번 출구(도보 약 5분)·예술회관역 5·6번 출구(도보 약 3분), 지하 무료주차 가능, 지역별 대중교통·자가용 소요 시간(2026-12-22 11:00 도착 기준 Google Maps 조회, 변동 가능 안내 포함), FAQ 10문항.
- `guides/` · `en/guides/` — 가이드 목록 페이지.
- 모든 가이드 페이지에 `MedicalClinic`·`FAQPage`·`BreadcrumbList`·`WebPage` JSON-LD, 한국어·English `hreflang`·언어 전환 링크, 화면과 100% 일치하는 FAQ가 들어 있다. 금액 0건, 금지 표현 8종 0건.
- `sitemap.xml` 34 URL(기존 26 + 가이드 목록 2 + 가이드 6), `llms.txt`에 가이드 6 URL·통원 지역 키워드 추가, 허브 `index.html`·`en/index.html`에 "조건별 내원 가이드" 섹션 추가, 루트 허브(`projects/github-pages-root/index.html`)와 `rss.xml`에도 가이드 링크·항목 6건 추가.
- `check_multilang.py` 4c 섹션을 추가해 가이드 6페이지·가이드 목록 2페이지의 canonical·hreflang·언어 전환·FAQ 일치·JSON-LD 블록·sitemap·llms.txt와 통원 가이드의 필수 지명 33개 반영을 검사한다. `python3 check_noprice.py` PASS, `python3 check_multilang.py` PASS.
- **배포·확인(2026-12-21)**: 커밋 `33ae030`을 `main`·`gh-pages`에 푸시, 루트 허브·RSS는 `4fa181b`를 푸시. 가이드 목록 2 + 가이드 6 + 허브·sitemap·llms.txt·루트 `/`·`/rss.xml` 모두 HTTP 200을 확인했고, 통원 통합 가이드 라이브 본문에 철산(25)·하안(21)·소하(21)·광명역(21) 등 지명이 노출되는 것을 확인했다.
- **Bing Webmaster Tools(2026-12-21)**: URL Submission으로 가이드 8개 URL(가이드 목록 ko/en + 가이드 6) 제출 성공("Success: 8 URLs submitted Succesfully", 잔여 86). `sitemap.xml` 재제출 성공(Processing).
- **Google Search Console(2026-12-21)**: 속성 화면은 정상이나 URL 검사 > 색인 생성 요청이 "일일 할당량을 초과"로 막혀 있다(내일 재시도 필요).
- **네이버 서치어드바이저(2026-12-21)**: `searchadvisor.naver.com` 로그인 시도 시 `nid.naver.com` 캡차("영수증에서 구매한 물건은 몇 개")에서 막혀 사이트 목록 확인·워드프레스 RSS 제출을 하지 못했다. 로그인 페이지를 열어 두고 지훈 님 직접 로그인(핸드오버)을 기다리는 상태이며, 자세한 내용은 해당 핸드오프 보고에 남겼다.

## 다국어

- 한국어 `/` · 영문 `/en/` · 일어 `/ja/` · 중국어 간체 `/zh/` · 아랍어 `/ar/`(RTL, 2026-12-19 추가) — 5개 페이지 모두 상단·하단에 `한국어 | English | 日本語 | 中文 | العربية` 전환 링크가 있고, `<head>`에 `hreflang` 6종(`ko`·`en`·`ja`·`zh-Hans`·`ar`·`x-default`)과 자기 canonical을 둡니다.
- 언어를 추가·수정할 때는 4개 페이지의 전환 링크, `hreflang`, `sitemap.xml`, `llms.txt`를 함께 고치고 `python3 check_multilang.py`로 확인하세요.
- 시술 브랜드명(제로컷·제로씬·울페이셜 등)은 각 언어에서 음역/의미역과 함께 한글 원명을 병기했습니다. 영문 표기는 음역이라 공식 영문 브랜드명이 정해지면 그에 맞춰 바꾸면 됩니다.
- **2026-12-22 (3) FAQ Q1~Q5 전면 추가**: 한국어 메인 FAQ 앞부분에 병원 명칭 동일성·위치·수요일 진료·공식 채널·주요 시술 5문항을 추가하고 기존 1~30번을 6~35번으로 재번호. FAQPage JSON-LD, 생성기(build_guides.py·build_treatments.py 등)와 검증 스크립트(check_multilang.py)의 문항 수 표기를 35문항으로 갱신. main·gh-pages 동시 반영.
- **2026-12-17 '한국' 키워드 보강**: 외국인이 보는 페이지라는 점을 살려 인천·구월동보다 **한국(Korea)** 맥락을 title·description·h1·핵심 요약·FAQ·JSON-LD에 넣었습니다. 언어별 표현은 `한국 다이어트 의원·한국 지방분해주사`(ko) / `Korea diet clinic, South Korea fat-dissolving injection, diet clinic in Korea, weight loss clinic South Korea`(en) / `韓国 ダイエットクリニック, 韓国 脂肪溶解注射, 韓国 オンダリフティング, 韓国 美容クリニック`(ja) / `韩国减肥医院, 韩国溶脂针, 韩国脂肪分解注射, 韩国医美减肥诊所, 仁川韩国减肥`(zh) 이고, `llms.txt`에 언어별 키워드 목록을 따로 두었습니다. 인천은 주소·오시는 길(인천국제공항에서 차로 약 1시간) 맥락으로 유지합니다.

## 시술별 상세 페이지 (2026-12-19 추가)

- 4개 핵심 시술을 4개국어로 각각 한 페이지씩, 레포 16페이지를 추가했습니다: `treatments/<slug>/`(한국어) · `en/treatments/<slug>/` · `ja/treatments/<slug>/` · `zh/treatments/<slug>/`.
  - `fat-dissolving` 지방분해주사 — 부위별 피하지방 접근, 제로컷·제로씬·조각주사, 시술 간격·부기 회복, 체중 감량과의 역할 차이
  - `onda-lifting` 온다리프팅 3mm·7mm — 극초단파 2.45GHz, 3mm(진피)·7mm(피하지방) 깊이 차이와 대상 유형
  - `obesity-medication` 비만치료제(위고비·마운자로·에페) — 전문의약품 처방 기준, 시작 전 확인 사항, 국소 시술과의 병행 기준
  - `contour-injection` 얼굴 윤곽주사 — 이중턱·턱선, 지방·근육·처짐 해부학적 구분, 시술 전후 체크사항
- 각 페이지에는 `canonical`, 같은 시술 4개국어 `hreflang`(ko·en·ja·zh-Hans·x-default=한국어), `MedicalClinic` + `MedicalProcedure` + `FAQPage` + `BreadcrumbList` JSON-LD, Q&A 5문항(화면 문장 = JSON-LD 문장), 같은 언어의 다른 시술·허브 링크가 들어 있습니다. 허브 4페이지에는 `#treatments` 섹션으로 4개 시술 링크를 추가했습니다.
- 외국어 페이지(`en`·`ja`·`zh`)는 제목·메타·H1·eyebrow·FAQ에 `Korea` / `韓国` / `韩国` 키워드를 넣고, 위치는 인천국제공항 접근성(차로 약 1시간)과 함께 안내합니다.
- 금액 표기는 0건이며 모든 비용은 `032-435-3337` / `+82-32-435-3337` 전화 문의로 안내합니다. 금지 표현 8종(김남백, 수요일 휴진, 지방흡입·吸脂·liposuction, 원장 직접 상담, 최저가, 반영구, 100% 보장, reserve1) 0건을 `check_multilang.py`로 검사합니다.
- 문구를 고칠 때는 `treatments_content/{ko,en,ja,zh}.py`를 수정한 뒤 `python3 build_treatments.py`로 16페이지를 재생성하고 `python3 check_multilang.py`로 확인하세요. (허브 CSS·언어별 공통 문구를 그대로 가져다 씁니다.)

## 배포 (GitHub Pages)


- 공개 주소: https://colbejh-ctrl.github.io/zeroincheon-faq/
- GitHub Pages 소스: **`gh-pages` 브랜치 / (root)** — 연결된 GitHub 앱에 Pages 설정 변경 권한이 없어 API로 `main`으로 바꾸지 못했고, `gh-pages` 브랜치를 푸시해 Pages가 만들어졌습니다. `main`과 내용은 같습니다.
- **글을 고칠 때는 `main`과 `gh-pages` 두 브랜치에 모두 푸시해야 실제 사이트에 반영됩니다.** (`git push origin main && git push origin main:gh-pages`)
- `main`을 소스로 쓰고 싶다면 저장소 **Settings → Pages → Build and deployment → Branch: `main` / `/ (root)` → Save** 로 한 번 바꿔 주세요. 그 뒤로는 `main`만 푸시하면 됩니다.

## 검색엔진 등록 (2026-12-17)

### Google Search Console — 속성 `https://colbejh-ctrl.github.io/zeroincheon-faq/` (URL 접두어 방식, 계정 colbe.jh@gmail.com)

- 소유권 인증: **HTML 파일**(루트 `google157d4310907e6c95.html`) + **HTML 태그**(`index.html`의 `<meta name="google-site-verification" content="cx6ozXdHLLHWtrIJ-24wp9vzZg_vbWw8Oiyk_S_CGcE" />`) 두 방식 모두 "확인 완료". **이 파일과 메타태그는 지우면 소유권이 풀리니 삭제 금지.**
- `sitemap.xml` 제출함. 2026-12-17 밤 상태는 "가져올 수 없음 / 유형 알 수 없음 / 발견된 페이지 0". 같은 시각 확인한 사실: Googlebot UA 직접 요청 200 + `application/xml`, GSC 실제 URL 테스트 "URL을 Google에 등록할 수 있음", XML 정상 파싱(URL 5개, BOM 없음) → 파일 문제가 아니라 제출 시점 fetch 실패로 보인다. 시간이 지나면 Google이 다시 읽는다.
- 색인 상태(2026-12-17 22:40): **`/`·`/en/`·`/ja/` 세 개 모두 색인 생성 완료**, `/zh/`만 미색인 + 색인 생성 요청이 일일 할당량에 막혀 다음 날로 넘어감. 새 속성의 하루 색인 요청 허용량이 3건 정도로 보이니, 하루에 여러 건을 연속 요청하면 곧 막힌다.

### 2026-12-19 시술별 상세 16페이지 반영

- Google Search Console: `sitemap.xml` 재제출(2026-12-19, 상태는 "가져올 수 없음 / 발견된 페이지 0" 그대로). URL 검사에서 `treatments/fat-dissolving/` **색인 생성 요청 성공("색인 생성 요청됨")**. 이어 영문 페이지 요청은 "일일 할당량 초과"로 막혀 나머지 15페이지는 다음 날(할당량 리셋 후) 요청이 필요하다.
- Bing Webmaster Tools: URL Submission으로 시술 16개 URL 전부 제출 성공("Success: 16 URLs submitted", 잔여 할당량 84/100). `sitemap.xml` 재제출(Last submit 12/19, Status Processing).
- 같은 날 루트(`projects/github-pages-root`) `rss.xml`에 시술 16건 항목, `index.html`에 시술 링크 추가·배포.

### 2026-12-19 아랍어(RTL) 5페이지 반영

- Bing Webmaster Tools: 아랍어 5개 URL(`/ar/` 허브 + `/ar/treatments/{fat-dissolving,onda-lifting,obesity-medication,contour-injection}/`) URL Submission 성공("Success: 5 URLs submitted Successfully", 잔여 할당량 79/100), `sitemap.xml` 재제출(Last submit 12/19, Status Processing, 발견 URL 21→다음 크롤 반영 예정).
- Google Search Console: `sitemap.xml` 재제출("사이트맵이 제출됨", 상태 "가져올 수 없음/발견 0" 그대로). URL 검사에서 아랍어 5개 URL 모두 **색인 생성 요청 성공("색인 생성 요청됨")** — 일일 할당량 초과 없음. (12-19 낮 배치에서 남은 시술 15개 URL은 2026-12-20 10:00 예약 실행 `🔍-깃허브-시술별-페이지-구글-색인`이 이어감.)

### Bing Webmaster Tools

- 사이트 `https://colbejh-ctrl.github.io/zeroincheon-faq/`를 **Google Search Console 가져오기(Import)**로 추가 → 인증 코드 없이 소유 확인됨.
- `sitemap.xml` 제출(가져오기 + 수동 제출, 상태 Processing). URL 제출 6건(홈·en·ja·zh·llms.txt·sitemap.xml) 성공, 홈은 URL 검사에서 "Request indexing"까지 실행.

## 역할 분담

- `zeroincheon.tistory.com` — 블로그형 글 (질문형 제목·본문 서술)
- 이 사이트 — 팩트 허브 (비교표·Q&A·구조화 데이터). 같은 글을 복제하지 않습니다.

## 갱신할 때

진료시간·이벤트가 바뀌면 `index.html`(본문 + JSON-LD `FAQPage`의 `dateModified`), `en/`·`ja/`·`zh/`, `llms.txt`, `sitemap.xml`의 `lastmod`, 시술 16페이지(`treatments_content/` → `build_treatments.py`)를 함께 고칩니다. `projects/github-pages-root/rss.xml`·`index.html`에도 시술 링크가 있습니다.
화면에 보이는 FAQ 문장과 JSON-LD의 문장은 같아야 합니다(숨김 텍스트로 쓰면 스팸 처리).

**금액은 쓰지 않습니다 (2026-12-17 지시: "가격은 싹 빼 / 전화문의라고해").** 모든 시술·이벤트·패키지 비용은 화면·JSON-LD·`llms.txt` 어디에도 숫자로 적지 않고 `전화 문의(032-435-3337)`로만 안내합니다. 수정 후 `python3 check_noprice.py`(한국어)와 `python3 check_multilang.py`(4개 언어 전체)로 금액 0건·FAQ 문장 일치를 확인하세요.

## 사실 확인

- 정보 기준일: 2026-12-17
- 주소: 인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126)
- 전화: 032-435-3337
- 진료시간: 평일 10:00~20:00(점심 13:00~14:00) / 토요일 09:30~16:00 / 일요일·공휴일 휴진 / 수요일 정상 진료

## 아랍어(RTL) 5페이지 (2026-12-19 추가 — "깃허브 아랍어 추가 여의사 꼭 강조해서 써줘")

- `ar/index.html`(허브) + `ar/treatments/{fat-dissolving,onda-lifting,obesity-medication,contour-injection}/index.html`(시술 4) = 5페이지. 모두 `<html lang="ar" dir="rtl">`, `Noto Sans Arabic` 웹폰트(@import), RTL용 논리 속성(`padding-inline-start`, `margin-inline-start`, `text-align:right`).
- **여의사 강조**: 허브 히어로(`doc-highlight`)·핵심 요약 첫 항목·전용 섹션 `#doctor`(طبيبة مختصة — الدكتورة هوانغ هي-جاي)·FAQ 1번 문항 등에 여성 대표원장 황희재(طبيبة مختصة / دكتورة)의 직접 진료·상담, 프라이빗 여성 친화 상담을 강조. 시술 4페이지는 히어로 `doc-highlight` 배너(`doctor_note`)·요약 첫 항목·FAQ 답변에 반영. JSON-LD `employee`에 jobTitle·gender: Female.
- 금지 표현 8종 + 아랍어 지방흡입 표현 `شفط الدهون` 0건(대신 حقن إذابة الدهون الموضعية 표현 사용), 금액 0건. `check_multilang.py`가 허브 5 + 시술 20페이지·sitemap 26 URL을 검사.
- `sitemap.xml` 26 URL(허브 5 + 시술 20 + llms.txt), 각 URL에 `xhtml:link hreflang="ar"`, `llms.txt` 아랍어 요약·키워드·링크, `robots.txt` 주석에 아랍어 5 URL, 루트 `projects/github-pages-root/index.html`·`rss.xml`에도 아랍어 링크·항목 추가.

## SEO·GEO·AEO 개선 (2026-12-22)

- **title·meta description 압축**: 33개 HTML 페이지 전수 점검. 우선 4곳 — `/en/guides/songdo-cheongna-nonhyeon/` title 164→63자·desc 873→158자, `/ar/` desc 600→160자(title 99→63자), `/en/` desc 454→156자(title 78→68자), `/` desc 271→156자. 모든 페이지 `title` ≤70자, `description` 120~160자로 정리하고 `og:title`·`og:description`·`twitter:title`·`twitter:description`을 압축한 `title`·`description`과 일치시킴(시술 20·가이드 6·허브 5·가이드 목록 2 전부).
- **이미지 작업 제외**: 지시대로 `og:image`·`twitter:image`는 추가하지 않음(0건).
- **MedicalClinic 구조화 데이터**: 전체 31개 `MedicalClinic` 노드에 `"medicalSpecialty": ["DietNutrition", "Dermatology"]`(Schema.org `MedicalSpecialty` 열거형 표준값) 추가. 다국어 메인(`/en/`·`/ja/`·`/zh/`·`/ar/`) `sameAs`에 있던 자기 도메인 URL을 제거해 전 페이지 17개로 통일. 스레드 링크는 복원하지 않음(0건).
- **가이드 허브 2곳(`/guides/`·`/en/guides/`)**: `twitter:card=summary`·`twitter:title`·`twitter:description` 추가, `CollectionPage` JSON-LD(`mainEntity` `ItemList`로 하위 가이드 3개 URL 연결)와 `BreadcrumbList` JSON-LD 추가.
- **스키마·사이트맵 정리**: 한국어 메인 `alternateName`에서 일반 검색어 3개(인천다이어트병원·여의사다이어트병원·인천 여의사 다이어트병원)를 제거하고 상호명·영문명 4개만 유지(키워드는 본문·description에 유지). `sitemap.xml`에서 `llms.txt` 항목 제거(URL 33건, `llms.txt` 파일은 루트에 유지). `check_multilang.py`의 sitemap 검사에 `llms.txt` 제외 확인 추가.
- 검증: `python3 check_multilang.py` PASS, `python3 check_noprice.py` PASS, JSON-LD 문법 오류 0건, 금지 표현 0건.
- **배포·확인**: 커밋 `5941058`을 `main`·`gh-pages`에 푸시, GitHub Pages 빌드 `built`. 라이브 HTTP 200 확인 — `/`·`/en/`·`/ar/`·`/en/guides/songdo-cheongna-nonhyeon/`·`/guides/`·`/en/guides/`·`/sitemap.xml`·`/llms.txt`, `og:image`/`twitter:image`·스레드 링크 0건.
- **Bing Webmaster Tools(2026-12-22 08:47 KST)**: URL Submission으로 변경된 33개 URL 전체 제출 성공(“Success: 33 URLs submitted Succesfully”, 오늘 제출 91·잔여 할당량 9, 09:00 리셋 전). `sitemap.xml` 재제출 성공(Processing, 발견 URL 34→다음 크롤 시 33 반영 예정). 스크린샷 `downloads/bing_zeroincheon_faq_seo_aeo_33_submitted_20261222.png`.

## 2026-12-29 병원명 표기 정정

- 핵심요약 병원명 괄호를 `제로클리닉의원 인천 · 제로클리닉 인천 · Zero Clinic Incheon`으로 정정했다.
- 상단 소개문·Q22·가이드 리드·`llms.txt`에서 같은 병원명이 괄호 안에 반복되던 표기를 제거했다.
- 생성기(`build_guides.py`, `treatments_content/*.py`)와 JSON-LD `alternateName`, `check_multilang.py` 기대값을 같은 이름 목록으로 맞췄고, 같은 이름 반복이 다시 생기면 검사가 실패하도록 했다.
- 생성 페이지를 다시 빌드하고 검사 후 `main`·`gh-pages`에 반영해 라이브에서 확인한다.
