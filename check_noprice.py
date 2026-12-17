#!/usr/bin/env python3
"""제로의원 인천점 FAQ 페이지 가격 표기 0건 검증 + FAQ JSON-LD/화면 문장 일치 검증."""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# 금액으로 읽힐 수 있는 패턴: 숫자(콤마/소수 허용) + 통화 단위
AMOUNT_PATTERNS = [
    ("원/만원/천원", re.compile(r"\d[\d,]*(?:\.\d+)?\s*(?:만\s*원|만원|천\s*원|천원|원)")),
    ("만/천 단독", re.compile(r"\d[\d,]*(?:\.\d+)?\s*(?:만\s*줄|만|천)(?!\s*원)")),
    ("₩/KRW", re.compile(r"[₩￦]|KRW\s*\d|\d\s*KRW")),
    ("가격·금액·수가·할인 단어", re.compile(r"가격|금액|수가|할인가|이벤트가")),
]


def scan_text(text: str, label: str):
    hits = []
    for name, pat in AMOUNT_PATTERNS:
        for m in pat.finditer(text):
            line = text[: m.start()].count("\n") + 1
            snippet = text[max(0, m.start() - 30): m.end() + 30].replace("\n", " ")
            hits.append((name, line, m.group(0), snippet))
    print(f"[{label}] 금액 패턴 검사: {len(hits)}건")
    for name, line, tok, snippet in hits:
        print(f"  - {name} line {line}: '{tok}' … {snippet}")
    return hits


class VisibleText(HTMLParser):
    """<script>/<style> 제외한 화면 텍스트와 .qa 블록별 (질문, 답변) 추출."""

    def __init__(self):
        super().__init__()
        self.stack = []
        self.skip_depth = 0
        self.chunks = []
        self.qa = []
        self.cur = None
        self.mode = None  # 'q' | 'a'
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
        else:
            self.chunks.append(data)


def main():
    html_path = ROOT / "index.html"
    html = html_path.read_text(encoding="utf-8")
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")

    print("=== 1) 금액 패턴 스캔 ===")
    hits = scan_text(html, "index.html")
    hits += scan_text(llms, "llms.txt")

    print("\n=== 2) FAQ JSON-LD ↔ 화면 문장 일치 검증 ===")
    blocks = re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    faq = None
    for b in blocks:
        data = json.loads(b)
        if data.get("@type") == "FAQPage":
            faq = data
    assert faq is not None, "FAQPage JSON-LD 없음"
    ld_pairs = [(q["name"], q["acceptedAnswer"]["text"])
                for q in faq["mainEntity"]]

    parser = VisibleText()
    parser.feed(html)
    visible_pairs = [(q["q"], q["a"]) for q in parser.qa]

    print(f"JSON-LD 문항 {len(ld_pairs)}건 / 화면 문항 {len(visible_pairs)}건")
    mismatch = 0
    if len(ld_pairs) != len(visible_pairs):
        print("  !! 문항 수 불일치")
        mismatch += 1
    for i, ((lq, la), (vq, va)) in enumerate(zip(ld_pairs, visible_pairs), 1):
        if lq != vq:
            print(f"  [{i}] 질문 불일치\n     LD: {lq}\n     화면: {vq}")
            mismatch += 1
        if la != va:
            print(f"  [{i}] 답변 불일치 ({vq})\n     LD: {la}\n     화면: {va}")
            mismatch += 1
    if mismatch == 0:
        print("  → 질문·답변 100% 일치")

    print("\n=== 3) JSON-LD 유효성 ===")
    for i, b in enumerate(blocks, 1):
        data = json.loads(b)
        print(f"  블록{i}: {data.get('@type')} OK")

    print("\n=== 4) 전화 문의 안내 존재 확인 ===")
    print(f"  index.html '032-435-3337' 등장: {html.count('032-435-3337')}회")
    print(f"  index.html '전화 문의' 등장: {html.count('전화 문의')}회")
    print(f"  llms.txt '032-435-3337' 등장: {llms.count('032-435-3337')}회")
    print(f"  llms.txt '전화 문의' 등장: {llms.count('전화 문의')}회")

    ok = (len(hits) == 0 and mismatch == 0)
    print("\n결과:", "PASS (금액 0건, FAQ 일치)" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
