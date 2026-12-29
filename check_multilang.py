#!/usr/bin/env python3
"""제로의원 인천 FAQ 다국어(ko/en/ja/zh/ar) + 시술별 상세 페이지 검증 스크립트.

검사 항목
 1) 금액 표기 0건 (허브·시술 페이지·llms.txt)
 2) 금지 표현·오정보 0건 (지방흡입/liposuction/吸脂/شفط الدهون 등, 김남백, 원장 직접 상담, 최저가, 반영구, 100% 보장, 옛 예약 주소 등)
 3) 허브 5페이지: hreflang 6종 + canonical + html lang(ar는 dir="rtl") + 언어 전환 링크 5개(상·하단)
 4) 허브 5페이지: FAQ JSON-LD ↔ 화면 문장 100% 일치 (한국어 41문항, 그 외 16~17문항)
 5) 시술별 상세 20페이지(4개 시술 × 5개국어): canonical, 같은 시술 5개국어 hreflang, html lang,
    언어 전환 링크 8개 이상, JSON-LD(MedicalClinic + MedicalProcedure + FAQPage), FAQ 4~5문항 LD↔화면 일치
 6) sitemap.xml / llms.txt 에 허브·시술 20페이지 URL 반영 (hreflang 포함)
 7) robots.txt 중국 크롤러
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "https://colbejh-ctrl.github.io/zeroincheon-faq/"
LASTMOD = "2026-12-29"

PAGES = [
    ("ko", ROOT / "index.html", "ko", BASE),
    ("en", ROOT / "en" / "index.html", "en", BASE + "en/"),
    ("ja", ROOT / "ja" / "index.html", "ja", BASE + "ja/"),
    ("zh", ROOT / "zh" / "index.html", "zh-Hans", BASE + "zh/"),
    ("ar", ROOT / "ar" / "index.html", "ar", BASE + "ar/"),
]

SLUGS = ["fat-dissolving", "onda-lifting", "obesity-medication", "contour-injection"]
LANGS = [("ko", "ko", ""), ("en", "en", "en/"), ("ja", "ja", "ja/"), ("zh", "zh-Hans", "zh/"), ("ar", "ar", "ar/")]


def treatment_url(slug, prefix):
    return BASE + prefix + "treatments/" + slug + "/"


TREATMENTS = [
    (slug, lang, html_lang, ROOT / prefix / "treatments" / slug / "index.html", treatment_url(slug, prefix))
    for slug in SLUGS
    for lang, html_lang, prefix in LANGS
]

GUIDE_SLUGS = ["female-doctor", "hours-wednesday-night", "songdo-cheongna-nonhyeon"]
GUIDE_LANGS = [("ko", "ko", ""), ("en", "en", "en/")]


def guide_url(slug, prefix):
    return BASE + prefix + "guides/" + slug + "/"


GUIDES = [
    (slug, lang, html_lang, ROOT / prefix / "guides" / slug / "index.html", guide_url(slug, prefix))
    for slug in GUIDE_SLUGS
    for lang, html_lang, prefix in GUIDE_LANGS
]
GUIDE_HUBS = [
    ("ko", ROOT / "guides" / "index.html", BASE + "guides/"),
    ("en", ROOT / "en" / "guides" / "index.html", BASE + "en/guides/"),
]

# 통원 가이드(3번째 페이지)에 반드시 들어가야 하는 지명 (임지훈 님 지시: 인천 전 권역 + 시외 인접 지역 + 부천 + 광명)
COMMUTE_REQUIRED_KO = [
    "구월", "간석", "만수", "서창", "송도", "동춘", "옥련", "부평", "계양", "주안", "청라", "검단", "논현",
    "시흥", "정왕", "배곧", "은계", "안산", "중앙", "고잔", "부천", "중동", "상동", "소사",
    "광명", "철산", "하안", "소하", "광명역", "김포", "인천터미널역", "예술회관역", "지하 무료주차 가능",
    "서울", "여의도", "서울역", "시청", "홍대", "신촌", "신도림", "구로", "김포공항", "강서", "용산", "노원",
    "파주", "운정중앙", "금촌", "의정부", "고양", "일산", "대곡",     "안양", "범계", "군포", "산본", "의왕", "과천", "화성", "동탄",
    "성남", "판교", "야탑", "모란", "용인", "수지구청", "기흥", "하남", "미사", "경기광주", "오산", "평택",
]
COMMUTE_REQUIRED_EN = [
    "Guwol", "Ganseok", "Mansu", "Seochang", "Songdo", "Dongchun", "Ongnyeon", "Bupyeong", "Gyeyang", "Juan", "Cheongna", "Geomdan", "Nonhyeon",
    "Siheung", "Jeongwang", "Baegot", "Eungye", "Ansan", "Jungang", "Gojan", "Bucheon", "Jung-dong", "Sang-dong", "Sosa",
    "Gwangmyeong", "Cheolsan", "Haan", "Soha", "Gwangmyeong Station", "Gimpo", "Incheon Bus Terminal", "Arts Center", "underground parking",
    "Seoul", "Yeouido", "Seoul Station", "City Hall", "Hongdae", "Sinchon", "Sindorim", "Guro", "Gimpo Int'l Airport", "Gangseo", "Yongsan", "Nowon",
    "Paju", "Unjeongjungang", "Geumchon", "Uijeongbu", "Goyang", "Ilsan", "Daegok",     "Anyang", "Beomgye", "Gunpo", "Sanbon", "Uiwang", "Gwacheon", "Hwaseong", "Dongtan",
    "Seongnam", "Pangyo", "Yatap", "Moran", "Yongin", "Suji-gu Office", "Giheung", "Hanam", "Misa", "Gyeonggi Gwangju", "Osan", "Pyeongtaek",
]

# 금액으로 읽힐 수 있는 패턴 (언어 공통)
AMOUNT_PATTERNS = [
    ("원/만원/천원", re.compile(r"\d[\d,]*(?:\.\d+)?\s*(?:만\s*원|만원|천\s*원|천원|원)")),
    ("만/천 단독", re.compile(r"\d[\d,]*(?:\.\d+)?\s*(?:만\s*줄|만|천)(?!\s*원)")),
    ("통화 기호", re.compile(r"[₩￦$€£¥￥]")),
    ("KRW/USD", re.compile(r"\b(?:KRW|USD|EUR|JPY|CNY)\b")),
    ("엔/위안/원 단어", re.compile(r"ウォン|韩元|韓元|ウォン|円|元(?!気)")),
    ("won/ウォン 표기", re.compile(r"\bwon\b|\bWon\b", re.I)),
]

# 가격·금액으로 읽힐 수 있는 단어 (한국어 페이지)
PRICE_WORDS = re.compile(r"가격|금액|할인가|이벤트가")

FORBIDDEN = [
    ("김남백", re.compile(r"김남백")),
    ("지방흡입", re.compile(r"지방흡입")),
    ("liposuction(영문)", re.compile(r"liposuction|lipoplasty|fat suction", re.I)),
    ("脂肪吸引(일문)", re.compile(r"脂肪吸引")),
    ("吸脂/抽脂(중문)", re.compile(r"吸脂|抽脂")),
    ("شفط الدهون(아랍어 지방흡입)", re.compile(r"شفط\s*الدهون")),
    ("원장 직접 상담", re.compile(r"원장\s*직접\s*상담")),
    ("director direct consultation(영문)", re.compile(r"direct(?:ly)? (?:with|to) (?:the )?(?:director|doctor)", re.I)),
    ("院長直接/院长直接", re.compile(r"院長直接|院长直接")),
    ("수요일 휴진", re.compile(r"수요일\s*휴진|수요일\s*휴무")),
    ("최저가", re.compile(r"최저가|最安値|最低价|lowest price", re.I)),
    ("반영구", re.compile(r"반영구|semi-permanent|半永久|半永久")),
    ("100% 보장", re.compile(r"100\s*%\s*(?:보장|guarantee|保証|保证)", re.I)),
    ("서울 전역/제외 지역", re.compile(r"서울 전역|강남(?!언니)|서초|잠실|송파|수원|남양주|별내|Gangnam(?! Unni)|Suwon|江南|水原")),
    ("얼굴·바디 리프팅", re.compile(r"얼굴·바디|facial and body|顔・ボディ|面部与身体|الوجه والجسم", re.I)),
    ("휴진으로 표시", re.compile(r"휴진으로 표시")),
    ("옛 예약 주소", re.compile(r"zeroclinicreserve|reserve1\.")),
]


class VisibleText(HTMLParser):
    """<script>/<style> 제외한 .qa 블록별 (질문, 답변) 추출."""

    def __init__(self):
        super().__init__()
        self.skip_depth = 0
        self.qa = []
        self.cur = None
        self.mode = None
        self.buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class", "")
        if tag in ("script", "style"):
            self.skip_depth += 1
        if "qa" in cls.split():
            self.cur = {"q": "", "a": ""}
        if tag == "h3" and self.cur is not None:
            self.mode = "q"
            self.buf = []
        if tag == "p" and self.cur is not None:
            self.mode = "a"
            self.buf = []

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip_depth:
            self.skip_depth -= 1
        if tag == "h3" and self.mode == "q":
            self.cur["q"] = "".join(self.buf).strip()
            self.mode = None
            self.buf = []
        if tag == "p" and self.mode == "a":
            self.cur["a"] = "".join(self.buf).strip()
            self.mode = None
            self.buf = []
        if tag == "div" and self.cur is not None and self.mode is None:
            if self.cur["q"] and self.cur["a"]:
                self.qa.append(self.cur)
                self.cur = None

    def handle_data(self, data):
        if self.skip_depth:
            return
        if self.mode:
            self.buf.append(data)


def page_texts(html: str):
    """(화면 텍스트, JSON-LD 문자열) 반환 — <style> 과 일반 태그는 제외."""
    no_style = re.sub(r"<style>.*?</style>", " ", html, flags=re.S)
    ld_blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', no_style, re.S)
    no_script = re.sub(r"<script.*?</script>", " ", no_style, flags=re.S)
    visible = re.sub(r"<[^>]+>", " ", no_script)
    ld_text = "\n".join(ld_blocks)
    # 통화 코드 선언은 금액이 아니므로 검사 제외 (금액 숫자는 별도 검사)
    ld_text = ld_text.replace('"currenciesAccepted": "KRW",', "")
    return visible, ld_text


def scan_amounts(text, label, hits):
    for name, pat in AMOUNT_PATTERNS:
        for m in pat.finditer(text):
            line = text[: m.start()].count("\n") + 1
            snippet = text[max(0, m.start() - 28): m.end() + 28].replace("\n", " ")
            hits.append((label, name, line, m.group(0), snippet))


def check_faq(html, key, problems, fail, min_q, max_q):
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    types = []
    faq = None
    ok_json = True
    for b in blocks:
        try:
            data = json.loads(b)
        except json.JSONDecodeError as e:
            fail(f"{key}: JSON-LD 파싱 실패 {e}")
            ok_json = False
            continue
        types.append(data.get("@type"))
        if data.get("@type") == "FAQPage":
            faq = data
    print(f"  {key}: JSON-LD 블록 {types}")
    if not ok_json:
        return types
    if "MedicalClinic" not in types or "FAQPage" not in types:
        fail(f"{key}: MedicalClinic/FAQPage JSON-LD 누락")
        return types
    ld_pairs = [(q["name"], q["acceptedAnswer"]["text"]) for q in faq["mainEntity"]]
    parser = VisibleText()
    parser.feed(html)
    visible_pairs = [(q["q"], q["a"]) for q in parser.qa]
    print(f"    JSON-LD {len(ld_pairs)}문항 / 화면 {len(visible_pairs)}문항")
    before = len(problems)
    if not (min_q <= len(ld_pairs) <= max_q):
        fail(f"{key}: FAQ 문항 수 범위 밖 ({len(ld_pairs)}문항, {min_q}~{max_q} 필요)")
    if len(ld_pairs) != len(visible_pairs):
        fail(f"{key}: 문항 수 불일치")
    for i, ((lq, la), (vq, va)) in enumerate(zip(ld_pairs, visible_pairs), 1):
        if lq != vq:
            fail(f"{key} [{i}] 질문 불일치\n     LD: {lq}\n     화면: {vq}")
        if la != va:
            fail(f"{key} [{i}] 답변 불일치 ({vq})\n     LD: {la}\n     화면: {va}")
    if len(ld_pairs) == len(visible_pairs) and len(problems) == before:
        print("    → 질문·답변 100% 일치")
    return types


def main():
    problems = []

    def fail(msg):
        problems.append(msg)
        print("  !! " + msg)

    print("=== 1) 금액 패턴 스캔 (허브 5 + 시술 20 + llms.txt) ===")
    amount_hits = []
    scan_amounts((ROOT / "llms.txt").read_text(encoding="utf-8"), "llms.txt", amount_hits)
    for key, path, lang, url in PAGES:
        visible, ld_text = page_texts(path.read_text(encoding="utf-8"))
        scan_amounts(visible, f"{key} 화면", amount_hits)
        scan_amounts(ld_text, f"{key} JSON-LD", amount_hits)
    for slug, lang, html_lang, path, url in TREATMENTS:
        if not path.exists():
            fail(f"시술 페이지 없음: {path}")
            continue
        visible, ld_text = page_texts(path.read_text(encoding="utf-8"))
        scan_amounts(visible, f"{slug}/{lang} 화면", amount_hits)
        scan_amounts(ld_text, f"{slug}/{lang} JSON-LD", amount_hits)
    for key, path, url in GUIDE_HUBS:
        if path.exists():
            visible, ld_text = page_texts(path.read_text(encoding="utf-8"))
            scan_amounts(visible, f"guides/{key} 화면", amount_hits)
            scan_amounts(ld_text, f"guides/{key} JSON-LD", amount_hits)
    for slug, lang, html_lang, path, url in GUIDES:
        if not path.exists():
            fail(f"가이드 페이지 없음: {path}")
            continue
        visible, ld_text = page_texts(path.read_text(encoding="utf-8"))
        scan_amounts(visible, f"guides/{slug}/{lang} 화면", amount_hits)
        scan_amounts(ld_text, f"guides/{slug}/{lang} JSON-LD", amount_hits)
    for label, name, line, tok, snippet in amount_hits:
        print(f"  - {label} [{name}] line {line}: '{tok}' … {snippet}")
    print(f"  총 {len(amount_hits)}건")
    if amount_hits:
        fail("금액 표기 발견")

    print("\n=== 1b) 한국어 '가격·금액' 단어 스캔 (허브·시술 페이지·llms.txt) ===")
    word_hits = []
    for name, path in [("llms.txt", ROOT / "llms.txt")] + [(f"{k}/index.html", p) for k, p, _, _ in PAGES] + \
            [(f"{lang}/treatments/{slug}/index.html", p) for slug, lang, _, p, _ in TREATMENTS] + \
            [(f"guides/{k}/index.html", p) for k, p, _ in GUIDE_HUBS] + \
            [(f"guides/{slug}/{lang}/index.html", p) for slug, lang, _, p, _ in GUIDES]:
        visible, ld_text = page_texts(path.read_text(encoding="utf-8"))
        for label, text in ((f"{name} 화면", visible), (f"{name} JSON-LD", ld_text)):
            if not name.startswith(("ko", "llms")):
                continue
            for m in PRICE_WORDS.finditer(text):
                word_hits.append((label, m.group(0)))
    for label, tok in word_hits:
        print(f"  - {label}: '{tok}'")
    print(f"  총 {len(word_hits)}건")
    if word_hits:
        fail("한국어 가격·금액 단어 발견")

    print("\n=== 2) 금지 표현·오정보 스캔 ===")
    forbidden_hits = []
    files = [("llms.txt", ROOT / "llms.txt")] + [(f"{k}/index.html", p) for k, p, _, _ in PAGES]
    files += [(f"{lang}/treatments/{slug}/index.html", p) for slug, lang, _, p, _ in TREATMENTS if p.exists()]
    files += [(f"guides/{k}/index.html", p) for k, p, _ in GUIDE_HUBS if p.exists()]
    files += [(f"guides/{slug}/{lang}/index.html", p) for slug, lang, _, p, _ in GUIDES if p.exists()]
    for name, path in files:
        text = path.read_text(encoding="utf-8")
        for fname, pat in FORBIDDEN:
            for m in pat.finditer(text):
                line = text[: m.start()].count("\n") + 1
                forbidden_hits.append((name, fname, line))
                print(f"  - {name} [{fname}] line {line}")
    print(f"  총 {len(forbidden_hits)}건")
    if forbidden_hits:
        fail("금지 표현 발견")

    print("\n=== 3) 허브: hreflang / canonical / html lang ===")
    for key, path, lang, url in PAGES:
        html = path.read_text(encoding="utf-8")
        m = re.search(r"<html[^>]*\blang=\"([^\"]+)\"", html)
        if not m or m.group(1) != lang:
            fail(f"{key}: html lang 불일치 ({m.group(1) if m else '없음'} != {lang})")
        else:
            print(f"  {key}: lang={lang} OK")
        can = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        if not can or can.group(1) != url:
            fail(f"{key}: canonical 불일치 ({can.group(1) if can else '없음'})")
        for hl, expect in (("ko", BASE), ("en", BASE + "en/"), ("ja", BASE + "ja/"),
                           ("zh-Hans", BASE + "zh/"), ("ar", BASE + "ar/"), ("x-default", BASE)):
            got = re.findall(r'<link rel="alternate" hreflang="' + re.escape(hl) + r'" href="([^"]+)"', html)
            if len(got) != 1 or got[0] != expect:
                fail(f"{key}: hreflang {hl} 불일치 ({got})")
        switcher = re.findall(r'hreflang="(ko|en|ja|zh-Hans|ar)"[^>]*>', html)
        if len(switcher) < 10:
            fail(f"{key}: 언어 전환 링크 부족 ({len(switcher)}개, 상단·하단 각 5개 필요)")
        else:
            print(f"  {key}: 언어 전환 링크 {len(switcher)}개 OK")
        if lang == "ar":
            if not re.search(r'<html[^>]*\bdir="rtl"', html):
                fail(f"{key}: dir=\"rtl\" 누락")
            else:
                print(f"  {key}: dir=rtl OK")
        for slug in SLUGS:
            if f'href="treatments/{slug}/"' not in html:
                fail(f"{key}: 시술 상세 링크 누락 (treatments/{slug}/)")

    print("\n=== 4) 허브: FAQ JSON-LD ↔ 화면 문장 일치 ===")
    for key, path, lang, url in PAGES:
        html = path.read_text(encoding="utf-8")
        check_faq(html, key, problems, fail, 41 if key == "ko" else 16, 41)

    print("\n=== 4b) 시술 상세 20페이지: canonical / hreflang / JSON-LD / FAQ ===")
    for slug, lang, html_lang, path, url in TREATMENTS:
        if not path.exists():
            continue
        key = f"{slug}/{lang}"
        html = path.read_text(encoding="utf-8")
        m = re.search(r"<html[^>]*\blang=\"([^\"]+)\"", html)
        if not m or m.group(1) != html_lang:
            fail(f"{key}: html lang 불일치 ({m.group(1) if m else '없음'} != {html_lang})")
        can = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        if not can or can.group(1) != url:
            fail(f"{key}: canonical 불일치 ({can.group(1) if can else '없음'})")
        for l2, hl, prefix in LANGS:
            expect = treatment_url(slug, prefix)
            got = re.findall(r'<link rel="alternate" hreflang="' + re.escape(hl) + r'" href="([^"]+)"', html)
            if len(got) != 1 or got[0] != expect:
                fail(f"{key}: hreflang {hl} 불일치 ({got})")
        got = re.findall(r'<link rel="alternate" hreflang="x-default" href="([^"]+)"', html)
        if len(got) != 1 or got[0] != treatment_url(slug, ""):
            fail(f"{key}: hreflang x-default 불일치 ({got})")
        switcher = re.findall(r'hreflang="(ko|en|ja|zh-Hans|ar)"[^>]*>', html)
        if len(switcher) < 10:
            fail(f"{key}: 언어 전환 링크 부족 ({len(switcher)}개, 상단·하단 각 5개 필요)")
        if lang == "ar" and not re.search(r'<html[^>]*\bdir="rtl"', html):
            fail(f"{key}: dir=\"rtl\" 누락")
        types = check_faq(html, key, problems, fail, 4, 5)
        if "MedicalProcedure" not in types:
            fail(f"{key}: MedicalProcedure JSON-LD 누락")
        if "MedicalClinic" not in types:
            fail(f"{key}: MedicalClinic JSON-LD 누락")
        # 허브(같은 언어) 링크 존재
        hub_prefix = dict((l, p) for l, _, p in LANGS)[lang]
        hub_href = BASE + hub_prefix
        if f'href="{hub_href}"' not in html:
            fail(f"{key}: 허브 상호 링크 누락 ({hub_href})")
        # 다른 시술 페이지 링크 존재
        for other in SLUGS:
            if other != slug and treatment_url(other, hub_prefix) not in html:
                fail(f"{key}: 다른 시술 링크 누락 ({other})")

    print("\n=== 4c) 조건별 가이드 6페이지 + 가이드 목록 2페이지 ===")
    for lang, path, url in GUIDE_HUBS:
        if not path.exists():
            fail(f"가이드 목록 없음: {path}")
            continue
        html = path.read_text(encoding="utf-8")
        m = re.search(r"<html[^>]*\blang=\"([^\"]+)\"", html)
        if not m or m.group(1) != lang:
            fail(f"guides/{lang}: html lang 불일치 ({m.group(1) if m else '없음'} != {lang})")
        can = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        if not can or can.group(1) != url:
            fail(f"guides/{lang}: canonical 불일치 ({can.group(1) if can else '없음'})")
        for l2, _, prefix in GUIDE_LANGS:
            expect = BASE + prefix + "guides/"
            got = re.findall(r'<link rel="alternate" hreflang="' + re.escape(GUIDE_LANGS[0 if l2 == "ko" else 1][0]) + r'" href="([^"]+)"', html)
            if len(got) != 1 or got[0] != expect:
                fail(f"guides/{lang}: hreflang {l2} 불일치 ({got})")
        for slug in GUIDE_SLUGS:
            if f'{BASE}guides/{slug}/' not in html and (lang == "ko"):
                fail(f"guides/{lang}: 가이드 링크 누락 ({slug})")
            if lang == "en" and f'{BASE}en/guides/{slug}/' not in html:
                fail(f"guides/{lang}: 가이드 링크 누락 ({slug})")
        print(f"  guides/{lang}: 허브 확인")

    for slug, lang, html_lang, path, url in GUIDES:
        if not path.exists():
            fail(f"가이드 페이지 없음: {path}")
            continue
        key = f"guides/{slug}/{lang}"
        html = path.read_text(encoding="utf-8")
        m = re.search(r"<html[^>]*\blang=\"([^\"]+)\"", html)
        if not m or m.group(1) != html_lang:
            fail(f"{key}: html lang 불일치 ({m.group(1) if m else '없음'} != {html_lang})")
        can = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        if not can or can.group(1) != url:
            fail(f"{key}: canonical 불일치 ({can.group(1) if can else '없음'})")
        for l2, hl, prefix in GUIDE_LANGS:
            expect = guide_url(slug, prefix)
            got = re.findall(r'<link rel="alternate" hreflang="' + re.escape(hl) + r'" href="([^"]+)"', html)
            if len(got) != 1 or got[0] != expect:
                fail(f"{key}: hreflang {hl} 불일치 ({got})")
        got = re.findall(r'<link rel="alternate" hreflang="x-default" href="([^"]+)"', html)
        if len(got) != 1 or got[0] != guide_url(slug, ""):
            fail(f"{key}: hreflang x-default 불일치 ({got})")
        switcher = re.findall(r'hreflang="(ko|en)"[^>]*>', html)
        if len(switcher) < 6:
            fail(f"{key}: 언어 전환 링크 부족 ({len(switcher)}개, 헤더 2 + 상단·하단 각 2 필요)")
        types = check_faq(html, key, problems, fail, 4, 12)
        for t in ("MedicalClinic", "FAQPage", "BreadcrumbList"):
            if t not in types:
                fail(f"{key}: {t} JSON-LD 누락")
        hub_prefix = dict((l, p) for l, _, p in GUIDE_LANGS)[lang]
        hub_href = BASE + hub_prefix
        if f'href="{hub_href}"' not in html:
            fail(f"{key}: 허브 상호 링크 누락 ({hub_href})")
        guide_hub_href = BASE + hub_prefix + "guides/"
        if f'href="{guide_hub_href}"' not in html:
            fail(f"{key}: 가이드 목록 링크 누락 ({guide_hub_href})")
        if slug == "songdo-cheongna-nonhyeon":
            req = COMMUTE_REQUIRED_KO if lang == "ko" else COMMUTE_REQUIRED_EN
            missing = [w for w in req if w not in html]
            if missing:
                fail(f"{key}: 통원 지역 지명 누락 {missing}")
            else:
                print(f"    → 지명 {len(req)}개 모두 반영")
            if "areaServed" not in html:
                fail(f"{key}: areaServed 누락")
        print(f"  {key}: 확인")

    print("\n=== 5) sitemap.xml / llms.txt URL 반영 ===")
    try:
        root = ET.parse(ROOT / "sitemap.xml").getroot()
        ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
        xns = "{http://www.w3.org/1999/xhtml}"
        locs = [e.text for e in root.iter(ns + "loc")]
        print(f"  sitemap URL {len(locs)}건")
        for u in [BASE, BASE + "en/", BASE + "ja/", BASE + "zh/", BASE + "ar/"]:
            if u not in locs:
                fail(f"sitemap 에 {u} 없음")
        if any(loc.endswith("llms.txt") for loc in locs):
            fail("sitemap 에 llms.txt 항목이 남아 있음 (제외 대상)")
        for slug in SLUGS:
            for l2, hl, prefix in LANGS:
                u = treatment_url(slug, prefix)
                if u not in locs:
                    fail(f"sitemap 에 {u} 없음")
        for slug in GUIDE_SLUGS:
            for l2, hl, prefix in GUIDE_LANGS:
                u = guide_url(slug, prefix)
                if u not in locs:
                    fail(f"sitemap 에 {u} 없음")
            u0 = guide_url(slug, "")
            url_el = [el for el in root.findall(ns + "url") if el.find(ns + "loc").text == u0]
            if url_el:
                links = {e.get("hreflang"): e.get("href") for e in url_el[0].findall(xns + "link")}
                if links.get("ko") != guide_url(slug, "") or links.get("en") != guide_url(slug, "en/") or links.get("x-default") != guide_url(slug, ""):
                    fail(f"sitemap {u0}: 가이드 hreflang 불일치 ({links})")
        for l2, _, prefix in GUIDE_LANGS:
            u = BASE + prefix + "guides/"
            if u not in locs:
                fail(f"sitemap 에 {u} 없음")
        # 시술 URL 의 hreflang 링크 확인
        for url_el in root.findall(ns + "url"):
            loc = url_el.find(ns + "loc").text
            if "/treatments/" in loc:
                slug = loc.split("/treatments/")[1].strip("/")
                links = {e.get("hreflang"): e.get("href") for e in url_el.findall(xns + "link")}
                for l2, hl, prefix in LANGS:
                    if links.get(hl) != treatment_url(slug, prefix):
                        fail(f"sitemap {loc}: hreflang {hl} 불일치 ({links.get(hl)})")
                if links.get("x-default") != treatment_url(slug, ""):
                    fail(f"sitemap {loc}: hreflang x-default 불일치")
        lastmods = {e.text for e in root.iter(ns + "lastmod")}
        if lastmods != {LASTMOD}:
            fail(f"sitemap lastmod 불일치: {lastmods}")
        else:
            print(f"  sitemap lastmod {LASTMOD} OK")
    except ET.ParseError as e:
        fail(f"sitemap.xml 파싱 실패: {e}")
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    for u in (BASE + "en/", BASE + "ja/", BASE + "zh/", BASE + "ar/"):
        if u not in llms:
            fail(f"llms.txt 에 {u} 없음")
    for slug in SLUGS:
        for l2, hl, prefix in LANGS:
            u = treatment_url(slug, prefix)
            if u not in llms:
                fail(f"llms.txt 에 {u} 없음")
    if "llms.txt" in llms and all(treatment_url(s, p) in llms for s in SLUGS for _, _, p in LANGS):
        print("  llms.txt 시술 20 URL OK")
    for slug in GUIDE_SLUGS:
        for l2, hl, prefix in GUIDE_LANGS:
            u = guide_url(slug, prefix)
            if u not in llms:
                fail(f"llms.txt 에 {u} 없음")
    for l2, _, prefix in GUIDE_LANGS:
        u = BASE + prefix + "guides/"
        if u not in llms:
            fail(f"llms.txt 에 {u} 없음")
    for w in ("철산", "하안", "소하", "광명역", "부천", "시흥", "안산", "김포"):
        if w not in llms:
            fail(f"llms.txt 에 통원 지역 '{w}' 없음")
    if all(guide_url(s, p) in llms for s in GUIDE_SLUGS for _, _, p in GUIDE_LANGS):
        print("  llms.txt 가이드 6 URL OK")

    print("\n=== 6) robots.txt 중국 크롤러 ===")
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    for ua in ("Baiduspider", "Bytespider"):
        if ua not in robots:
            fail(f"robots.txt 에 {ua} 없음")
        else:
            print(f"  {ua}: 반영됨")

    print("\n=== 7) 공식 채널 링크·스레드·템블러 제거 확인 ===")
    OFFICIAL_CHANNELS = [
        "https://zeroincheon.tistory.com/",
        "https://zeroincheon.substack.com/",
        "https://velog.io/@zeroincheon",
        "https://real-trombone-e82.notion.site/442876b3ce12805db3fef5d26be4ae9c",
        "https://medium.com/@colbe.jh",
        "https://sites.google.com/view/zeroclinicincheon",
        "https://www.zeroclinic0.com/",
    ]
    all_pages = [p for _, p, _, _ in PAGES] + [p for _, _, _, p, _ in TREATMENTS] + \
                [p for _, _, _, p, _ in GUIDES] + [p for _, p, _ in GUIDE_HUBS]
    for path in all_pages:
        html = path.read_text(encoding="utf-8")
        low = html.lower()
        if "threads.com" in low or "tumblr.com" in low or "threads.net" in low or "dr_zeroincheon" in low:
            fail(f"{path.relative_to(ROOT)}: 스레드·템블러 링크 잔존")
        for u in OFFICIAL_CHANNELS:
            if u not in html:
                fail(f"{path.relative_to(ROOT)}: 공식 채널 링크 누락 ({u})")
    low_llms = llms.lower()
    if "threads.com" in low_llms or "tumblr.com" in low_llms or "threads.net" in low_llms or "dr_zeroincheon" in low_llms:
        fail("llms.txt: 스레드·템블러 링크 잔존")
    for u in OFFICIAL_CHANNELS:
        if u not in llms:
            fail(f"llms.txt: 공식 채널 링크 누락 ({u})")
    print(f"  공식 채널 {len(OFFICIAL_CHANNELS)}종 x 페이지 {len(all_pages)}개 + llms.txt, 스레드·템블러 0건 확인")

    print("\n=== 8) 2026-12-29 정비: 날짜·키워드·AI 메타·이미지·내부 링크 ===")
    AI_PATTERNS = ["AI 검색", "AI검색", "직답", "GEO", "AEO", "인용", "검색엔진", "생성형",
                   "AI search", "AI検索", "AI搜索", "ChatGPT", "Perplexity"]
    ko_paths = {p for k, p, _, _ in PAGES if k == "ko"} | \
               {p for _s, lang, _, p, _ in TREATMENTS if lang == "ko"} | \
               {p for _s, lang, _, p, _ in GUIDES if lang == "ko"} | {GUIDE_HUBS[0][1]}
    date_hits, ko_key_hits, ai_hits, img_hits = [], [], [], []
    for path in all_pages:
        html = path.read_text(encoding="utf-8")
        visible, _ld = page_texts(html)
        if re.search(r"20\d\d-\d\d-\d\d", visible):
            date_hits.append(str(path.relative_to(ROOT)))
        if path in ko_paths and "한국 " in visible:
            ko_key_hits.append(str(path.relative_to(ROOT)))
        for pat in AI_PATTERNS:
            if pat in html:
                ai_hits.append((str(path.relative_to(ROOT)), pat))
        if html.count("og:image") != 1 or html.count("twitter:image") != 1 or "assets/zero-clinic-logo-bg-wide.png" not in html or "assets/zero-clinic-logo-hires-square.png" not in html:
            img_hits.append(str(path.relative_to(ROOT)))
    print(f"  본문·푸터 노출 날짜(20xx-xx-xx) 잔여: {len(date_hits)}건")
    if date_hits:
        fail(f"노출 날짜 잔존: {date_hits[:5]}")
    print(f"  한국어 페이지 '한국 ' 키워드 잔여: {len(ko_key_hits)}건")
    if ko_key_hits:
        fail(f"한국어 페이지 '한국 ' 키워드 잔존: {ko_key_hits[:5]}")
    print(f"  전 HTML AI 인용 메타 문구 잔여: {len(ai_hits)}건")
    if ai_hits:
        fail(f"AI 메타 문구 잔존: {ai_hits[:5]}")
    print(f"  og:image·twitter:image: {len(img_hits)}건")
    if img_hits:
        fail(f"이미지 메타 발견: {img_hits[:5]}")
    for key, path, lang, url in PAGES:
        html = path.read_text(encoding="utf-8")
        bar = re.search(r'<nav class="langbar".*?</nav>', html, re.S)
        links = re.findall(r'hreflang="(ko|en|ja|zh-Hans|ar)"', bar.group(0)) if bar else []
        if links != ["ko", "en", "ja", "zh-Hans", "ar"]:
            fail(f"{key}: 상단 언어바 5개 언어 누락/순서 오류 ({links})")
        cm = re.search(r'<section id="compare">.*?\n  </section>', html, re.S)
        seg = cm.group(0) if cm else ""
        miss = [s for s in SLUGS if f'href="treatments/{s}/"' not in seg]
        if miss:
            fail(f"{key}: #compare 본문에 시술 상세 링크 누락 {miss}")
        n_detail = len(re.findall(r'<a class="detail-link" href="treatments/[a-z-]+/">', html))
        if n_detail < 6:
            fail(f"{key}: 중복 FAQ 상세 안내 보기 링크 부족 ({n_detail}개)")
    print("  허브 5곳: 상단 언어바 5개 언어(العربية 포함) OK, #compare → 시술 4페이지 링크 OK, FAQ 상세 링크 OK")
    for slug, lang, html_lang, path, url in TREATMENTS:
        html = path.read_text(encoding="utf-8")
        prefix = dict((l, p) for l, _, p in LANGS)[lang]
        hub_base = BASE + prefix
        cm = re.search(r'<section id="clinic">.*?</section>', html, re.S)
        fm = re.search(r'<section id="fee">.*?</section>', html, re.S)
        if not cm or "<table" in cm.group(0):
            fail(f"{slug}/{lang}: 위치·예약 섹션 요약화 안 됨(표 잔존/섹션 없음)")
        else:
            for need in (hub_base + "#hours", hub_base + "#location"):
                if need not in cm.group(0):
                    fail(f"{slug}/{lang}: 위치·예약 요약 누락 ({need})")
            if "032-435-3337" not in cm.group(0) and "+82-32-435-3337" not in cm.group(0):
                fail(f"{slug}/{lang}: 위치·예약 요약에 전화번호 누락")
        if not fm or "<table" in fm.group(0):
            fail(f"{slug}/{lang}: 비용 섹션 요약화 안 됨(표 잔존/섹션 없음)")
        elif hub_base + "#price" not in fm.group(0):
            fail(f"{slug}/{lang}: 비용 섹션 허브 링크 누락 ({hub_base}#price)")
    print("  시술 20페이지: 하단 진료시간·오시는 길·비용 표 제거 → 2~3줄 요약 + 허브 링크 OK")

    print("\n=== 9) hreflang 상호 대칭 전수 검사 (33페이지) ===")
    groups = []
    groups.append(("허브", [(k, hl, u, p) for k, p, hl, u in PAGES]))
    for slug in SLUGS:
        groups.append((f"시술/{slug}", [(lang, hl, u, p) for s, lang, hl, p, u in TREATMENTS if s == slug]))
    for slug in GUIDE_SLUGS:
        groups.append((f"가이드/{slug}", [(lang, hl, u, p) for s, lang, hl, p, u in GUIDES if s == slug]))
    groups.append(("가이드목록", [(lang, lang, u, p) for lang, p, u in GUIDE_HUBS]))
    total_links = 0
    asym = 0
    for gname, members in groups:
        for lang_key, hl, url, path in members:
            html = path.read_text(encoding="utf-8")
            links = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', html)
            total_links += len(links)
            d = {}
            for k, v in links:
                if k in d:
                    fail(f"hreflang 중복 {gname} {path.relative_to(ROOT)}: {k}")
                    asym += 1
                d[k] = v
            for _lk, hl2, u2, _p2 in members:
                if d.get(hl2) != u2:
                    fail(f"hreflang 비대칭 {gname} {path.relative_to(ROOT)}: {hl2} → {d.get(hl2)} (기대 {u2})")
                    asym += 1
            if d.get("x-default") != members[0][2]:
                fail(f"hreflang x-default 오류 {gname} {path.relative_to(ROOT)}: {d.get('x-default')}")
                asym += 1
            expected = {hl2 for _lk, hl2, _u, _p in members} | {"x-default"}
            for k in d:
                if k not in expected:
                    fail(f"hreflang 불필요 항목 {gname} {path.relative_to(ROOT)}: {k}")
                    asym += 1
        sample = members[0]
        print(f"  {gname}: {len(members)}페이지 x {len(members) + 1}hreflang "
              f"({', '.join(m[1] for m in members)}, x-default) 대칭 OK")
    print(f"  hreflang 링크 총 {total_links}개, 비대칭·누락 {asym}건")

    print("\n=== 10) JSON-LD 무결성·직전 개선 유지 확인 ===")
    ld_errors = 0
    clinic_nodes, sameas_sets = [], set()
    procedure_count = 0
    for path in all_pages:
        html = path.read_text(encoding="utf-8")
        for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                d = json.loads(b)
            except json.JSONDecodeError as e:
                ld_errors += 1
                fail(f"JSON-LD 파싱 실패 {path.relative_to(ROOT)}: {e}")
                continue
            if d.get("@type") == "MedicalClinic":
                clinic_nodes.append((path, d))
                sameas_sets.add(tuple(d.get("sameAs", [])))
            if d.get("@type") == "MedicalProcedure":
                procedure_count += 1
            if d.get("@type") == "FAQPage" and "dateModified" not in d:
                fail(f"FAQPage dateModified 누락: {path.relative_to(ROOT)}")
    print(f"  JSON-LD 문법 오류 {ld_errors}건")
    spec_ok = sum(1 for _p, d in clinic_nodes if d.get("medicalSpecialty") == ["DietNutrition", "Dermatology"])
    print(f"  MedicalClinic {spec_ok}/{len(clinic_nodes)} medicalSpecialty, MedicalProcedure {procedure_count}")
    if spec_ok != len(clinic_nodes) or len(clinic_nodes) != 31:
        fail(f"MedicalClinic medicalSpecialty/개수 불일치 ({spec_ok}/{len(clinic_nodes)})")
    if len(sameas_sets) != 5 or any(len(s) != 18 for s in sameas_sets):
        fail(f"sameAs 불일치 ({len(sameas_sets)}종, {[len(s) for s in sameas_sets]})")
    else:
        print("  sameAs 18개 전 페이지 통일 OK")
    ko_clinic = [d for p, d in clinic_nodes if p == PAGES[0][1]]
    expect_alt = ["제로의원 인천", "제로클리닉의원 인천", "제로클리닉 인천", "Zero Clinic Incheon"]
    if not ko_clinic or ko_clinic[0].get("alternateName") != expect_alt:
        fail(f"한국어 메인 alternateName 불일치 ({ko_clinic[0].get('alternateName') if ko_clinic else None})")
    else:
        print("  한국어 메인 alternateName 4개 유지 OK")

    print("\n=== 11) 미색인 점검 대상 2 URL: sitemap·canonical·robots ===")
    sm_root = ET.parse(ROOT / "sitemap.xml").getroot()
    sm_locs = [e.text for e in sm_root.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
    for u in (BASE + "treatments/fat-dissolving/", BASE + "treatments/onda-lifting/"):
        p = ROOT / u[len(BASE):] / "index.html"
        html = p.read_text(encoding="utf-8")
        in_sm = u in sm_locs
        can = re.search(r'<link rel="canonical" href="([^"]+)">', html)
        rob = re.search(r'<meta name="robots" content="([^"]+)">', html)
        can_ok = bool(can) and can.group(1) == u
        rob_val = rob.group(1) if rob else ""
        print(f"  {u}: sitemap={'포함' if in_sm else '없음'}, canonical={'일치' if can_ok else '불일치'}, "
              f"robots='{rob_val}'")
        if not in_sm:
            fail(f"sitemap 누락: {u}")
        if not can_ok:
            fail(f"canonical 불일치: {u}")
        if "noindex" in rob_val.lower() or "index" not in rob_val:
            fail(f"robots 메타 이상: {u} ({rob_val})")

    print("\n=== 12) 2026-12-25 후속: 메인 41문항·제목·가이드 티스토리·뱃지 중복 ===")
    ko_hub = PAGES[0][1].read_text(encoding="utf-8")
    tm = re.search(r"<title>(.*?)</title>", ko_hub, re.S)
    title_text = unescape(tm.group(1)) if tm else ""
    print(f"  한국어 메인 title {len(title_text)}자: {title_text}")
    if not (35 <= len(title_text) <= 45):
        fail(f"한국어 메인 title 길이 범위 밖 ({len(title_text)}자)")
    for attr in ('property="og:title"', 'name="twitter:title"'):
        mm = re.search(r'<meta ' + attr + r' content="([^"]*)"', ko_hub)
        if not mm or not tm or mm.group(1) != tm.group(1):
            fail(f"한국어 메인 {attr} 가 title과 불일치")
    ko_faq = None
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', ko_hub, re.S):
        d = json.loads(b)
        if d.get("@type") == "FAQPage":
            ko_faq = d
    q39 = ko_faq["mainEntity"][38] if ko_faq and len(ko_faq["mainEntity"])>38 else None
    if not ko_faq or len(ko_faq["mainEntity"]) != 41 or not q39 or "부천·김포·시흥·안산에서 인천 다이어트의원" not in q39["name"]:
        fail("한국어 메인 FAQ 41번 문항 확인 실패")
    else:
        print(f"  한국어 메인 FAQ {len(ko_faq['mainEntity'])}문항, 39번: {q39['name']}")
    ko_all = [p for k, p, _, _ in PAGES if k == "ko"] + \
             [p for _s, lang, _, p, _ in TREATMENTS if lang == "ko"] + \
             [p for _s, lang, _, p, _ in GUIDES if lang == "ko"] + [GUIDE_HUBS[0][1]]
    residual = []
    for path in ko_all:
        t = path.read_text(encoding="utf-8")
        for pat in ("24문항", "25문항", "26문항", "30문항", "35문항", "30가지", "25가지", "24가지", "26가지", "35가지"):
            if pat in t:
                residual.append((str(path.relative_to(ROOT)), pat))
    print(f"  한국어 페이지 24~35문항·24~35가지 잔여: {len(residual)}건")
    if residual:
        fail(f"문항 수 표기 잔여: {residual[:5]}")
    guide_missing = []
    for path in [p for _s, _l, _h, p, _u in GUIDES] + [p for _l, p, _u in GUIDE_HUBS]:
        t = path.read_text(encoding="utf-8")
        if not re.search(r"<a href=['\"]https://zeroincheon\.tistory\.com/['\"]", t):
            guide_missing.append(str(path.relative_to(ROOT)))
    print(f"  가이드 8페이지 하단 티스토리 링크 누락: {len(guide_missing)}건")
    if guide_missing:
        fail(f"가이드 티스토리 링크 누락: {guide_missing[:5]}")
    for slug, lang, _hl, path, _u in TREATMENTS:
        if lang != "ko":
            continue
        t = path.read_text(encoding="utf-8")
        em = re.search(r'<span class="eyebrow">(.*?)</span>', t)
        n = em.group(1).count("인천 구월동") if em else 0
        if n != 1:
            fail(f"한국어 시술 뱃지 '인천 구월동' 개수 이상: {slug} ({n}회)")
    print("  한국어 시술 4페이지 상단 뱃지 '인천 구월동' 1회씩 OK")

    # 병원명 같은 이름 반복 금지 (핵심요약·소개문·Q22·가이드·생성기·llms)
    dup_name = "제로의원 인천"
    dup_pats = (dup_name + "(" + dup_name, dup_name + " · " + dup_name, dup_name + " (" + dup_name)
    dup_hits = [str(q.relative_to(ROOT)) for q in ROOT.rglob("*") if q.is_file() and q.suffix in {".html", ".txt", ".md", ".py"} and ".git" not in q.parts and q.name != "check_multilang.py" and any(pat in q.read_text(encoding="utf-8", errors="ignore") for pat in dup_pats)]
    print(f"  병원명 같은 이름 반복: {len(dup_hits)}건")
    if dup_hits:
        fail(f"병원명 같은 이름 반복 잔여: {dup_hits[:5]}")
    if "제로의원 인천 (제로클리닉의원 인천 · 제로클리닉 인천 · Zero Clinic Incheon)" not in (ROOT / "index.html").read_text(encoding="utf-8"):
        fail("핵심요약 병원명 괄호 표기 누락")
    print("\n=== 결과 ===")
    if problems:
        print(f"FAIL — 문제 {len(problems)}건")
        return 1
    print("PASS — 금액 0건, 금지 표현 0건, 허브·시술 20·가이드 6페이지 hreflang·canonical OK, "
          "FAQ 문장 100% 일치, sitemap·llms.txt 반영, 노출 날짜·한국 키워드·AI 메타·이미지 0건, hreflang 대칭 33/33")
    return 0


if __name__ == "__main__":
    sys.exit(main())
