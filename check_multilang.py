#!/usr/bin/env python3
"""제로의원 인천점 FAQ 다국어(ko/en/ja/zh) 검증 스크립트.

검사 항목
 1) 금액 표기 0건 (모든 언어 페이지 + llms.txt)
 2) 금지 표현·오정보 0건 (지방흡입/liposuction/脂肪吸引/吸脂 등, 김남백, 원장 직접 상담, 옛 예약 주소)
 3) hreflang 5종 + canonical + html lang
 4) 언어 전환 링크 4개
 5) FAQ JSON-LD ↔ 화면 문장 100% 일치 (16문항)
 6) JSON-LD 블록 유효성 (MedicalClinic + FAQPage)
 7) sitemap.xml / llms.txt 에 다국어 URL 반영
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "https://colbejh-ctrl.github.io/zeroincheon-faq/"

PAGES = [
    ("ko", ROOT / "index.html", "ko", BASE),
    ("en", ROOT / "en" / "index.html", "en", BASE + "en/"),
    ("ja", ROOT / "ja" / "index.html", "ja", BASE + "ja/"),
    ("zh", ROOT / "zh" / "index.html", "zh-Hans", BASE + "zh/"),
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

FORBIDDEN = [
    ("김남백", re.compile(r"김남백")),
    ("지방흡입", re.compile(r"지방흡입")),
    ("liposuction(영문)", re.compile(r"liposuction|lipoplasty|fat suction", re.I)),
    ("脂肪吸引(일문)", re.compile(r"脂肪吸引")),
    ("吸脂/抽脂(중문)", re.compile(r"吸脂|抽脂")),
    ("원장 직접 상담", re.compile(r"원장\s*직접\s*상담")),
    ("director direct consultation(영문)", re.compile(r"direct(?:ly)? (?:with|to) (?:the )?(?:director|doctor)", re.I)),
    ("院長直接/院长直接", re.compile(r"院長直接|院长直接")),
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


def main():
    problems = []

    def fail(msg):
        problems.append(msg)
        print("  !! " + msg)

    print("=== 1) 금액 패턴 스캔 (4개 페이지 화면·JSON-LD + llms.txt) ===")
    amount_hits = []
    scan_amounts((ROOT / "llms.txt").read_text(encoding="utf-8"), "llms.txt", amount_hits)
    for key, path, lang, url in PAGES:
        visible, ld_text = page_texts(path.read_text(encoding="utf-8"))
        scan_amounts(visible, f"{key} 화면", amount_hits)
        scan_amounts(ld_text, f"{key} JSON-LD", amount_hits)
    for label, name, line, tok, snippet in amount_hits:
        print(f"  - {label} [{name}] line {line}: '{tok}' … {snippet}")
    print(f"  총 {len(amount_hits)}건")
    if amount_hits:
        fail("금액 표기 발견")

    print("\n=== 2) 금지 표현·오정보 스캔 ===")
    forbidden_hits = []
    files = [("llms.txt", ROOT / "llms.txt")] + [(f"{k}/index.html", p) for k, p, _, _ in PAGES]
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

    print("\n=== 3) hreflang / canonical / html lang ===")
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
                           ("zh-Hans", BASE + "zh/"), ("x-default", BASE)):
            got = re.findall(r'<link rel="alternate" hreflang="' + re.escape(hl) + r'" href="([^"]+)"', html)
            if len(got) != 1 or got[0] != expect:
                fail(f"{key}: hreflang {hl} 불일치 ({got})")
        switcher = re.findall(r'hreflang="(ko|en|ja|zh-Hans)"[^>]*>', html)
        if len(switcher) < 8:
            fail(f"{key}: 언어 전환 링크 부족 ({len(switcher)}개, 상단·하단 각 4개 필요)")
        else:
            print(f"  {key}: 언어 전환 링크 {len(switcher)}개 OK")

    print("\n=== 4) FAQ JSON-LD ↔ 화면 문장 일치 ===")
    for key, path, lang, url in PAGES:
        html = path.read_text(encoding="utf-8")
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
            continue
        if "MedicalClinic" not in types or "FAQPage" not in types:
            fail(f"{key}: MedicalClinic/FAQPage JSON-LD 누락")
            continue
        ld_pairs = [(q["name"], q["acceptedAnswer"]["text"]) for q in faq["mainEntity"]]
        parser = VisibleText()
        parser.feed(html)
        visible_pairs = [(q["q"], q["a"]) for q in parser.qa]
        print(f"    JSON-LD {len(ld_pairs)}문항 / 화면 {len(visible_pairs)}문항")
        before = len(problems)
        if len(ld_pairs) != len(visible_pairs):
            fail(f"{key}: 문항 수 불일치")
        for i, ((lq, la), (vq, va)) in enumerate(zip(ld_pairs, visible_pairs), 1):
            if lq != vq:
                fail(f"{key} [{i}] 질문 불일치\n     LD: {lq}\n     화면: {vq}")
            if la != va:
                fail(f"{key} [{i}] 답변 불일치 ({vq})\n     LD: {la}\n     화면: {va}")
        if len(ld_pairs) == 16 and len(visible_pairs) == 16 and len(problems) == before:
            print("    → 질문·답변 100% 일치")

    print("\n=== 5) sitemap.xml / llms.txt 다국어 URL ===")
    try:
        root = ET.parse(ROOT / "sitemap.xml").getroot()
        locs = [e.text for e in root.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
        print(f"  sitemap URL {len(locs)}건: {locs}")
        for u in (BASE, BASE + "en/", BASE + "ja/", BASE + "zh/", BASE + "llms.txt"):
            if u not in locs:
                fail(f"sitemap 에 {u} 없음")
        lastmods = {e.text for e in root.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}lastmod")}
        if lastmods != {"2026-12-17"}:
            fail(f"sitemap lastmod 불일치: {lastmods}")
    except ET.ParseError as e:
        fail(f"sitemap.xml 파싱 실패: {e}")
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    for u in (BASE + "en/", BASE + "ja/", BASE + "zh/"):
        if u not in llms:
            fail(f"llms.txt 에 {u} 없음")

    print("\n=== 6) robots.txt 중국 크롤러 ===")
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    for ua in ("Baiduspider", "Bytespider"):
        if ua not in robots:
            fail(f"robots.txt 에 {ua} 없음")
        else:
            print(f"  {ua}: 반영됨")

    print("\n=== 결과 ===")
    if problems:
        print(f"FAIL — 문제 {len(problems)}건")
        return 1
    print("PASS — 금액 0건, 금지 표현 0건, hreflang·canonical OK, FAQ 문장 100% 일치, sitemap·llms.txt 반영")
    return 0


if __name__ == "__main__":
    sys.exit(main())
