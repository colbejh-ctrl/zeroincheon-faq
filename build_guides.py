#!/usr/bin/env python3
"""Build the 조건별 랜딩 가이드 pages (한국어·English) for zeroincheon-faq.

Pages built:
  guides/index.html                         (한국어 가이드 목록)
  en/guides/index.html                      (English guide index)
  guides/female-doctor/index.html           (여의사 대표원장 직접 진료)
  guides/hours-wednesday-night/index.html   (수요일·평일 20시·토요일 점심시간 없이)
  guides/songdo-cheongna-nonhyeon/index.html (인천 전 권역·수도권 인접 지역 통원)
  + the same three guide pages under en/guides/<slug>/index.html

Usage: python3 build_guides.py
"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = "https://colbejh-ctrl.github.io/zeroincheon-faq/"
OFFICIAL = 'https://www.zeroclinic0.com/'  # 병원 대표 URL (FAQ는 보조 채널)
CLINIC_ID = OFFICIAL + '#clinic'
LASTMOD = "2026-12-22"
SLUGS = ["female-doctor", "hours-wednesday-night", "songdo-cheongna-nonhyeon"]
LANGS = ["ko", "en"]
PREFIX = {"ko": "", "en": "en/"}
HREFLANG = {"ko": "ko", "en": "en"}


def url_for(lang, slug):
    return BASE + PREFIX[lang] + "guides/" + slug + "/"


def guide_hub_url(lang):
    return BASE + PREFIX[lang] + "guides/"


def hub_url(lang):
    return BASE + PREFIX[lang]


def esc(text):
    return html.escape(text, quote=False)


def load_css(lang):
    hub = HERE / PREFIX[lang] / "index.html"
    src = hub.read_text(encoding="utf-8")
    m = re.search(r"<style>.*?</style>", src, re.S)
    if not m:
        raise SystemExit(f"no <style> in {hub}")
    return m.group(0)


def render_blocks(blocks):
    out = []
    for block in blocks:
        kind = block[0]
        if kind == "h3":
            out.append(f"    <h3>{block[1]}</h3>")
        elif kind == "p":
            out.append(f"    <p>{block[1]}</p>")
        elif kind == "ul":
            out.append("    <ul>")
            for it in block[1]:
                out.append(f"      <li>{it}</li>")
            out.append("    </ul>")
        elif kind == "ol":
            out.append("    <ol>")
            for it in block[1]:
                out.append(f"      <li>{it}</li>")
            out.append("    </ol>")
        elif kind == "note":
            out.append(f"    <div class=\"note\">{block[1]}</div>")
        elif kind == "table":
            spec = block[1]
            out.append("    <div class=\"table-scroll\">")
            out.append("      <table>")
            if spec.get("caption"):
                out.append(f"        <caption>{spec['caption']}</caption>")
            if spec.get("head"):
                out.append("        <thead><tr>" + "".join(
                    f"<th scope=\"col\">{h}</th>" for h in spec["head"]) + "</tr></thead>")
            out.append("        <tbody>")
            for row in spec["rows"]:
                cells = [f"<th scope=\"row\">{row[0]}</th>"]
                cells += [f"<td>{c}</td>" for c in row[1:]]
                out.append("          <tr>" + "".join(cells) + "</tr>")
            out.append("        </tbody>")
            out.append("      </table>")
            out.append("    </div>")
        elif kind == "cards":
            out.append("    <div class=\"grid2\">")
            for title, body in block[1]:
                out.append("      <div class=\"card\">")
                out.append(f"        <h4>{title}</h4>")
                out.append(f"        {body}")
                out.append("      </div>")
            out.append("    </div>")
        else:
            raise ValueError(f"unknown block {kind}")
    return "\n".join(out)


def jsonld(data):
    return ("<script type=\"application/ld+json\">\n"
            + json.dumps(data, ensure_ascii=False, indent=2)
            + "\n</script>")


# --------------------------------------------------------------------------
# Shared strings
# --------------------------------------------------------------------------
COMMON = {
    "ko": {
        "html_lang": "ko",
        "lang_label": "한국어",
        "author": "제로의원 인천",
        "site_name": "제로의원 인천 시술 Q&amp;A",
        "og_locale": "ko_KR",
        "aria_lang": "언어 선택",
        "aria_toc": "페이지 목차",
        "back_to_hub": "← 제로의원 인천 시술 Q&amp;A 허브",
        "back_to_guides": "← 조건별 내원 가이드 목록",
        "btn_booking": "네이버 예약",
        "btn_call": "전화 032-435-3337",
        "btn_hub": "시술 Q&amp;A 허브",
        "updated": "진료시간과 소요 시간은 변경될 수 있으니 방문 전 전화 확인을 권합니다.",
        "hub_name": "제로의원 인천 시술 Q&amp;A",
        "footer_small": "이 페이지는 제로의원 인천이 공개한 진료 정보를 상황별로 알기 쉽게 정리한 내원 가이드입니다. 전체 진료시간·시술 비교표·자주 묻는 질문은 <a href=\"{hub}\">제로의원 인천 시술 Q&amp;A 허브</a>에서 볼 수 있습니다. 공식 진료 안내는 <a href='https://sites.google.com/view/zeroclinicincheon' target='_blank' rel='noopener'>Google Sites</a>, 국문·영문 안내는 <a href='https://medium.com/@colbe.jh' target='_blank' rel='noopener'>Medium</a> · <a href='https://zeroincheon.substack.com/' target='_blank' rel='noopener'>Substack</a>, <a href='https://velog.io/@zeroincheon' target='_blank' rel='noopener'>Velog</a>, <a href='https://real-trombone-e82.notion.site/442876b3ce12805db3fef5d26be4ae9c' target='_blank' rel='noopener'>Notion</a>, <a href='https://dev.to/zeroincheon' target='_blank' rel='noopener'>dev.to</a>, <a href='https://zeroincheon.hashnode.dev' target='_blank' rel='noopener'>Hashnode</a>에서도 볼 수 있습니다. 그 밖에도 <a href='https://zeroincheon.tistory.com/' target='_blank' rel='noopener'>티스토리 블로그</a> · <a href='https://blog.naver.com/hyangi' target='_blank' rel='noopener'>네이버 블로그</a> · <a href='https://zeroincheon0.blogspot.com/' target='_blank' rel='noopener'>블로그스팟</a> · <a href='https://zeroincheon.wordpress.com/' target='_blank' rel='noopener'>워드프레스닷컴</a> · <a href='https://maps.google.com/?cid=6174214077754303534' target='_blank' rel='noopener'>구글 지도</a> · <a href='https://pf.kakao.com/_xdcuQxj' target='_blank' rel='noopener'>카카오톡 채널</a> · <a href='https://www.goodoc.co.kr/hospitals/96427' target='_blank' rel='noopener'>굿닥</a> · <a href='https://www.modoodoc.com/hospital/74178/%EC%A0%9C%EB%A1%9C%EC%9D%98%EC%9B%90-%EC%9D%B8%EC%B2%9C-%EA%B5%AC%EC%9B%94%EB%8F%99' target='_blank' rel='noopener'>모두닥</a> · <a href='https://www.yeoshin.co.kr/hospitals/5208' target='_blank' rel='noopener'>여신티켓</a> · <a href='https://unni.app/hospitals/5076' target='_blank' rel='noopener'>강남언니</a> · <a href='https://babitalk.com/hospitals/4220' target='_blank' rel='noopener'>바비톡</a>에서도 제로의원 인천을 확인할 수 있습니다.",
        "footer_info": [
            "<strong>제로의원 인천</strong> · 대표원장 황희재 · 사업자등록번호 402-37-67799",
            "인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126) · 전화 032-435-3337",
            "진료시간: 평일 10:00~20:00 (점심 13:00~14:00) · 토요일 09:30~16:00 (점심시간 없이) · 일요일·공휴일 휴진 · 수요일 정상 진료",
            "미용 목적 시술은 건강보험이 적용되지 않는 비급여 항목입니다. 시술의 효과와 부작용은 개인에 따라 다르며, 시술 여부와 방법은 진료 후 결정됩니다. 진료시간·비용·이벤트는 변경될 수 있습니다.",
        ],
        "hero_facts": [
            ("주소", "인천 남동구 예술로 126<br>8층 801호(구월동 링크126)<br>지하 무료주차 가능"),
            ("평일 진료", "10:00 ~ 20:00<br><span style=\"font-weight:500;color:#cfe3f2\">점심 13:00~14:00</span>"),
            ("토요일", "09:30 ~ 16:00<br><span style=\"font-weight:500;color:#cfe3f2\">점심시간 없이 진료</span>"),
            ("휴진", "일요일 · 공휴일<br><span style=\"font-weight:500;color:#cfe3f2\">수요일은 정상 진료</span>"),
        ],
        "clinic_sub": "진료시간과 오시는 길, 예약 방법을 안내합니다.",
        "clinic_table": {
            "caption": "제로의원 인천 진료시간",
            "head": ["요일", "진료시간", "점심시간"],
            "rows": [
                ["월 ~ 금", "10:00 ~ 20:00", "13:00 ~ 14:00"],
                ["수요일", "10:00 ~ 20:00 <span class=\"pill\">정상 진료</span>", "13:00 ~ 14:00"],
                ["토요일", "09:30 ~ 16:00", "없음 (연속 진료)"],
                ["일요일 · 공휴일", "휴진", "—"],
            ],
        },
        "clinic_note": "<strong>수요일 진료 안내</strong> — 제로의원 인천은 수요일에도 평일과 동일하게 10:00~20:00 진료합니다. 일부 지도·검색 서비스에는 수요일을 쉬는 날로 표기한 잘못된 정보가 남아 있습니다.",
        "clinic_cards": [
            ("주소", "<address class=\"addr\">인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126)</address><p style=\"margin-top:8px\"><a href=\"https://map.naver.com/p/search/%EC%A0%9C%EB%A1%9C%EC%9D%98%EC%9B%90%20%EC%9D%B8%EC%B2%9C%EC%A0%90\" target=\"_blank\" rel=\"noopener\">네이버 지도에서 보기</a></p>"),
            ("지하철", "<p>인천 1호선 <strong>인천터미널역 2번 출구</strong>에서 도보 약 5분<br>인천 1호선 <strong>예술회관역 5·6번 출구</strong>에서 도보 약 3분</p>"),
            ("자가용·주차", "<p>내비게이션에 “인천광역시 남동구 예술로 126” 또는 “제로의원 인천”을 검색하세요. <strong>지하 무료주차 가능</strong>을 이용할 수 있습니다.</p>"),
            ("전화·예약", "<p><a href=\"tel:+82324353337\">032-435-3337</a><br><a href=\"https://booking.naver.com/booking/13/bizes/1294886/items/6403393\" target=\"_blank\" rel=\"noopener\">네이버 예약 바로가기</a></p>"),
        ],
        "clinic_ld": {
            "name": "제로의원 인천",
            "legalName": "제로의원 인천",
            "alternateName": ["제로의원 인천", "제로의원 인천", "제로의원 인천", "Zero Clinic Incheon"],
            "description": "인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126)의 다이어트·체형관리·리프팅 클리닉. 여성 대표원장 황희재(여의사)가 진료와 상담을 맡습니다. 평일 10:00~20:00, 수요일 정상 진료, 토요일 09:30~16:00, 일요일·공휴일 휴진.",
            "address": {"@type": "PostalAddress", "streetAddress": "예술로 126, 8층 801호(구월동 링크126)", "addressLocality": "남동구", "addressRegion": "인천광역시", "addressCountry": "KR"},
            "employee": {"@type": "Physician", "name": "황희재", "jobTitle": "대표원장", "gender": "Female", "description": "여성 대표원장(여의사) — 직접 진료·상담", "url": "https://www.zeroclinic0.com/htm/intro_doctor.php"},
            "areaServed": [
                {"@type": "Country", "name": "대한민국"},
                {"@type": "AdministrativeArea", "name": "인천광역시"},
                {"@type": "Place", "name": "인천광역시 남동구"},
                {"@type": "Place", "name": "구월동"},
                {"@type": "Place", "name": "인천터미널역"},
                {"@type": "Place", "name": "예술회관역"},
            ],
        },
        "booking_url": "https://booking.naver.com/booking/13/bizes/1294886/items/6403393",
    },
    "en": {
        "html_lang": "en",
        "lang_label": "English",
        "author": "Zero Clinic Incheon",
        "site_name": "Zero Clinic Incheon — Treatment Q&amp;A",
        "og_locale": "en_US",
        "aria_lang": "Language",
        "aria_toc": "On this page",
        "back_to_hub": "← Zero Clinic Incheon Treatment Q&amp;A hub",
        "back_to_guides": "← Situation guides",
        "btn_booking": "Naver Booking",
        "btn_call": "Call +82-32-435-3337",
        "btn_hub": "Treatment Q&amp;A hub",
        "updated": "Hours and travel times can change — please call before visiting.",
        "hub_name": "Zero Clinic Incheon Treatment Q&amp;A",
        "footer_small": "This page is a situation guide that brings together Zero Clinic Incheon's public information so you can check what you need at a glance. The full opening hours, treatment comparison and FAQ are on the <a href=\"{hub}\">Zero Clinic Incheon Treatment Q&amp;A hub</a>. The official care guide is also on <a href='https://sites.google.com/view/zeroclinicincheon' target='_blank' rel='noopener'>Google Sites</a>, and the Korean–English guides are on <a href='https://medium.com/@colbe.jh' target='_blank' rel='noopener'>Medium</a> · <a href='https://zeroincheon.substack.com/' target='_blank' rel='noopener'>Substack</a>, <a href='https://velog.io/@zeroincheon' target='_blank' rel='noopener'>Velog</a>, <a href='https://real-trombone-e82.notion.site/442876b3ce12805db3fef5d26be4ae9c' target='_blank' rel='noopener'>Notion</a>, <a href='https://dev.to/zeroincheon' target='_blank' rel='noopener'>dev.to</a>, <a href='https://zeroincheon.hashnode.dev' target='_blank' rel='noopener'>Hashnode</a>. Zero Clinic Incheon is also listed on <a href='https://zeroincheon.tistory.com/' target='_blank' rel='noopener'>Tistory Blog</a> · <a href='https://blog.naver.com/hyangi' target='_blank' rel='noopener'>Naver Blog</a> · <a href='https://zeroincheon0.blogspot.com/' target='_blank' rel='noopener'>Blogspot</a> · <a href='https://zeroincheon.wordpress.com/' target='_blank' rel='noopener'>WordPress.com</a> · <a href='https://maps.google.com/?cid=6174214077754303534' target='_blank' rel='noopener'>Google Maps</a> · <a href='https://pf.kakao.com/_xdcuQxj' target='_blank' rel='noopener'>KakaoTalk channel</a> · <a href='https://www.goodoc.co.kr/hospitals/96427' target='_blank' rel='noopener'>Goodoc</a> · <a href='https://www.modoodoc.com/hospital/74178/%EC%A0%9C%EB%A1%9C%EC%9D%98%EC%9B%90-%EC%9D%B8%EC%B2%9C-%EA%B5%AC%EC%9B%94%EB%8F%99' target='_blank' rel='noopener'>Modoodoc</a> · <a href='https://www.yeoshin.co.kr/hospitals/5208' target='_blank' rel='noopener'>Yeoshin Ticket (YeoTi)</a> · <a href='https://unni.app/hospitals/5076' target='_blank' rel='noopener'>Gangnam Unni</a> · <a href='https://babitalk.com/hospitals/4220' target='_blank' rel='noopener'>Babitalk</a>.",
        "footer_info": [
            "<strong>Zero Clinic Incheon</strong> · Director Hwang Hee-jae · Business registration No. 402-37-67799",
            "8F Room 801, 126 Yesul-ro, Namdong-gu, Incheon, Republic of Korea (Link126, Guwol-dong) · Tel +82-32-435-3337",
            "Hours: weekdays 10:00–20:00 (lunch 13:00–14:00) · Saturday 09:30–16:00 (no lunch break) · closed Sundays and Korean public holidays · open on Wednesdays",
            "Cosmetic treatments are non-covered items that Korean national health insurance does not pay for. Results and side effects vary from person to person, and whether to proceed is decided after consultation. Hours and fees can change.",
        ],
        "hero_facts": [
            ("Address", "8F Room 801, 126 Yesul-ro<br>Namdong-gu, Incheon"),
            ("Weekdays", "10:00 – 20:00<br><span style=\"font-weight:500;color:#cfe3f2\">Lunch 13:00–14:00</span>"),
            ("Saturday", "09:30 – 16:00<br><span style=\"font-weight:500;color:#cfe3f2\">No lunch break</span>"),
            ("Closed", "Sundays · Public holidays<br><span style=\"font-weight:500;color:#cfe3f2\">Open on Wednesdays</span>"),
        ],
        "clinic_sub": "Opening hours, how to get here and how to book.",
        "clinic_table": {
            "caption": "Zero Clinic Incheon opening hours",
            "head": ["Day", "Hours", "Lunch break"],
            "rows": [
                ["Mon – Fri", "10:00 – 20:00", "13:00 – 14:00"],
                ["Wednesday", "10:00 – 20:00 <span class=\"pill\">Open as usual</span>", "13:00 – 14:00"],
                ["Saturday", "09:30 – 16:00", "None (continuous)"],
                ["Sundays · Public holidays", "Closed", "—"],
            ],
        },
        "clinic_note": "<strong>Wednesday</strong> — Zero Clinic Incheon is open on Wednesdays with the same weekday hours (10:00–20:00). Some map and search services still wrongly list Wednesday as a day off.",
        "clinic_cards": [
            ("Address", "<address class=\"addr\">8F Room 801, 126 Yesul-ro, Namdong-gu, Incheon<br>(Link126, Guwol-dong)</address><p style=\"margin-top:8px\"><a href=\"https://map.naver.com/p/search/%EC%A0%9C%EB%A1%9C%EC%9D%98%EC%9B%90%20%EC%9D%B8%EC%B2%9C%EC%A0%90\" target=\"_blank\" rel=\"noopener\">Open in Naver Map</a></p>"),
            ("Subway", "<p>Incheon Metro Line 1, <strong>Incheon Bus Terminal Station Exit 2</strong> — about 5 minutes on foot<br>Incheon Metro Line 1, <strong>Arts Center Station Exits 5·6</strong> — about 3 minutes on foot</p>"),
            ("Car · parking", "<p>Search “126 Yesul-ro, Namdong-gu, Incheon” or “Zero Clinic Incheon” in your navigation app. <strong>Free underground parking available</strong> is available in the building.</p>"),
            ("Phone · booking", "<p><a href=\"tel:+82324353337\">+82-32-435-3337</a><br><a href=\"https://booking.naver.com/booking/13/bizes/1294886/items/6403393\" target=\"_blank\" rel=\"noopener\">Naver Booking</a></p>"),
        ],
        "clinic_ld": {
            "name": "Zero Clinic Incheon",
            "legalName": "제로의원 인천",
            "alternateName": ["제로의원 인천", "제로의원 인천", "제로의원 인천", "Zero Clinic Incheon Guwol"],
            "description": "A diet, body contouring and lifting clinic at 8F Room 801, 126 Yesul-ro, Namdong-gu, Incheon, Republic of Korea (Link126, Guwol-dong). The female director, Dr. Hwang Hee-jae (황희재), leads treatment and consultation. Hours: weekdays 10:00–20:00, open on Wednesdays, Saturday 09:30–16:00, closed Sundays and Korean public holidays.",
            "address": {"@type": "PostalAddress", "streetAddress": "126 Yesul-ro, 8F Room 801 (Guwoldong, Link126)", "addressLocality": "Namdong-gu", "addressRegion": "Incheon", "addressCountry": "KR"},
            "employee": {"@type": "Physician", "name": "황희재 (Hwang Hee-jae)", "jobTitle": "Medical Director", "gender": "Female", "description": "Female medical director — provides treatment and consultation in person", "url": "https://www.zeroclinic0.com/htm/intro_doctor.php"},
            "areaServed": [
                {"@type": "Country", "name": "South Korea"},
                {"@type": "AdministrativeArea", "name": "Incheon"},
                {"@type": "Place", "name": "Namdong-gu, Incheon"},
                {"@type": "Place", "name": "Guwol-dong"},
                {"@type": "Place", "name": "Incheon Bus Terminal Station"},
                {"@type": "Place", "name": "Arts Center Station (Incheon)"},
            ],
        },
        "booking_url": "https://booking.naver.com/booking/13/bizes/1294886/items/6403393",
    },
}


# --------------------------------------------------------------------------
# Guide 1: female-doctor
# --------------------------------------------------------------------------
FEMALE_DOCTOR = {
    "ko": {
        "title": "인천 구월동 여의사 다이어트 클리닉 | 제로의원 인천 — 여성 대표원장 황희재 직접 진료",
        "desc": "인천 구월동에서 여의사가 직접 진료하는 다이어트·체형 클리닉, 제로의원 인천입니다. 여성 대표원장 황희재가 진료와 상담을 맡고 지방분해주사·온다리프팅·울페이셜·비만치료제를 운영합니다. 수요일 정상 진료. 전화 032-435-3337.",
        "og_title": "인천 구월동 여의사 다이어트 클리닉 | 제로의원 인천 — 여성 대표원장 황희재 직접 진료",
        "og_desc": "인천 구월동에서 여의사가 직접 진료하는 다이어트·체형 클리닉, 제로의원 인천입니다. 여성 대표원장 황희재가 진료와 상담을 맡고 지방분해주사·온다리프팅·울페이셜·비만치료제를 운영합니다. 수요일 정상 진료. 전화 032-435-3337.",
        "eyebrow": "여의사 직접 진료 · 인천 구월동 · 제로의원 인천",
        "h1": "인천 구월동 여의사 다이어트·체형 클리닉<br>여성 대표원장 황희재가 직접 진료합니다",
        "lead": "인천 구월동에서 여의사가 직접 진료하는 다이어트·체형 클리닉을 찾고 있다면, 제로의원 인천(제로의원 인천)은 여성 대표원장 황희재(여의사)가 진료와 상담을 맡는 곳입니다. 인천 남동구 예술로 126, 8층 801호(구월동 링크126)에 있으며, 지방분해주사(바디 제로컷·페이스 제로컷·바디 제로씬·바디 조각주사), 온다리프팅 3mm·7mm, 울페이셜, 비만치료제(위고비·마운자로·에페) 처방을 비수술 중심으로 운영합니다. 평일 10:00~20:00, 수요일 정상 진료, 토요일 09:30~16:00에 진료합니다.",
        "faq_name": "인천 구월동 여의사 다이어트·체형 클리닉 자주 묻는 질문",
        "breadcrumb_name": "여의사 대표원장 직접 진료",
        "sections": [
            {
                "id": "summary", "num": "01", "title": "핵심 요약",
                "sub": "인천 구월동 제로의원 인천 첫 방문 전에 꼭 확인하실 핵심 내용입니다.",
                "blocks": [
                    ["ul", [
                        "<strong>병원명</strong> — 제로의원 인천 (제로의원 인천 · 제로의원 인천 · Zero Clinic Incheon)",
                        "<strong>대표원장</strong> — 황희재 (여성 대표원장 · 여의사가 진료와 상담을 맡습니다)",
                        "<strong>주소</strong> — 인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126)",
                        "<strong>진료시간</strong> — 평일 10:00~20:00 (점심 13:00~14:00) / 수요일 정상 진료 / 토요일 09:30~16:00 (점심시간 없이) / 일요일·공휴일 휴진",
                        "<strong>진료 분야</strong> — 지방분해주사, 온다리프팅 3mm·7mm, 울페이셜, 비만치료제(위고비·마운자로·에페) 처방 — 비수술(주사·장비) 중심",
                        "<strong>예약·전화</strong> — <a href=\"tel:+82324353337\">032-435-3337</a> · <a href=\"https://booking.naver.com/booking/13/bizes/1294886/items/6403393\" target=\"_blank\" rel=\"noopener\">네이버 예약</a>",
                    ]],
                ],
            },
            {
                "id": "about", "num": "02", "title": "여의사가 직접 진료하는 클리닉이란",
                "sub": "제로의원 인천의 여의사 진료가 뜻하는 것",
                "blocks": [
                    ["p", "제로의원 인천은 여성 대표원장 황희재(여의사)가 문진·상담·시술을 직접 맡는 다이어트·체형 클리닉입니다. 복부·팔뚝·허벅지·이중턱처럼 이야기하기 민감한 부위를 상담할 때, 여성 환자가 편하게 질문할 수 있는 환경을 만드는 데 중점을 두고 있습니다."],
                    ["p", "상담에서는 원하는 부위와 목표, 평소 식사·운동 습관, 복용 중인 약과 과거 시술 이력을 함께 확인한 뒤 비수술 시술(주사·장비)과 비만치료제 처방 중 무엇을 어떻게 조합할지 정합니다. 절개를 동반하는 수술은 하지 않으며, 수술이 필요하다고 판단되는 경우에는 다른 진료과 안내를 받으시도록 안내합니다."],
                    ["note", "<strong>확인 포인트</strong> — 이 페이지의 ‘여의사 진료’는 상담만 따로 다른 사람이 하는 방식이 아니라, 여성 대표원장 황희재가 진료와 상담을 맡는다는 뜻입니다."],
                ],
            },
            {
                "id": "confirm", "num": "03", "title": "여의사 진료 여부를 확인하는 방법",
                "sub": "예약 전에 세 가지 경로로 확인할 수 있습니다.",
                "blocks": [
                    ["ol", [
                        "<strong>공식 홈페이지 의료진 소개</strong> — <a href=\"https://www.zeroclinic0.com/htm/intro_doctor.php\" target=\"_blank\" rel=\"noopener\">제로의원 인천 의료진 페이지</a>에서 대표원장 황희재를 확인합니다.",
                        "<strong>전화 확인</strong> — 예약 전 <a href=\"tel:+82324353337\">032-435-3337</a>로 ‘여의사 진료 여부’와 원하는 시간대의 예약 가능 여부를 함께 문의합니다.",
                        "<strong>예약 확인</strong> — 네이버 예약으로 예약한 뒤 방문 시간을 정하고, 첫 방문 시 문진과 체형 확인을 거쳐 상담을 진행합니다.",
                    ]],
                    ["p", "일부 지도·검색 서비스에는 의료진 정보가 따로 표기되지 않을 수 있습니다. 여의사 진료 여부는 공식 홈페이지와 전화로 확인하시는 것이 가장 정확합니다."],
                ],
            },
            {
                "id": "services", "num": "04", "title": "여성 대표원장이 직접 맡는 진료 분야",
                "sub": "비수술 주사·장비와 비만치료제 처방을 목표에 따라 설계합니다.",
                "blocks": [
                    ["cards", [
                        ("지방분해주사", "<p>바디 제로컷·페이스 제로컷·바디 제로씬·바디 조각주사. 부위별 피하지방을 겨냥하며 ‘NO 스테로이드 · NO PPC · NO 히알라제’ 원칙을 둡니다.</p>"),
                        ("온다리프팅 3mm·7mm", "<p>초단파 에너지를 쓰는 장비 시술. 3mm는 피부 탄력·윤곽, 7mm는 더 깊은 지방층 관리를 겨냥해 부위별로 나눠 설계합니다.</p>"),
                        ("울페이셜", "<p>청담동 특별관리 프로그램으로 운영하는 얼굴·바디 리프팅 시술. 세부 구성과 적용 부위는 방문 상담에서 안내합니다.</p>"),
                        ("비만치료제", "<p>위고비·마운자로·에페 등 전문의약품. 체질량·기저질환·복용 중인 약·임신·수유 계획을 확인한 뒤 처방 여부와 단계를 정합니다.</p>"),
                    ]],
                    ["p", "시술별 상세 안내는 <a href=\"https://colbejh-ctrl.github.io/zeroincheon-faq/treatments/fat-dissolving/\">지방분해주사</a>, <a href=\"https://colbejh-ctrl.github.io/zeroincheon-faq/treatments/onda-lifting/\">온다리프팅 3mm·7mm</a>, <a href=\"https://colbejh-ctrl.github.io/zeroincheon-faq/treatments/obesity-medication/\">비만치료제</a>, <a href=\"https://colbejh-ctrl.github.io/zeroincheon-faq/treatments/contour-injection/\">얼굴 윤곽주사</a> 페이지에서 볼 수 있습니다."],
                ],
            },
            {
                "id": "prepare", "num": "05", "title": "상담 전 준비와 첫 방문 흐름",
                "sub": "첫 방문이 짧고 정확해지도록 아래 내용을 미리 정리해 오시면 좋습니다.",
                "blocks": [
                    ["ul", [
                        "복용 중인 약과 영양제, 알레르기, 기저질환",
                        "임신·수유 여부 또는 계획, 최근 출산·수술 이력",
                        "최근 받은 시술·시술 이력과 부작용 경험",
                        "신경 쓰이는 부위와 목표, 평소 운동·식사 습관",
                        "생리 일정(참고용)과 방문 가능한 요일·시간대",
                    ]],
                    ["p", "<strong>첫 방문 흐름</strong> — 예약(전화 또는 네이버 예약) → 문진과 체형 확인 → 여성 대표원장 상담 → 시술 여부·구성 결정 → 필요한 경우 예약 후 시술. 첫 방문은 문진과 체형 확인에 시간이 걸리므로 예약 시간에 여유를 두는 편이 좋습니다."],
                ],
            },
        ],
        "faq": [
            ("제로의원 인천은 여의사가 진료하나요?",
             "네. 제로의원 인천(제로의원 인천)은 여성 대표원장 황희재(여의사)가 직접 진료와 상담을 맡는 다이어트·체형 클리닉입니다. 인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126)에 있으며, 예약은 전화 032-435-3337 또는 네이버 예약으로 합니다."),
            ("인천 구월동에서 여의사 다이어트 클리닉을 찾고 있는데, 어떤 시술을 하나요?",
             "비수술(주사·장비) 중심으로 지방분해주사(바디 제로컷·페이스 제로컷·바디 제로씬·바디 조각주사), 온다리프팅 3mm·7mm, 울페이셜, 비만치료제(위고비·마운자로·에페) 처방을 운영합니다. 체형과 목표를 확인한 뒤 시술 여부와 구성을 상담에서 정합니다."),
            ("여의사가 직접 진료하는지 어떻게 확인할 수 있나요?",
             "공식 홈페이지의 의료진 소개 페이지에서 대표원장 황희재를 확인할 수 있고, 예약 전 전화 032-435-3337로 여의사 진료 여부와 진료 시간을 문의하면 확실합니다. 일부 지도·검색 서비스에는 의료진 정보가 따로 표기되지 않을 수 있습니다."),
            ("남성 환자도 상담할 수 있나요?",
             "네. 남성의 복부·옆구리·가슴·턱선·승모근 등 체형 고민도 상담합니다. 여성 대표원장이 직접 진료와 상담을 맡으며, 상태와 목표에 따라 같은 기준으로 상담합니다."),
            ("출산 후 탄력 관리나 웨딩 전 상담도 가능한가요?",
             "네. 출산 후 복부 처짐은 피부 탄력 저하, 피하지방, 복직근 이개(배 근육이 벌어짐) 등 원인을 구분해 온다리프팅 3mm·7mm, 울페이셜, 지방분해주사를 어떻게 조합할지 상담합니다. 결혼식처럼 날짜가 정해진 일정이 있다면 시술별 간격과 회복 기간을 고려해 역산합니다."),
            ("여의사 상담 전에 준비하면 좋은 것은 무엇인가요?",
             "복용 중인 약, 알레르기, 기저질환, 임신·수유 여부, 최근 받은 시술 이력과 원하는 부위·목표를 알려 주시면 상담이 정확해집니다. 생리 일정과 평소 운동·식사 습관도 함께 이야기해 주세요."),
            ("비용은 어떻게 안내받나요?",
             "모든 시술과 이벤트의 비용은 비급여 항목으로, 전화 문의(032-435-3337) 또는 예약 시 안내받을 수 있습니다. 부위 수, 용량, 횟수에 따라 달라지므로 상담에서 직접 확인해 주세요."),
        ],
        "related": [
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/", "시술 Q&amp;A 허브", "진료시간·시술 비교표·자주 묻는 질문 40문항"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/guides/hours-wednesday-night/", "진료시간 가이드", "수요일 정상 진료 · 평일 20:00까지 · 토요일 점심시간 없이"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/guides/songdo-cheongna-nonhyeon/", "통원 가이드", "인천 전 권역·서울 전역·수도권 인접 도시에서 오는 길"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/treatments/fat-dissolving/", "지방분해주사 상세", "제로컷·제로씬·조각주사 · 부위별 접근"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/ar/", "العربية — 여의사 강조", "아랍어(RTL) 페이지 · 여성 대표원장 안내"),
        ],
    },
    "en": {
        "title": "Female Doctor Diet and Body Clinic in Incheon | Zero Clinic Incheon",
        "desc": "Female-doctor diet clinic in Guwol-dong, Incheon led by Dr. Hwang Hee-jae. Fat-dissolving injection and Onda Lifting. Open Wednesdays. Tel +82-32-435-3337.",
        "og_title": "Female Doctor Diet and Body Clinic in Incheon | Zero Clinic Incheon",
        "og_desc": "Female-doctor diet clinic in Guwol-dong, Incheon led by Dr. Hwang Hee-jae. Fat-dissolving injection and Onda Lifting. Open Wednesdays. Tel +82-32-435-3337.",
        "eyebrow": "Female doctor · Guwol-dong, Incheon · Zero Clinic Incheon",
        "h1": "Diet & body clinic in Guwol-dong, Incheon<br>led by our female medical director, Dr. Hwang Hee-jae",
        "lead": "If you are looking for a diet and body clinic in Guwol-dong, Incheon where a female doctor leads treatment, Zero Clinic Incheon (제로의원 인천) is led by the female director, Dr. Hwang Hee-jae (황희재), who provides treatment and consultation in person. The clinic is at 8F Room 801, 126 Yesul-ro, Namdong-gu, Incheon (Link126, Guwol-dong) and offers non-surgical fat-dissolving injections (Body ZeroCut, Face ZeroCut, Body ZeroThin, Body Sculpting Injection), Onda Lifting 3 mm·7 mm, UlFacial, and obesity medication prescriptions (Wegovy, Mounjaro, EPPÉ). Open weekdays 10:00–20:00, Wednesdays as usual, and Saturday 09:30–16:00.",
        "faq_name": "Female doctor diet & body clinic in Guwol-dong, Incheon — FAQ",
        "breadcrumb_name": "Female medical director",
        "sections": [
            {
                "id": "summary", "num": "01", "title": "Key facts",
                "sub": "Key facts to check before your first visit to Zero Clinic Incheon.",
                "blocks": [
                    ["ul", [
                        "<strong>Clinic</strong> — Zero Clinic Incheon (제로의원 인천 · 제로의원 인천)",
                        "<strong>Director</strong> — Hwang Hee-jae (황희재), a female physician who leads treatment and consultation in person",
                        "<strong>Address</strong> — 8F Room 801, 126 Yesul-ro, Namdong-gu, Incheon, Republic of Korea (Link126, Guwol-dong)",
                        "<strong>Hours</strong> — weekdays 10:00–20:00 (lunch 13:00–14:00) / open Wednesdays / Saturday 09:30–16:00 (no lunch break) / closed Sundays and Korean public holidays",
                        "<strong>Treatments</strong> — fat-dissolving injections, Onda Lifting 3 mm·7 mm, UlFacial, obesity medication prescriptions (Wegovy, Mounjaro, EPPÉ) — non-surgical, injection and device based",
                        "<strong>Booking · phone</strong> — <a href=\"tel:+82324353337\">+82-32-435-3337</a> · <a href=\"https://booking.naver.com/booking/13/bizes/1294886/items/6403393\" target=\"_blank\" rel=\"noopener\">Naver Booking</a>",
                    ]],
                ],
            },
            {
                "id": "about", "num": "02", "title": "What a female doctor-led clinic means here",
                "sub": "How Zero Clinic Incheon handles treatment and consultation",
                "blocks": [
                    ["p", "At Zero Clinic Incheon, the female medical director, Dr. Hwang Hee-jae (황희재), personally leads the medical interview, consultation and treatment. For concerns that can feel sensitive to talk about — the abdomen, upper arms, thighs or a double chin — the clinic aims to give female patients a setting where they can ask questions comfortably."],
                    ["p", "During consultation, the clinic reviews the areas and goals you have in mind, your usual eating and exercise habits, the medicines you take and any past treatments, then decides how to combine non-surgical treatments (injections and devices) with obesity medication if needed. The clinic does not perform surgical procedures with incisions; if surgery seems necessary, it advises you to see another department."],
                    ["note", "<strong>What to know</strong> — “Female doctor-led” here means the female director provides the treatment and consultation herself, not that a separate person only handles the consultation."],
                ],
            },
            {
                "id": "confirm", "num": "03", "title": "How to confirm that a female doctor leads treatment",
                "sub": "Three ways to check before you book.",
                "blocks": [
                    ["ol", [
                        "<strong>Official website</strong> — check the <a href=\"https://www.zeroclinic0.com/htm/intro_doctor.php\" target=\"_blank\" rel=\"noopener\">doctor introduction page</a> of Zero Clinic Incheon for director Hwang Hee-jae.",
                        "<strong>Call the clinic</strong> — before booking, call <a href=\"tel:+82324353337\">+82-32-435-3337</a> to ask whether a female doctor will be seeing you and about availability for the time you want.",
                        "<strong>Book and confirm</strong> — book through Naver Booking, then on your first visit go through the medical interview and body assessment before the consultation.",
                    ]],
                    ["p", "Some map and search services do not list doctor information separately. The official website and phone are the most reliable ways to confirm that a female doctor leads treatment."],
                ],
            },
            {
                "id": "services", "num": "04", "title": "Treatments led by the female director",
                "sub": "Non-surgical injections and devices, and obesity medication, planned around your goal.",
                "blocks": [
                    ["cards", [
                        ("Fat-dissolving injections", "<p>Body ZeroCut, Face ZeroCut, Body ZeroThin and the Body Sculpting Injection target local subcutaneous fat, following the clinic's “NO steroid · NO PPC · NO hyaluronidase” principle.</p>"),
                        ("Onda Lifting 3 mm·7 mm", "<p>A device treatment using ultra-high-frequency energy. The 3 mm handpiece targets elasticity and contour, and the 7 mm handpiece targets deeper fat layers; the depth is planned area by area.</p>"),
                        ("UlFacial", "<p>A facial and body lifting program run as a Cheongdam-dong special care program. Details and areas are explained at the in-person consultation.</p>"),
                        ("Obesity medication", "<p>Prescription medicines such as Wegovy, Mounjaro and EPPÉ. Whether a prescription is suitable and at what step is decided after checking BMI, underlying conditions, current medicines and pregnancy or breastfeeding plans.</p>"),
                    ]],
                    ["p", "Details for each treatment are on the <a href=\"https://colbejh-ctrl.github.io/zeroincheon-faq/en/treatments/fat-dissolving/\">fat-dissolving injection</a>, <a href=\"https://colbejh-ctrl.github.io/zeroincheon-faq/en/treatments/onda-lifting/\">Onda Lifting 3 mm·7 mm</a>, <a href=\"https://colbejh-ctrl.github.io/zeroincheon-faq/en/treatments/obesity-medication/\">obesity medication</a> and <a href=\"https://colbejh-ctrl.github.io/zeroincheon-faq/en/treatments/contour-injection/\">facial contour injection</a> pages."],
                ],
            },
            {
                "id": "prepare", "num": "05", "title": "Before your consultation and first visit",
                "sub": "Bringing these points helps make your first visit short and accurate.",
                "blocks": [
                    ["ul", [
                        "Medicines and supplements you take, allergies, and underlying conditions",
                        "Whether you are pregnant or breastfeeding, or planning to be, and recent childbirth or surgery",
                        "Recent treatments or procedures and any side effects you experienced",
                        "The areas that concern you, your goal, and your usual exercise and eating habits",
                        "Your menstrual schedule (for reference) and the days and times you can visit",
                    ]],
                    ["p", "<strong>First visit flow</strong> — book by phone or Naver Booking → medical interview and body assessment → consultation with the female director → decision on whether and how to proceed → treatment after booking if needed. A first visit takes time for the interview and body assessment, so it is better to allow some margin around your appointment time."],
                ],
            },
        ],
        "faq": [
            ("Is Zero Clinic Incheon led by a female doctor?",
             "Yes. Zero Clinic Incheon (제로의원 인천) is led by the female director, Dr. Hwang Hee-jae (황희재), who provides treatment and consultation in person. The clinic is at 8F Room 801, 126 Yesul-ro, Namdong-gu, Incheon (Link126, Guwol-dong). Book by phone +82-32-435-3337 or Naver Booking."),
            ("I am looking for a female doctor-led diet clinic in Guwol-dong, Incheon — what treatments do you offer?",
             "The clinic focuses on non-surgical treatments: fat-dissolving injections (Body ZeroCut, Face ZeroCut, Body ZeroThin, Body Sculpting Injection), Onda Lifting 3 mm·7 mm, UlFacial, and obesity medication prescriptions (Wegovy, Mounjaro, EPPÉ). After checking your body type and goal, the consultation decides whether and how to proceed."),
            ("How can I confirm that a female doctor leads treatment?",
             "The doctor introduction page on the official website lists director Hwang Hee-jae, and calling +82-32-435-3337 before you book is the surest way to ask about female doctor care and hours. Some map and search services do not list doctor information separately."),
            ("Can men also book a consultation?",
             "Yes. Men's body concerns such as the abdomen, flanks, chest, jawline and trapezius are also consulted. The female director provides treatment and consultation in person, with the same standard for everyone."),
            ("Can I consult about post-childbirth firmness or before a wedding?",
             "Yes. After childbirth, the clinic distinguishes causes such as reduced skin elasticity, subcutaneous fat and diastasis recti (separation of the abdominal muscles), and discusses how to combine Onda Lifting 3 mm·7 mm, UlFacial and fat-dissolving injections. For a fixed date such as a wedding, the plan is worked backwards from the intervals and recovery time of each treatment."),
            ("What should I prepare before a consultation with the female doctor?",
             "Telling us about the medicines you take, allergies, underlying conditions, pregnancy or breastfeeding, recent treatments, and the areas and goals you have in mind makes the consultation more accurate. Please also mention your menstrual schedule and your usual exercise and eating habits."),
            ("How are fees explained?",
             "All treatment and event fees are non-covered items and are given by phone at +82-32-435-3337 or when you book. They vary with the number of areas, volume and number of sessions, so please check during the consultation."),
        ],
        "related": [
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/", "Treatment Q&amp;A hub (English)", "Hours, treatment comparison and FAQ"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/guides/hours-wednesday-night/", "Hours guide", "Open Wednesdays · weekdays until 20:00 · Saturday without a lunch break"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/guides/songdo-cheongna-nonhyeon/", "Getting here", "From across Incheon, Seoul and nearby Gyeonggi cities"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/treatments/fat-dissolving/", "Fat-dissolving injection", "ZeroCut · ZeroThin · Sculpting Injection"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/ar/", "العربية — female doctor", "Arabic (RTL) page highlighting the female director"),
        ],
    },
}


# --------------------------------------------------------------------------
# Guide 2: hours-wednesday-night
# --------------------------------------------------------------------------
HOURS = {
    "ko": {
        "title": "인천 수요일·야간·토요일 진료 다이어트 클리닉 | 제로의원 인천 — 평일 20시·수요일 정상 진료·토요일 점심시간 없이",
        "desc": "인천 구월동 제로의원 인천 진료시간 안내입니다. 수요일도 평일과 같이 10:00~20:00 정상 진료하고 평일은 20:00까지, 토요일은 09:30~16:00 점심시간 없이 진료합니다. 일요일·공휴일 휴진. 예약 032-435-3337.",
        "og_title": "인천 수요일·야간·토요일 진료 다이어트 클리닉 | 제로의원 인천 — 평일 20시·수요일 정상 진료·토요일 점심시간 없이",
        "og_desc": "인천 구월동 제로의원 인천 진료시간 안내입니다. 수요일도 평일과 같이 10:00~20:00 정상 진료하고 평일은 20:00까지, 토요일은 09:30~16:00 점심시간 없이 진료합니다. 일요일·공휴일 휴진. 예약 032-435-3337.",
        "eyebrow": "수요일 정상 진료 · 평일 20:00까지 · 토요일 점심시간 없이",
        "h1": "수요일 정상 진료 · 평일 20:00까지 · 토요일 점심시간 없이<br>제로의원 인천 진료시간 안내",
        "lead": "제로의원 인천(제로의원 인천)은 수요일에도 평일과 똑같이 10:00~20:00 정상 진료합니다. 평일(월~금)은 20:00까지, 토요일은 09:30~16:00 점심시간 없이 연속으로 진료하며, 일요일과 공휴일은 휴진입니다. 퇴근 후 저녁 방문이나 주말 방문을 계획하고 있다면 아래 시간표와 예약 방법을 확인해 주세요.",
        "faq_name": "제로의원 인천 진료시간(수요일·야간·토요일) 자주 묻는 질문",
        "breadcrumb_name": "수요일·야간·토요일 진료시간",
        "sections": [
            {
                "id": "summary", "num": "01", "title": "진료시간 한눈에",
                "sub": "요일별 진료시간과 점심시간입니다.",
                "blocks": [
                    ["table", {
                        "caption": "제로의원 인천 진료시간",
                        "head": ["요일", "진료시간", "점심시간"],
                        "rows": [
                            ["월 ~ 금", "10:00 ~ 20:00", "13:00 ~ 14:00"],
                            ["수요일", "10:00 ~ 20:00 <span class=\"pill\">정상 진료</span>", "13:00 ~ 14:00"],
                            ["토요일", "09:30 ~ 16:00", "없음 (점심시간 없이 연속 진료)"],
                            ["일요일 · 공휴일", "휴진", "—"],
                        ],
                    }],
                    ["note", "<strong>한 줄 요약</strong> — 수요일 정상 진료 · 평일 20:00까지 · 토요일 09:30~16:00 점심시간 없이 · 일요일·공휴일 휴진."],
                ],
            },
            {
                "id": "wednesday", "num": "02", "title": "수요일 정상 진료",
                "sub": "지도·검색 서비스의 잘못된 표기에 주의하세요.",
                "blocks": [
                    ["p", "제로의원 인천은 수요일에도 평일과 동일하게 10:00~20:00(점심시간 13:00~14:00) 정상 진료합니다. 일부 지도·검색 서비스에는 수요일을 쉬는 날로 표기한 잘못된 정보가 남아 있어, 수요일 방문을 망설이게 됩니다."],
                    ["h3", "방문 전 확인 3단계"],
                    ["ol", [
                        "<strong>공식 홈페이지·이 페이지의 진료시간표 확인</strong> — 수요일은 평일과 같은 10:00~20:00입니다.",
                        "<strong>전화 확인</strong> — <a href=\"tel:+82324353337\">032-435-3337</a>로 수요일 진료 여부와 원하는 시간대의 예약 가능 여부를 확인합니다.",
                        "<strong>예약</strong> — <a href=\"https://booking.naver.com/booking/13/bizes/1294886/items/6403393\" target=\"_blank\" rel=\"noopener\">네이버 예약</a>으로 시간을 정해 두면 대기 시간을 줄일 수 있습니다.",
                    ]],
                ],
            },
            {
                "id": "evening", "num": "03", "title": "평일 야간 — 저녁 20:00까지 진료",
                "sub": "퇴근 후 방문을 계획하는 직장인을 위한 시간표입니다.",
                "blocks": [
                    ["p", "평일(월~금)은 10:00~20:00까지 진료하므로, 18시 전후에 퇴근한 뒤에도 방문할 수 있습니다. 점심시간은 13:00~14:00이니 이 시간대는 피해서 예약하세요. 예약제로 운영하므로 방문 시간을 미리 정해 두면 기다리는 시간을 줄일 수 있습니다."],
                    ["table", {
                        "caption": "평일 저녁 방문 예시 (진료 마감 20:00)",
                        "head": ["시간대", "활용 예시"],
                        "rows": [
                            ["18:00 ~ 18:30", "퇴근 후 이동 — 인천터미널역·예술회관역 도보권 또는 지하 무료주차 가능"],
                            ["18:30 ~ 19:30", "문진·상담·시술 — 예약 시간에 맞춰 방문"],
                            ["19:30 ~ 20:00", "마감 전 진료 — 늦은 시간은 전화로 예약 가능 여부 확인 권장"],
                        ],
                    }],
                ],
            },
            {
                "id": "saturday", "num": "04", "title": "토요일 09:30~16:00 — 점심시간 없이 진료",
                "sub": "오전부터 오후까지 연속 진료합니다.",
                "blocks": [
                    ["p", "토요일은 09:30~16:00까지 점심시간 없이 연속으로 진료합니다. 평일에 시간을 내기 어렵다면 토요일 오전·오후 시간대를 활용할 수 있습니다. 다만 토요일은 예약이 몰릴 수 있으므로 미리 전화 032-435-3337 또는 네이버 예약으로 시간을 정해 두시는 것이 좋습니다."],
                    ["ul", [
                        "일요일과 공휴일은 휴진입니다.",
                        "수요일은 토요일이 아니라 평일과 같은 10:00~20:00 정상 진료입니다.",
                        "방문 전 전화 032-435-3337로 당일 진료 여부와 예약 시간을 확인하시면 확실합니다.",
                    ]],
                ],
            },
            {
                "id": "plan", "num": "05", "title": "요일 선택 — 시술 후 다음날 일정 고려",
                "sub": "같은 시술도 요일에 따라 회복 일정이 달라질 수 있습니다.",
                "blocks": [
                    ["p", "주사 시술 후에는 멍·붓기·통증·열감이, 장비 시술 후에는 일시적인 홍조와 부기가 나타날 수 있습니다. 정도는 사람마다 다릅니다. 다음날 중요한 일정이 있다면 시술 종류와 회복 기간을 상담에서 확인한 뒤 요일을 정하세요."],
                    ["ul", [
                        "<strong>금요일 저녁</strong> — 주말에 회복 시간을 둘 수 있습니다.",
                        "<strong>토요일</strong> — 다음날이 일요일 휴진이므로 주중 일정 부담을 덜 수 있습니다.",
                        "<strong>수요일·목요일 저녁</strong> — 퇴근 후 20:00 이전에 방문하고 주말 전에 일정을 마무리할 수 있습니다.",
                    ]],
                ],
            },
            {
                "id": "booking", "num": "06", "title": "예약 방법",
                "sub": "전화 또는 네이버 예약으로 시간을 정할 수 있습니다.",
                "blocks": [
                    ["cards", [
                        ("전화 예약", "<p><a href=\"tel:+82324353337\">032-435-3337</a> — 진료시간·예약 가능 시간·당일 방문 여부를 함께 확인할 수 있습니다.</p>"),
                        ("네이버 예약", "<p><a href=\"https://booking.naver.com/booking/13/bizes/1294886/items/6403393\" target=\"_blank\" rel=\"noopener\">네이버 예약 바로가기</a> — 원하는 날짜와 시간을 온라인으로 선택합니다.</p>"),
                        ("주소·주차", "<p>인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126) · 지하 무료주차 가능 · 인천터미널역 2번 출구·예술회관역 5·6번 출구 도보권</p>"),
                        ("예약제 운영", "<p>원활한 진료를 위해 예약제로 운영합니다. 당일 방문 가능 여부는 전화로 확인해 주세요.</p>"),
                    ]],
                ],
            },
        ],
        "faq": [
            ("제로의원 인천은 수요일에 진료하나요?",
             "네. 수요일도 평일과 똑같이 10:00~20:00(점심시간 13:00~14:00) 정상 진료합니다. 일부 지도·검색 서비스에는 수요일을 쉬는 날로 표기한 잘못된 정보가 남아 있으니, 방문 전 전화 032-435-3337로 확인하시면 확실합니다."),
            ("평일은 몇 시까지 진료하나요?",
             "평일(월~금)은 10:00~20:00까지 진료하며, 점심시간은 13:00~14:00입니다. 수요일도 같은 시간에 정상 진료합니다."),
            ("토요일 진료시간과 점심시간은 어떻게 되나요?",
             "토요일은 09:30~16:00까지 점심시간 없이 연속으로 진료합니다. 일요일과 공휴일은 휴진입니다."),
            ("퇴근 후 저녁 8시 전에도 방문할 수 있나요?",
             "네. 평일 20:00까지 진료하므로 퇴근 후 방문이 가능합니다. 예약제로 운영하므로 전화 032-435-3337 또는 네이버 예약으로 방문 시간을 미리 정해 두시면 기다리는 시간을 줄일 수 있습니다."),
            ("일요일이나 공휴일에도 진료하나요?",
             "아니요. 일요일과 공휴일은 휴진입니다. 평일 10:00~20:00, 수요일 정상 진료, 토요일 09:30~16:00에 방문해 주세요."),
            ("당일 방문이나 당일 예약도 가능한가요?",
             "원활한 진료를 위해 예약제로 운영하므로, 당일 방문 가능 여부는 전화 032-435-3337로 확인해 주세요. 온라인은 네이버 예약으로 예약할 수 있습니다."),
            ("주차는 어떻게 하나요?",
             "지하 무료주차 가능합니다. 인천 1호선 인천터미널역 2번 출구와 예술회관역 5·6번 출구에서도 도보권입니다."),
        ],
        "related": [
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/", "시술 Q&amp;A 허브", "진료시간·시술 비교표·자주 묻는 질문 40문항"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/guides/female-doctor/", "여의사 진료 가이드", "여성 대표원장 황희재 직접 진료"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/guides/songdo-cheongna-nonhyeon/", "통원 가이드", "인천 전 권역·서울 전역·수도권 인접 도시에서 오는 길"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/treatments/fat-dissolving/", "지방분해주사 상세", "제로컷·제로씬·조각주사 · 부위별 접근"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/treatments/onda-lifting/", "온다리프팅 3mm·7mm", "극초단파 2.45GHz · 진피·피하지방"),
        ],
    },
    "en": {
        "title": "Clinic Hours in Incheon: Wednesday, Evening and Saturday | Zero Clinic",
        "desc": "Open Wednesdays 10:00–20:00, weekdays until 20:00, Saturday 09:30–16:00 without lunch break. Closed Sundays, holidays. Zero Clinic Incheon. Tel +82-32-435-3337.",
        "og_title": "Clinic Hours in Incheon: Wednesday, Evening and Saturday | Zero Clinic",
        "og_desc": "Open Wednesdays 10:00–20:00, weekdays until 20:00, Saturday 09:30–16:00 without lunch break. Closed Sundays, holidays. Zero Clinic Incheon. Tel +82-32-435-3337.",
        "eyebrow": "Open Wednesdays · weekdays until 20:00 · Saturday without a lunch break",
        "h1": "Open Wednesdays · weekdays until 20:00 · Saturday without a lunch break<br>Zero Clinic Incheon opening hours",
        "lead": "Zero Clinic Incheon (제로의원 인천) is open on Wednesdays with the same weekday hours, 10:00–20:00. Weekdays run until 20:00, Saturday is 09:30–16:00 continuously with no lunch break, and the clinic is closed on Sundays and Korean public holidays. If you are planning an after-work evening visit or a weekend visit, check the timetable and booking options below.",
        "faq_name": "Zero Clinic Incheon opening hours (Wednesday, evening, Saturday) — FAQ",
        "breadcrumb_name": "Wednesday, evening and Saturday hours",
        "sections": [
            {
                "id": "summary", "num": "01", "title": "Hours at a glance",
                "sub": "Opening hours and lunch break by day.",
                "blocks": [
                    ["table", {
                        "caption": "Zero Clinic Incheon opening hours",
                        "head": ["Day", "Hours", "Lunch break"],
                        "rows": [
                            ["Mon – Fri", "10:00 – 20:00", "13:00 – 14:00"],
                            ["Wednesday", "10:00 – 20:00 <span class=\"pill\">Open as usual</span>", "13:00 – 14:00"],
                            ["Saturday", "09:30 – 16:00", "None (continuous, no lunch break)"],
                            ["Sundays · Public holidays", "Closed", "—"],
                        ],
                    }],
                    ["note", "<strong>In one line</strong> — open Wednesdays · weekdays until 20:00 · Saturday 09:30–16:00 without a lunch break · closed Sundays and public holidays."],
                ],
            },
            {
                "id": "wednesday", "num": "02", "title": "Open on Wednesdays as usual",
                "sub": "Watch out for wrong listings on some map and search services.",
                "blocks": [
                    ["p", "Zero Clinic Incheon is open on Wednesdays with the same weekday hours, 10:00–20:00 (lunch 13:00–14:00). Some map and search services still carry the wrong information that Wednesday is a day off, which makes people hesitate to plan a Wednesday visit."],
                    ["h3", "Three checks before you visit"],
                    ["ol", [
                        "<strong>Check the official hours table</strong> — on Wednesdays the clinic keeps the weekday hours, 10:00–20:00.",
                        "<strong>Call</strong> — +82-32-435-3337 to confirm Wednesday hours and availability for the time you want.",
                        "<strong>Book</strong> — <a href=\"https://booking.naver.com/booking/13/bizes/1294886/items/6403393\" target=\"_blank\" rel=\"noopener\">Naver Booking</a> to set your time online and reduce waiting.",
                    ]],
                ],
            },
            {
                "id": "evening", "num": "03", "title": "Weekday evenings — open until 20:00",
                "sub": "A timetable for people planning a visit after work.",
                "blocks": [
                    ["p", "Weekdays (Mon–Fri) run 10:00–20:00, so a visit after leaving work around 18:00 is possible. Lunch is 13:00–14:00, so avoid that window when booking. The clinic runs on appointments, so setting your visit time in advance reduces waiting."],
                    ["table", {
                        "caption": "Example weekday evening visit (last appointment time 20:00)",
                        "head": ["Time", "Example plan"],
                        "rows": [
                            ["18:00 – 18:30", "Travel after work — walk from Incheon Bus Terminal Station or Arts Center Station, or use the building's free underground parking available"],
                            ["18:30 – 19:30", "Interview, consultation and treatment at your booked time"],
                            ["19:30 – 20:00", "Before closing — for late slots, confirm availability by phone"],
                        ],
                    }],
                ],
            },
            {
                "id": "saturday", "num": "04", "title": "Saturday 09:30–16:00 — no lunch break",
                "sub": "Open continuously from morning to afternoon.",
                "blocks": [
                    ["p", "On Saturday the clinic is open 09:30–16:00 continuously, without a lunch break. If weekdays are difficult, Saturday morning or afternoon can work for you. Saturday can fill up, so it is best to set a time in advance by phone +82-32-435-3337 or Naver Booking."],
                    ["ul", [
                        "Closed on Sundays and Korean public holidays.",
                        "Wednesday is a weekday, not a short Saturday — it keeps 10:00–20:00.",
                        "Calling +82-32-435-3337 before visiting is the surest way to confirm same-day hours and your appointment time.",
                    ]],
                ],
            },
            {
                "id": "plan", "num": "05", "title": "Choosing a day — think about the day after treatment",
                "sub": "The same treatment can fit differently into the week depending on the day you visit.",
                "blocks": [
                    ["p", "After injections, bruising, swelling, pain or a feeling of heat may appear; after device treatments, temporary redness and swelling. How much varies from person to person. If you have an important event the next day, ask about the treatment and recovery time at consultation, then choose your day."],
                    ["ul", [
                        "<strong>Friday evening</strong> — allows recovery time over the weekend.",
                        "<strong>Saturday</strong> — the next day is Sunday, when the clinic is closed, so it may put less strain on your week.",
                        "<strong>Wednesday or Thursday evening</strong> — you can visit after work before 20:00 and wrap up before the weekend.",
                    ]],
                ],
            },
            {
                "id": "booking", "num": "06", "title": "How to book",
                "sub": "Set a time by phone or through Naver Booking.",
                "blocks": [
                    ["cards", [
                        ("By phone", "<p><a href=\"tel:+82324353337\">+82-32-435-3337</a> — check hours, available times and same-day visits together.</p>"),
                        ("Naver Booking", "<p><a href=\"https://booking.naver.com/booking/13/bizes/1294886/items/6403393\" target=\"_blank\" rel=\"noopener\">Open Naver Booking</a> — choose a date and time online.</p>"),
                        ("Address · parking", "<p>8F Room 801, 126 Yesul-ro, Namdong-gu, Incheon (Link126, Guwol-dong) · free underground parking available · walk from Incheon Bus Terminal Station Exit 2 and Arts Center Station Exits 5·6</p>"),
                        ("By appointment", "<p>The clinic runs on appointments for smooth care. For a same-day visit, please check by phone.</p>"),
                    ]],
                ],
            },
        ],
        "faq": [
            ("Is Zero Clinic Incheon open on Wednesdays?",
             "Yes. On Wednesdays the clinic keeps the same weekday hours, 10:00–20:00 (lunch 13:00–14:00). Some map and search services still wrongly list Wednesday as a day off; calling +82-32-435-3337 before visiting is the surest way to confirm."),
            ("Until what time is the clinic open on weekdays?",
             "Weekdays (Mon–Fri) are 10:00–20:00, with lunch 13:00–14:00. Wednesdays keep the same hours."),
            ("What are Saturday hours and is there a lunch break?",
             "Saturday is 09:30–16:00, continuously, with no lunch break. Closed Sundays and Korean public holidays."),
            ("Can I visit after work, before 8 p.m.?",
             "Yes. Weekdays run until 20:00, so an after-work visit is possible. The clinic runs on appointments — setting your time in advance by phone +82-32-435-3337 or Naver Booking reduces waiting."),
            ("Are you open on Sundays or public holidays?",
             "No. The clinic is closed on Sundays and Korean public holidays. Please visit on weekdays 10:00–20:00, Wednesdays as usual, or Saturday 09:30–16:00."),
            ("Are same-day visits or same-day bookings possible?",
             "The clinic runs on appointments for smooth care, so please check same-day availability by phone +82-32-435-3337. Online booking is available through Naver Booking."),
            ("Is parking available?",
             "Free underground parking available. The clinic is also within walking distance of Incheon Metro Line 1 Incheon Bus Terminal Station Exit 2 and Arts Center Station Exits 5·6."),
        ],
        "related": [
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/", "Treatment Q&amp;A hub (English)", "Hours, treatment comparison and FAQ"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/guides/female-doctor/", "Female doctor guide", "Female medical director Dr. Hwang Hee-jae leads treatment"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/guides/songdo-cheongna-nonhyeon/", "Getting here", "From across Incheon, Seoul and nearby Gyeonggi cities"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/treatments/fat-dissolving/", "Fat-dissolving injection", "ZeroCut · ZeroThin · Sculpting Injection"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/treatments/onda-lifting/", "Onda Lifting 3 mm·7 mm", "2.45 GHz microwave · dermis · subcutaneous fat"),
        ],
    },
}


# --------------------------------------------------------------------------
# Guide 3: incheon-commute (kept at /guides/songdo-cheongna-nonhyeon/)
# --------------------------------------------------------------------------
COMMUTE_AREAS_KO = [
    {"@type": "AdministrativeArea", "name": "인천광역시"},
    {"@type": "AdministrativeArea", "name": "인천광역시 남동구"},
    {"@type": "Place", "name": "구월동"},
    {"@type": "Place", "name": "간석동"},
    {"@type": "Place", "name": "만수동"},
    {"@type": "Place", "name": "서창동"},
    {"@type": "AdministrativeArea", "name": "인천광역시 연수구"},
    {"@type": "Place", "name": "송도"},
    {"@type": "Place", "name": "동춘동"},
    {"@type": "Place", "name": "옥련동"},
    {"@type": "AdministrativeArea", "name": "인천광역시 부평구"},
    {"@type": "Place", "name": "부평"},
    {"@type": "Place", "name": "부평구청역"},
    {"@type": "AdministrativeArea", "name": "인천광역시 계양구"},
    {"@type": "Place", "name": "계양"},
    {"@type": "AdministrativeArea", "name": "인천광역시 미추홀구"},
    {"@type": "Place", "name": "주안동"},
    {"@type": "AdministrativeArea", "name": "인천광역시 서구"},
    {"@type": "Place", "name": "청라"},
    {"@type": "Place", "name": "검단"},
    {"@type": "Place", "name": "논현동"},
    {"@type": "AdministrativeArea", "name": "경기도 시흥시"},
    {"@type": "Place", "name": "정왕동"},
    {"@type": "Place", "name": "배곧"},
    {"@type": "Place", "name": "은계지구"},
    {"@type": "AdministrativeArea", "name": "경기도 안산시"},
    {"@type": "Place", "name": "안산 중앙동"},
    {"@type": "Place", "name": "안산 고잔동"},
    {"@type": "AdministrativeArea", "name": "경기도 부천시"},
    {"@type": "Place", "name": "부천 중동"},
    {"@type": "Place", "name": "부천 상동"},
    {"@type": "Place", "name": "부천역"},
    {"@type": "Place", "name": "부천 소사"},
    {"@type": "AdministrativeArea", "name": "경기도 광명시"},
    {"@type": "Place", "name": "광명 철산동"},
    {"@type": "Place", "name": "광명 하안동"},
    {"@type": "Place", "name": "광명 소하동"},
    {"@type": "Place", "name": "광명역"},
    {"@type": "Place", "name": "광명사거리역"},
    {"@type": "AdministrativeArea", "name": "경기도 김포시"},
    {"@type": "Place", "name": "김포 구래역"},
    {"@type": "AdministrativeArea", "name": "서울특별시"},
    {"@type": "Place", "name": "강남역"},
    {"@type": "Place", "name": "서초역"},
    {"@type": "Place", "name": "역삼역"},
    {"@type": "Place", "name": "잠실역"},
    {"@type": "Place", "name": "송파"},
    {"@type": "Place", "name": "여의도역"},
    {"@type": "Place", "name": "영등포역"},
    {"@type": "Place", "name": "서울역"},
    {"@type": "Place", "name": "시청역"},
    {"@type": "Place", "name": "홍대입구역"},
    {"@type": "Place", "name": "신촌역"},
    {"@type": "Place", "name": "마포"},
    {"@type": "Place", "name": "신도림역"},
    {"@type": "Place", "name": "구로디지털단지역"},
    {"@type": "Place", "name": "김포공항역"},
    {"@type": "Place", "name": "강서구"},
    {"@type": "Place", "name": "용산역"},
    {"@type": "Place", "name": "노원역"},
    {"@type": "Place", "name": "왕십리역"},
    {"@type": "Place", "name": "건대입구역"},
    {"@type": "Place", "name": "오목교역"},
    {"@type": "AdministrativeArea", "name": "경기도 파주시"},
    {"@type": "Place", "name": "운정중앙역"},
    {"@type": "Place", "name": "금촌역"},
    {"@type": "AdministrativeArea", "name": "경기도 의정부시"},
    {"@type": "Place", "name": "의정부역"},
    {"@type": "AdministrativeArea", "name": "경기도 고양시"},
    {"@type": "Place", "name": "일산"},
    {"@type": "Place", "name": "정발산역"},
    {"@type": "Place", "name": "대곡역"},
    {"@type": "AdministrativeArea", "name": "경기도 남양주시"},
    {"@type": "Place", "name": "별내역"},
    {"@type": "AdministrativeArea", "name": "경기도 안양시"},
    {"@type": "Place", "name": "안양역"},
    {"@type": "Place", "name": "범계역"},
    {"@type": "AdministrativeArea", "name": "경기도 군포시"},
    {"@type": "Place", "name": "산본역"},
    {"@type": "AdministrativeArea", "name": "경기도 의왕시"},
    {"@type": "Place", "name": "의왕역"},
    {"@type": "AdministrativeArea", "name": "경기도 과천시"},
    {"@type": "Place", "name": "과천역"},
    {"@type": "AdministrativeArea", "name": "경기도 수원시"},
    {"@type": "Place", "name": "수원역"},
    {"@type": "Place", "name": "광교중앙역"},
    {"@type": "AdministrativeArea", "name": "경기도 화성시"},
    {"@type": "Place", "name": "동탄역"},
    {"@type": "AdministrativeArea", "name": "경기도 성남시"},
    {"@type": "Place", "name": "판교역"},
    {"@type": "Place", "name": "야탑역"},
    {"@type": "Place", "name": "모란역"},
    {"@type": "AdministrativeArea", "name": "경기도 용인시"},
    {"@type": "Place", "name": "수지구청역"},
    {"@type": "Place", "name": "기흥역"},
    {"@type": "AdministrativeArea", "name": "경기도 하남시"},
    {"@type": "Place", "name": "미사역"},
    {"@type": "Place", "name": "경기도 광주시"},
    {"@type": "AdministrativeArea", "name": "경기도 오산시"},
    {"@type": "Place", "name": "오산역"},
    {"@type": "AdministrativeArea", "name": "경기도 평택시"},
    {"@type": "Place", "name": "평택역"},
    {"@type": "Place", "name": "인천터미널역"},
    {"@type": "Place", "name": "예술회관역"},
]
COMMUTE_AREAS_EN = [
    {"@type": "AdministrativeArea", "name": "Incheon"},
    {"@type": "Place", "name": "Namdong-gu, Incheon"},
    {"@type": "Place", "name": "Guwol-dong"},
    {"@type": "Place", "name": "Ganseok-dong"},
    {"@type": "Place", "name": "Mansu-dong"},
    {"@type": "Place", "name": "Seochang-dong"},
    {"@type": "Place", "name": "Yeonsu-gu, Incheon"},
    {"@type": "Place", "name": "Songdo"},
    {"@type": "Place", "name": "Dongchun-dong"},
    {"@type": "Place", "name": "Ongnyeon-dong"},
    {"@type": "Place", "name": "Bupyeong-gu, Incheon"},
    {"@type": "Place", "name": "Bupyeong"},
    {"@type": "Place", "name": "Bupyeong-gu Office Station"},
    {"@type": "Place", "name": "Gyeyang-gu, Incheon"},
    {"@type": "Place", "name": "Gyeyang"},
    {"@type": "Place", "name": "Michuhol-gu, Incheon"},
    {"@type": "Place", "name": "Juan-dong"},
    {"@type": "Place", "name": "Seo-gu, Incheon"},
    {"@type": "Place", "name": "Cheongna"},
    {"@type": "Place", "name": "Geomdan"},
    {"@type": "Place", "name": "Nonhyeon-dong"},
    {"@type": "Place", "name": "Siheung-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Jeongwang-dong"},
    {"@type": "Place", "name": "Baegot"},
    {"@type": "Place", "name": "Eungye district"},
    {"@type": "Place", "name": "Ansan-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Ansan Jungang-dong"},
    {"@type": "Place", "name": "Ansan Gojan-dong"},
    {"@type": "Place", "name": "Bucheon-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Bucheon Jung-dong"},
    {"@type": "Place", "name": "Bucheon Sang-dong"},
    {"@type": "Place", "name": "Bucheon Station"},
    {"@type": "Place", "name": "Bucheon Sosa"},
    {"@type": "Place", "name": "Gwangmyeong-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Cheolsan-dong, Gwangmyeong"},
    {"@type": "Place", "name": "Haan-dong, Gwangmyeong"},
    {"@type": "Place", "name": "Soha-dong, Gwangmyeong"},
    {"@type": "Place", "name": "Gwangmyeong Station"},
    {"@type": "Place", "name": "Gwangmyeong Sageori Station"},
    {"@type": "Place", "name": "Gimpo-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Gurae Station, Gimpo"},
    {"@type": "AdministrativeArea", "name": "Seoul"},
    {"@type": "Place", "name": "Gangnam Station"},
    {"@type": "Place", "name": "Seocho Station"},
    {"@type": "Place", "name": "Yeoksam Station"},
    {"@type": "Place", "name": "Jamsil Station"},
    {"@type": "Place", "name": "Songpa"},
    {"@type": "Place", "name": "Yeouido Station"},
    {"@type": "Place", "name": "Yeongdeungpo Station"},
    {"@type": "Place", "name": "Seoul Station"},
    {"@type": "Place", "name": "City Hall Station"},
    {"@type": "Place", "name": "Hongdae Entrance Station"},
    {"@type": "Place", "name": "Sinchon Station"},
    {"@type": "Place", "name": "Mapo"},
    {"@type": "Place", "name": "Sindorim Station"},
    {"@type": "Place", "name": "Guro Digital Complex Station"},
    {"@type": "Place", "name": "Gimpo International Airport Station"},
    {"@type": "Place", "name": "Gangseo-gu"},
    {"@type": "Place", "name": "Yongsan Station"},
    {"@type": "Place", "name": "Nowon Station"},
    {"@type": "Place", "name": "Wangsimni Station"},
    {"@type": "Place", "name": "Konkuk University Station"},
    {"@type": "Place", "name": "Omokgyo Station"},
    {"@type": "AdministrativeArea", "name": "Paju-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Unjeongjungang Station"},
    {"@type": "Place", "name": "Geumchon Station"},
    {"@type": "AdministrativeArea", "name": "Uijeongbu-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Uijeongbu Station"},
    {"@type": "AdministrativeArea", "name": "Goyang-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Ilsan"},
    {"@type": "Place", "name": "Jeongbalsan Station"},
    {"@type": "Place", "name": "Daegok Station"},
    {"@type": "AdministrativeArea", "name": "Namyangju-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Byeollae Station"},
    {"@type": "AdministrativeArea", "name": "Anyang-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Anyang Station"},
    {"@type": "Place", "name": "Beomgye Station"},
    {"@type": "AdministrativeArea", "name": "Gunpo-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Sanbon Station"},
    {"@type": "AdministrativeArea", "name": "Uiwang-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Uiwang Station"},
    {"@type": "AdministrativeArea", "name": "Gwacheon-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Gwacheon Station"},
    {"@type": "AdministrativeArea", "name": "Suwon-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Suwon Station"},
    {"@type": "Place", "name": "Gwanggyojungang Station"},
    {"@type": "AdministrativeArea", "name": "Hwaseong-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Dongtan Station"},
    {"@type": "AdministrativeArea", "name": "Seongnam-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Pangyo Station"},
    {"@type": "Place", "name": "Yatap Station"},
    {"@type": "Place", "name": "Moran Station"},
    {"@type": "AdministrativeArea", "name": "Yongin-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Suji-gu Office Station"},
    {"@type": "Place", "name": "Giheung Station"},
    {"@type": "AdministrativeArea", "name": "Hanam-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Misa Station"},
    {"@type": "Place", "name": "Gwangju-si, Gyeonggi-do"},
    {"@type": "AdministrativeArea", "name": "Osan-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Osan Station"},
    {"@type": "AdministrativeArea", "name": "Pyeongtaek-si, Gyeonggi-do"},
    {"@type": "Place", "name": "Pyeongtaek Station"},
    {"@type": "Place", "name": "Incheon Bus Terminal Station"},
    {"@type": "Place", "name": "Arts Center Station (Incheon)"},
]

COMMUTE = {
    "ko": {
        "title": "인천 전 권역·서울·수도권 인접 도시 통원 안내 | 제로의원 인천 — 인천터미널역 2번 출구·지하 무료주차 가능",
        "desc": "제로의원 인천 통원 안내입니다. 송도·청라·논현동 등 인천 전 권역과 서울, 부천·시흥·안산·광명·김포·수원 등 수도권 인접 도시에서 인천1호선·광역버스·자가용으로 오는 길과 소요 시간을 안내합니다. 인천터미널역 2번 출구 도보권, 지하 무료주차 가능. 전화 032-435-3337.",
        "og_title": "인천 전 권역·서울·수도권 인접 도시 통원 안내 | 제로의원 인천 — 인천터미널역 2번 출구·지하 무료주차 가능",
        "og_desc": "제로의원 인천 통원 안내입니다. 송도·청라·논현동 등 인천 전 권역과 서울, 부천·시흥·안산·광명·김포·수원 등 수도권 인접 도시에서 인천1호선·광역버스·자가용으로 오는 길과 소요 시간을 안내합니다. 인천터미널역 2번 출구 도보권, 지하 무료주차 가능. 전화 032-435-3337.",
        "eyebrow": "인천 전 권역 · 서울 전역 · 수도권 인접 도시 통원",
        "h1": "인천 전 권역·서울·수도권 인접 도시에서 통원하는 인천 구월동 클리닉<br>인천터미널역 2번 출구·예술회관역 5·6번 출구·지하 무료주차 가능",
        "lead": "제로의원 인천(제로의원 인천)은 인천 1호선 인천터미널역 2번 출구와 예술회관역 5·6번 출구에서 도보권에 있고 지하 무료주차 가능을 이용할 수 있어, 송도·청라·논현동은 물론 인천 전 권역(남동구 구월·간석·만수·서창, 연수구 동춘·옥련, 부평, 계양, 미추홀 주안, 서구 검단), 서울 전역(강남·서초, 잠실·송파, 여의도·영등포, 서울역·시청, 홍대·신촌·마포, 신도림·구로, 강서·김포공항, 용산, 노원·도봉, 왕십리, 건대, 목동), 경기도 인접 도시(부천·시흥·안산·광명·김포·파주·의정부·고양·남양주·안양·군포·의왕·과천·수원·화성·성남·용인·하남·광주·오산·평택)에서도 통원할 수 있습니다. 평일 10:00~20:00, 수요일 정상 진료, 토요일 09:30~16:00에 진료합니다.",
        "faq_name": "인천 전 권역·수도권 인접 지역 통원 자주 묻는 질문",
        "breadcrumb_name": "통원 안내 (인천 전 권역·수도권)",
        "sections": [
            {
                "id": "summary", "num": "01", "title": "핵심 요약",
                "sub": "인천 구월동 제로의원 인천 첫 방문 전에 꼭 확인하실 핵심 내용입니다.",
                "blocks": [
                    ["ul", [
                        "<strong>주소</strong> — 인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126)",
                        "<strong>지하철</strong> — 인천 1호선 <strong>인천터미널역 2번 출구</strong> 도보 약 5분 · <strong>예술회관역 5·6번 출구</strong> 도보 약 3분 (인천예술회관 맞은편 농협 건물 8층)",
                        "<strong>주차</strong> — <strong>지하 무료주차 가능</strong> · 내비게이션에 “인천광역시 남동구 예술로 126” 또는 “제로의원 인천”",
                        "<strong>인천 전 권역</strong> — 구월·간석·만수·서창(남동구), 송도·동춘·옥련(연수구), 부평, 계양, 주안(미추홀구), 청라·검단(서구), 논현동",
                        "<strong>서울 전역</strong> — 강남·서초, 잠실·송파, 여의도·영등포, 서울역·시청, 홍대·신촌·마포, 신도림·구로, 강서·김포공항, 용산, 목동, 왕십리, 건대, 노원",
                        "<strong>경기도 인접 도시</strong> — 시흥(정왕·배곧·은계), 안산(중앙·고잔), 부천(중동·상동·부천역·소사), 광명(철산·하안·소하·광명역·광명사거리), 김포, 파주(운정·금촌), 의정부, 고양(일산·대곡), 남양주(별내), 안양(범계), 군포(산본), 의왕, 과천, 수원(광교), 화성(동탄), 성남(판교·야탑·모란), 용인(수지·기흥), 하남(미사), 경기광주, 오산, 평택",
                        "<strong>진료시간</strong> — 평일 10:00~20:00 (점심 13:00~14:00) · 수요일 정상 진료 · 토요일 09:30~16:00 (점심시간 없이) · 일요일·공휴일 휴진",
                        "<strong>예약·전화</strong> — <a href=\"tel:+82324353337\">032-435-3337</a> · <a href=\"https://booking.naver.com/booking/13/bizes/1294886/items/6403393\" target=\"_blank\" rel=\"noopener\">네이버 예약</a>",
                    ]],
                ],
            },
            {
                "id": "location", "num": "02", "title": "위치와 역 출구",
                "sub": "인천 1호선 두 역에서 도보로 갈 수 있습니다.",
                "blocks": [
                    ["p", "주소는 인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126)입니다. 인천예술회관 맞은편 농협 건물 8층(링크126 8층)에 있습니다. 인천 1호선 인천터미널역 2번 출구에서 도보 약 5분, 예술회관역 5·6번 출구에서 도보 약 3분입니다."],
                    ["cards", [
                        ("인천터미널역 2번 출구", "<p>인천 1호선 — 도보 약 5분. 인천종합터미널·롯데백화점 방향에서 오실 때 편합니다.</p>"),
                        ("예술회관역 5·6번 출구", "<p>인천 1호선 — 도보 약 3분. 인천예술회관 맞은편 농협 건물 8층입니다.</p>"),
                        ("자가용·주차", "<p>지하 무료주차 가능. 수인분당선 원인재역·인천2호선·광역버스로도 환승해 올 수 있습니다.</p>"),
                        ("주변 안내", "<p>평일 20:00까지, 수요일 정상 진료, 토요일 09:30~16:00. 예약제로 운영합니다.</p>"),
                    ]],
                ],
            },
            {
                "id": "incheon", "num": "03", "title": "인천 전 권역에서 오는 길",
                "sub": "인천 1호선·인천 2호선·공항철도·수인분당선·버스 동선입니다. 소요 시간은 11:00 도착 기준 Google Maps 조회 값이며 교통 상황에 따라 달라집니다.",
                "blocks": [
                    ["table", {
                        "caption": "인천 전 권역 → 제로의원 인천 (대중교통 소요 시간)",
                        "head": ["출발 지역", "대중교통 동선", "소요 시간(도보 포함)"],
                        "rows": [
                            ["남동구 구월동", "인천터미널역 2번 출구 도보 약 5분 · 예술회관역 5·6번 출구 도보 약 3분", "도보 3~5분"],
                            ["남동구 간석", "인천 1호선 간석오거리역 → 인천터미널역 3정거장(약 6분) → 도보 약 6분", "약 15분"],
                            ["남동구 만수", "만수역 인근에서 6-1번 버스(약 13분 승차) → 인천터미널 방면 하차 후 도보", "약 30분 안팎"],
                            ["남동구 서창", "21번 버스(약 19분 승차) → 구월동 로데오·인천터미널 방면", "약 35~40분"],
                            ["연수구 송도", "인천 1호선 인천대입구역 → 인천터미널역 10정거장(약 19분) · 센트럴파크역 11정거장(약 20분) → 도보 약 6분", "약 25~28분"],
                            ["연수구 동춘", "인천 1호선 동춘역 → 인천터미널역 5정거장(약 9분) → 도보 약 6분", "약 15분"],
                            ["연수구 옥련", "111-2번 버스(약 24분 승차) → 인천터미널 방면 하차 후 도보", "약 45~50분"],
                            ["부평구 부평", "인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) → 도보 약 6분 · 부평구청역(7호선 환승) → 인천터미널역 8정거장(약 16분)", "약 18분"],
                            ["계양구 계양", "인천 1호선 계양역(공항철도 환승) → 인천터미널역 16정거장(약 32분) → 도보 약 6분", "약 38분"],
                            ["미추홀구 주안", "주안역에서 21번 버스(약 9분 승차) → 인천터미널 사거리 방면 하차 후 도보", "약 30분 안팎"],
                            ["서구 청라", "청라국제도시역 → 공항철도 2정거장(약 11분) → 계양역 → 인천 1호선 16정거장(약 32분) → 인천터미널역 → 도보 약 6분", "약 56분"],
                            ["서구 검단·검암", "공항철도 검암역 → 계양역 1정거장(약 6분) → 인천 1호선 16정거장(약 32분) → 도보 약 6분 (인천 2호선 검단오류~검암 구간은 인천시청역에서 인천 1호선 환승)", "약 51분"],
                            ["남동구 논현동", "수인분당선 인천논현역 → 원인재역 3정거장(약 6분) → 인천 1호선 4정거장(약 7분) → 인천터미널역 → 도보 약 6분", "약 30분 안팎"],
                        ],
                    }],
                    ["note", "<strong>자가용(인천 전 권역)</strong> — 동춘역 약 12분 · 주안역 약 14분 · 인천논현역 약 24분 · 부평역 약 27분 · 인천대입구역(송도) 약 28분 · 은계지구 약 32분 · 계양역·청라국제도시역·검암역은 고속도로 이용 시 약 40~60분 안팎(11:00 도착 기준 Google Maps, 교통 상황에 따라 달라짐). 지하 무료주차 가능 무료입니다."],
                ],
            },
            {
                "id": "gyeonggi", "num": "04", "title": "경기도 서부·남부 인접 지역에서 오는 길",
                "sub": "시흥 정왕·배곧·은계, 안산 중앙·고잔, 부천 중동·상동·부천역·소사, 광명(철산·하안·소하·광명역), 김포에서 오는 동선입니다.",
                "blocks": [
                    ["table", {
                        "caption": "경기도 인접 지역 → 제로의원 인천 (대중교통 소요 시간)",
                        "head": ["출발 지역", "대중교통 동선", "소요 시간(도보 포함)"],
                        "rows": [
                            ["시흥 정왕", "정왕역(수인분당선) → 원인재역 8정거장(약 19분) → 인천 1호선 원인재역 → 인천터미널역 4정거장(약 6분) → 도보 약 6분", "약 43분"],
                            ["시흥 배곧", "배곧에서 오이도역까지 도보 약 9분 → 수인분당선 오이도역 → 원인재역 7정거장(약 15분) → 인천 1호선 4정거장(약 7분) → 도보 약 6분", "약 49분"],
                            ["시흥 은계", "은계지구에서 22번 버스(약 38분 승차) → 롯데백화점(인천터미널) 하차 후 도보", "약 65~70분"],
                            ["안산 중앙", "중앙역(수인분당선) → 원인재역 13정거장(약 32분) → 인천 1호선 4정거장(약 6분) → 도보 약 6분", "약 54분"],
                            ["안산 고잔", "고잔역(수인분당선) → 원인재역 12정거장(약 30분) → 인천 1호선 4정거장(약 6분) → 도보 약 6분", "약 53분"],
                            ["부천 중동", "중동역(경인선 1호선) → 부평역 3정거장(약 6분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) → 도보 약 6분", "약 39분"],
                            ["부천 상동", "상동역(7호선) → 부평구청역 3정거장(약 6분) → 인천 1호선 부평구청역 → 인천터미널역 8정거장(약 16분) → 도보 약 6분", "약 30분"],
                            ["부천 부천역", "부천역(경인선 1호선) → 부평역 2정거장(약 7분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) → 도보 약 6분", "약 32분"],
                            ["부천 소사", "소사역(경인선 1호선) → 부평역 5정거장(약 11분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) → 도보 약 6분", "약 52분"],
                            ["부천 시청·중앙", "부천시청역(7호선) → 부평구청역 4정거장(약 7분) → 인천 1호선 8정거장(약 16분) → 도보 약 6분", "약 31분"],
                            ["광명 철산", "철산역(7호선) → 부평구청역 12정거장(약 26분) → 인천 1호선 부평구청역 → 인천터미널역 8정거장(약 16분) → 도보 약 6분", "약 52분"],
                            ["광명 하안", "하안동에서 504번 버스(약 6분 승차) → 철산역(7호선) → 부평구청역 12정거장(약 26분) → 인천 1호선 8정거장(약 16분) → 도보 약 6분", "약 75분"],
                            ["광명 소하", "소하동에서 3001번 버스(약 53분 승차) → 주안7동 → 36번 버스(약 7분 승차) → 롯데백화점(인천터미널) 하차 후 도보", "약 100~105분(자가용 권장)"],
                            ["광명 광명역", "광명역(경인선 1호선) → 구로역 4정거장(약 15분) → 1호선 구로역 → 부평역 5정거장(약 19분) → 인천 1호선 6정거장(약 12분) → 도보 약 6분", "약 75분"],
                            ["광명사거리", "광명사거리역(7호선) → 부평구청역 11정거장(약 23분) → 인천 1호선 8정거장(약 16분) → 도보 약 6분", "약 47분"],
                            ["김포 구래", "구래역(김포골드라인) → 김포공항역 8정거장(약 29분) → 공항철도 김포공항역 → 계양역 1정거장(약 6분) → 인천 1호선 계양역 → 인천터미널역 16정거장(약 32분) → 도보 약 6분", "약 81분"],
                        ],
                    }],
                    ["note", "<strong>자가용(경기도 인접 지역)</strong> — 광명역 약 31분 · 하안동 약 32분 · 소하동 약 35분 · 광명사거리역 약 37분 · 철산역 약 42분 · 부천역 약 37분 · 정왕역 약 37분 · 부천시청역 약 40분 · 안산 중앙역 약 42분 · 배곧 약 28분 · 은계 약 32분 · 김포 구래역 약 61분(11:00 도착 기준 Google Maps · 교통 상황에 따라 달라짐). 부천·광명에서는 수도권제1순환고속도로(장수IC)와 제2경인고속도로(남동IC), 무네미로·인주대로·예술로 동선을 주로 이용합니다."],
                    ["h3", "광명(철산·하안·소하·광명역)에서 오는 길 — 정리"],
                    ["p", "광명에서는 7호선(철산역·광명사거리역), 경인선 1호선(광명역·구로역 환승), 버스(하안동 504번, 소하동 3001번·36번), 자가용으로 올 수 있습니다. 철산역에서는 7호선으로 부평구청역까지 12정거장(약 26분) 간 뒤 인천 1호선으로 환승해 인천터미널역까지 8정거장(약 16분) 이동하면 도보 약 6분으로 병원에 닿습니다(약 52분). 광명사거리역은 약 47분, 광명역에서는 경인선 1호선으로 구로역·부평역을 거쳐 인천 1호선으로 환승해 약 75분이 걸립니다. 하안동은 504번 버스로 철산역까지 간 뒤 7호선·인천 1호선을 환승해 약 75분, 소하동은 3001번·36번 버스로 약 100~105분이 걸리므로 자가용을 권합니다. 자가용은 광명역 약 31분, 하안동 약 32분, 소하동 약 35분, 광명사거리역 약 37분, 철산역 약 42분(제2경인고속도로 남동IC 방면, 교통 상황에 따라 다름)이며 지하 무료주차 가능합니다."],
                    ["h3", "부천에서 오는 길 — 정리"],
                    ["p", "부천은 경인선 1호선(부천역·중동역·소사역)과 7호선(부천시청역·상동역 등) 두 축으로 올 수 있습니다. 부천역에서는 경인선으로 부평역까지 2정거장(약 7분) 간 뒤 인천 1호선으로 환승해 인천터미널역까지 6정거장(약 12분) 이동하면 도보 약 6분으로 병원에 닿습니다(총 약 32분). 상동역·부천시청역에서는 7호선으로 부평구청역까지 간 뒤 인천 1호선으로 환승하면 약 30분 안팎입니다. 자가용은 약 11~12km, 35~40분 안팎이며 지하 무료주차 가능합니다."],
                    ["h3", "김포에서 오는 길 — 정리"],
                    ["p", "김포는 김포골드라인 구래역에서 김포공항역까지 8정거장(약 29분) 간 뒤 공항철도로 계양역 1정거장(약 6분), 인천 1호선으로 인천터미널역까지 16정거장(약 32분) 이동해 도보 약 6분이면 병원에 닿습니다(약 81분). 자가용은 구래역 기준 약 61분(약 31km)이며, 지하 무료주차 가능합니다. 김포공항역에서 바로 출발하는 경우에는 공항철도·인천 1호선으로 약 49분입니다(아래 서울 전역 안내 참고)."],
                ],
            },
            {
                "id": "seoul", "num": "05", "title": "서울 전역에서 오는 길",
                "sub": "강남·서초, 잠실·송파, 여의도·영등포, 서울역·시청, 홍대·신촌·마포, 신도림·구로, 강서·김포공항 등 서울 주요 거점에서 오는 동선입니다. 소요 시간은 11:00 도착 기준 Google Maps 조회 값이며 교통 상황에 따라 달라집니다.",
                "blocks": [
                    ["table", {
                        "caption": "서울 주요 거점 → 제로의원 인천 (대중교통 소요 시간)",
                        "head": ["출발 지역", "대중교통 동선", "소요 시간(도보 포함)"],
                        "rows": [
                            ["강남·서초", "2호선 강남역 → 신도림역 12정거장(약 27분) → 1호선 신도림역 → 부평역 6정거장(약 22분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) → 도보 약 6분", "약 77분"],
                            ["잠실·송파", "1801번 광역버스 잠실역 → 인천터미널(약 67분 승차) → 도보 약 7분 · 또는 2호선 강변역 → 동서울종합터미널 시외버스 → 인천터미널", "약 76분(시외버스 이용 시 약 89분)"],
                            ["여의도·영등포", "9호선 여의도역 → 노량진역 1정거장(약 3분) → 1호선 노량진역 → 부평역 10정거장(약 31분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) → 도보 약 6분", "약 67분"],
                            ["서울역·시청", "1호선 서울역(시청역) → 신도림역 7(8)정거장(약 18~20분) → 1호선 부평역까지 6정거장(약 22분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) · 또는 서울역에서 공항철도 → 계양역 → 인천 1호선", "약 69~72분"],
                            ["홍대·신촌·마포", "공항철도 홍대입구역 → 계양역 4정거장(약 21분) → 인천 1호선 계양역 → 인천터미널역 16정거장(약 32분) → 도보 약 6분 (신촌역은 2호선 신촌역 → 신도림역 → 1호선 → 인천 1호선, 약 73분)", "약 66분(홍대입구) · 약 73분(신촌)"],
                            ["신도림·구로", "1호선 신도림역 → 부평역 6정거장(약 22분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) → 도보 약 6분 (구로디지털단지역은 2호선으로 신도림역까지 2정거장, 약 54분)", "약 61분(신도림) · 약 54분(구로디지털단지)"],
                            ["강서·김포공항", "공항철도 김포공항역 → 계양역 1정거장(약 6분) → 인천 1호선 계양역 → 인천터미널역 16정거장(약 32분) → 도보 약 6분", "약 49분"],
                            ["용산", "1호선 용산역 → 부평역 11정거장(약 34분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) → 도보 약 6분", "약 61분"],
                            ["목동·양천", "5호선 오목교역 → 김포공항역 9정거장(약 18분) → 공항철도 김포공항역 → 계양역 1정거장(약 6분) → 인천 1호선 계양역 → 인천터미널역 16정거장(약 32분)", "약 69분"],
                            ["왕십리·성동", "2호선 왕십리역 → 신도림역 17정거장(약 33분) → 1호선 신도림역 → 부평역 6정거장(약 22분) → 인천 1호선 6정거장(약 12분) → 도보 약 6분", "약 85분"],
                            ["건대·광진", "2호선 건대입구역 → 강변역 2정거장(약 4분) → 동서울종합터미널 시외버스 → 인천터미널 70분", "약 88분"],
                            ["노원·도봉", "4호선 노원역 → 서울역 15정거장(약 32분) → 공항철도 서울역 → 계양역 6정거장(약 29분) → 인천 1호선 계양역 → 인천터미널역 16정거장(약 32분) · 또는 7호선 노원역 → 부평구청역 46정거장 → 인천 1호선", "약 116~119분"],
                        ],
                    }],
                    ["note", "<strong>자가용(서울)</strong> — 강남역 약 55분 · 잠실역 약 67분 · 여의도역 약 60분 · 서울역 약 70분 · 시청역 약 75분 · 홍대입구역 약 70분 · 신촌역 약 82분 · 신도림역 약 54분 · 구로디지털단지역 약 56분 · 김포공항역 약 60분 · 용산역 약 63분 · 노원역 약 95분(11:00 도착 기준 TMAP · 교통 상황에 따라 달라짐). 강남·서초는 경부고속도로·강남순환로·서해안고속도로·제2경인고속도로(남동IC), 서울 도심은 1호선·공항철도 방면 도로와 제2경인고속도로(남동IC)를 주로 이용합니다."],
                    ["h3", "서울에서 오는 길 — 정리"],
                    ["p", "서울에서는 2호선·1호선·인천 1호선을 차례로 환승하는 동선(강남·서초·신촌·신도림·구로·왕십리)과 공항철도로 계양역까지 간 뒤 인천 1호선으로 갈아타는 동선(홍대입구·김포공항·서울역·노원)이 기본입니다. 강남역에서는 2호선으로 신도림역까지 12정거장(약 27분), 1호선으로 부평역까지 6정거장(약 22분), 인천 1호선으로 인천터미널역까지 6정거장(약 12분) 이동해 도보 약 6분이면 병원에 닿습니다(약 77분). 잠실역에서는 1801번 광역버스로 인천터미널까지 약 67분을 달려와 도보 약 7분이면 도착합니다(약 76분). 김포공항역에서는 공항철도로 계양역 1정거장(약 6분), 인천 1호선으로 16정거장(약 32분)을 더해 약 49분으로 서울 거점 중 가장 짧습니다. 역삼·도곡·양재·서초구청 방면에는 M6439 광역버스(인천터미널 방면, 배차 30~130분)도 있으나 배차가 길어 지하철 환승 동선이 대기 부담이 적어 안정적입니다. M6405·M6450 광역버스는 강남·삼성·양재에서 송도·센트럴파크 방면으로 운행합니다."],
                ],
            },
            {
                "id": "north", "num": "06", "title": "경기 북부(파주·고양·의정부·남양주)에서 오는 길",
                "sub": "파주(운정·금촌), 고양(일산·대곡), 의정부, 남양주(별내)에서 오는 동선입니다. 소요 시간은 11:00 도착 기준 Google Maps 조회 값이며 교통 상황에 따라 달라집니다.",
                "blocks": [
                    ["table", {
                        "caption": "경기 북부 → 제로의원 인천 (대중교통 소요 시간)",
                        "head": ["출발 지역", "대중교통 동선", "소요 시간(도보 포함)"],
                        "rows": [
                            ["고양 대곡", "서해선 대곡역 → 김포공항역 2정거장(약 10분) → 공항철도 김포공항역 → 계양역 1정거장(약 6분) → 인천 1호선 계양역 → 인천터미널역 16정거장(약 32분) → 도보 약 6분", "약 65분"],
                            ["고양 일산(정발산)", "3호선 정발산역 → 대곡역 3정거장(약 8분) → 서해선 대곡역 → 김포공항역 2정거장(약 10분) → 공항철도 계양역 1정거장(약 6분) → 인천 1호선 계양역 → 인천터미널역 16정거장(약 32분)", "약 79분"],
                            ["파주 운정중앙", "GTX-A 운정중앙역 → 대곡역 2정거장(약 9분) → 서해선 대곡역 → 김포공항역 2정거장(약 10분) → 공항철도 계양역 1정거장(약 6분) → 인천 1호선 계양역 → 인천터미널역 16정거장(약 32분) → 도보 약 6분", "약 87분"],
                            ["파주 금촌", "경의중앙선 금촌역 → 대곡역 9정거장(약 23분) → 서해선 대곡역 → 김포공항역 2정거장(약 10분) → 공항철도 계양역 1정거장(약 6분) → 인천 1호선 계양역 → 인천터미널역 16정거장(약 32분)", "약 97분"],
                            ["의정부", "1호선 의정부역 → 부평역 37정거장(약 94분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) → 도보 약 6분 (신도림역 환승 동선은 약 125분)", "약 124~125분"],
                            ["남양주 별내", "ITX-청춘 별내역 → 용산역 14정거장(약 34분) → 1호선 용산역 → 부평역 11정거장(약 34분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분)", "약 104분"],
                        ],
                    }],
                    ["note", "<strong>자가용(경기 북부)</strong> — 고양 대곡역 약 68분 · 정발산역 약 76분 · 파주 운정중앙역 약 82분 · 금촌역 약 89분 · 의정부역 약 93분 · 남양주 별내역 약 86분(11:00 도착 기준 TMAP · 교통 상황에 따라 달라짐). 파주·고양은 자유로와 수도권제1순환고속도로(장수·노오지IC 방면), 의정부·남양주는 수도권제1순환고속도로(호원·장수IC)와 제2경인고속도로(남동IC)를 주로 이용합니다."],
                    ["h3", "파주·고양·의정부에서 오는 길 — 정리"],
                    ["p", "파주·고양 방면은 GTX-A·경의중앙선·3호선으로 대곡역에 모인 뒤 서해선으로 김포공항역까지 2정거장(약 10분), 공항철도로 계양역까지 1정거장(약 6분), 인천 1호선으로 인천터미널역까지 16정거장(약 32분) 이동하는 동선이 가장 빠릅니다. 운정중앙역에서 약 87분, 금촌역에서 약 97분, 일산 정발산역에서 약 79분, 대곡역에서 약 65분이 걸립니다. 의정부는 1호선으로 부평역까지 37정거장(약 94분) 간 뒤 인천 1호선으로 환승해 약 124분, 남양주 별내는 ITX-청춘으로 용산역까지 간 뒤 1호선·인천 1호선으로 환승해 약 104분입니다."],
                ],
            },
            {
                "id": "south", "num": "07", "title": "경기 남부·동부(안양·군포·의왕·과천·수원·화성·성남·용인·하남·광주·오산·평택)에서 오는 길",
                "sub": "안양(범계), 군포(산본), 의왕, 과천, 수원(광교), 화성(동탄), 성남(판교·야탑·모란), 용인(수지·기흥), 하남(미사), 경기광주, 오산, 평택에서 오는 동선입니다. 소요 시간은 11:00 도착 기준 Google Maps 조회 값이며 교통 상황에 따라 달라집니다.",
                "blocks": [
                    ["table", {
                        "caption": "경기 남부·동부 → 제로의원 인천 (대중교통 소요 시간)",
                        "head": ["출발 지역", "대중교통 동선", "소요 시간(도보 포함)"],
                        "rows": [
                            ["안양", "1호선 안양역 → 구로역 6정거장(약 18분) → 1호선 구로역 → 부평역 5정거장(약 19분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) → 도보 약 6분", "약 69분"],
                            ["안양 범계·평촌", "8839번 광역버스 범계역(동안경찰서) → 인천터미널(약 31분 승차) → 도보 약 7분", "약 41분"],
                            ["군포 산본", "4호선 산본역 → 오이도역 12정거장(약 33분) → 수인분당선 오이도역 → 원인재역 7정거장(약 15분) → 인천 1호선 원인재역 → 인천터미널역 4정거장(약 7분) → 도보 약 6분", "약 84분"],
                            ["의왕", "1호선 의왕역 → 구로역 11정거장(약 32분) → 1호선 구로역 → 부평역 5정거장(약 19분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) → 도보 약 6분", "약 85분"],
                            ["과천", "4호선 과천역 → 사당역 5정거장(약 11분) → 2호선 사당역 → 신도림역 8정거장(약 18분) → 1호선 신도림역 → 부평역 6정거장(약 22분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분)", "약 83분"],
                            ["수원", "경부선 수원역 → 영등포역(약 20분) → 1호선 영등포역 → 부평역 7정거장(약 24분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) · 또는 수인분당선 수원역 → 원인재역 20정거장(약 58분) → 인천 1호선", "약 78분(수인분당선 이용 시 약 83분)"],
                            ["수원 광교중앙", "신분당선 광교중앙역 → 강남역 11정거장(약 36분) → 2호선 강남역 → 신도림역 12정거장(약 28분) → 1호선 신도림역 → 부평역 6정거장(약 22분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) · 또는 11번 버스 수원역 → 수인분당선 → 인천 1호선", "약 121분"],
                            ["화성 동탄", "GTX-A 동탄역 → 구성역 1정거장(약 7분) → 수인분당선 구성역 → 원인재역 30정거장(약 84분) → 인천 1호선 원인재역 → 인천터미널역 4정거장(약 6분) · 또는 GTX-A 수서역 → 수인분당선 → 1801번 버스", "약 132~133분"],
                            ["성남 판교", "신분당선 판교역 → 강남역 4정거장(약 15분) → 2호선 강남역 → 신도림역 12정거장(약 28분) → 1호선 신도림역 → 부평역 6정거장(약 22분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분) · 또는 경강선·수인분당선 → 가천대역 → 1801번 버스", "약 103분(1801번 버스 이용 시 약 115분)"],
                            ["성남 야탑", "수인분당선 야탑역 → 가천대역 3정거장(약 7분) → 1801번 광역버스 가천대역 → 인천터미널(약 58분 승차) → 도보 약 7분", "약 101분"],
                            ["성남 모란", "수인분당선 모란역 → 가천대역 2정거장(약 4분) → 1801번 광역버스 가천대역 → 인천터미널(약 58분 승차) → 도보 약 7분", "약 98분"],
                            ["용인 수지구청", "신분당선 수지구청역 → 강남역 8정거장(약 27분) → 2호선 강남역 → 신도림역 12정거장(약 28분) → 1호선 신도림역 → 부평역 6정거장(약 22분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분)", "약 114분"],
                            ["용인 기흥", "수인분당선 기흥역 → 원인재역 28정거장(약 79분) → 인천 1호선 원인재역 → 인천터미널역 4정거장(약 6분) → 도보 약 6분", "약 101분"],
                            ["하남 미사", "5호선 미사역 → 광나루역 9정거장(약 19분) → 95번 버스 광나루역 → 강변역 → 동서울종합터미널 시외버스 → 인천터미널 70분 · 또는 5호선 공덕역 → 공항철도 계양역 → 인천 1호선", "약 118~125분"],
                            ["경기광주", "경강선 경기광주역 → 이매역 2정거장(약 10분) → 수인분당선 이매역 → 가천대역 4정거장(약 10분) → 1801번 광역버스 가천대역 → 인천터미널(약 58분 승차)", "약 119분"],
                            ["오산", "1호선 오산역 → 송탄역 2정거장(약 7분) → 평택·인천 시외버스 송탄 → 인천터미널(약 70분 승차) → 도보", "약 110분"],
                            ["평택", "경부선 평택역 → 영등포역(약 41분) → 1호선 영등포역 → 부평역 7정거장(약 24분) → 인천 1호선 부평역 → 인천터미널역 6정거장(약 12분)", "약 98분"],
                        ],
                    }],
                    ["note", "<strong>자가용(경기 남부·동부)</strong> — 안양역 약 43분 · 범계역 약 39분 · 산본역 약 36분 · 의왕역 약 44분 · 과천역 약 48분 · 수원역 약 61분 · 광교중앙역 약 51분 · 동탄역 약 73분 · 판교역 약 48분 · 야탑역 약 57분 · 모란역 약 47분 · 수지구청역 약 59분 · 기흥역 약 63분 · 미사역 약 78분 · 경기광주역 약 61분 · 오산역 약 74분 · 평택역 약 90분(11:00 도착 기준 TMAP · 교통 상황에 따라 달라짐). 안양·군포·의왕·과천·수원·화성은 제2경인고속도로(남동IC)와 영동고속도로·수도권제1순환고속도로(산본·군포·양촌IC), 성남·용인·광주·하남·평택은 수도권제1순환고속도로(판교·산성·상일IC)와 제2경인고속도로(남동IC)를 주로 이용합니다."],
                    ["h3", "경기 남부·동부에서 오는 길 — 정리"],
                    ["p", "안양·군포·의왕·과천은 1호선·4호선으로 부평역 또는 사당·신도림역을 거쳐 인천 1호선으로 갈아타는 동선이 기본입니다. 안양역에서 1호선으로 구로역·부평역을 거쳐 약 69분, 범계역에서는 8839번 광역버스로 인천터미널까지 약 41분, 산본역은 4호선 오이도역·수인분당선 원인재역 환승으로 약 84분, 과천역은 4호선 사당역·2호선 신도림역 환승으로 약 83분, 의왕역은 1호선으로 약 85분이 걸립니다. 수원역은 경부선으로 영등포역까지 20분 간 뒤 1호선·인천 1호선으로 환승해 약 78분(수인분당선으로 원인재역까지 가면 약 83분)이고, 광교중앙역은 약 121분입니다. 화성 동탄역은 GTX-A 구성역에서 수인분당선으로 원인재역까지 가는 동선이 약 132분, 성남 판교역은 신분당선·2호선·1호선·인천 1호선으로 약 103분, 야탑역·모란역은 수인분당선으로 가천대역까지 간 뒤 1801번 광역버스로 약 98~101분, 용인 수지구청역은 약 114분, 기흥역은 수인분당선으로 원인재역까지 가 약 101분입니다. 하남 미사역은 약 118~125분, 경기광주역은 약 119분, 오산역은 약 110분, 평택역은 약 98분입니다."],
                ],
            },
            {
                "id": "drive", "num": "08", "title": "자가용·주차 안내",
                "sub": "지하 무료주차 가능합니다.",
                "blocks": [
                    ["ul", [
                        "<strong>내비게이션</strong> — “인천광역시 남동구 예술로 126” 또는 “제로의원 인천” 검색",
                        "<strong>주차</strong> — 지하 무료주차 가능 · 주차 후 8층 801호로 이동",
                        "<strong>고속도로</strong> — 수도권제1순환고속도로 장수IC, 제2경인고속도로 남동IC, 인천국제공항고속도로 방면에서 진입",
                        "<strong>인천국제공항</strong> — 차 또는 공항 리무진버스로 약 1시간(교통 상황에 따라 다름)",
                    ]],
                    ["note", "<strong>주차 안내</strong> — 퇴근 시간대와 주말에는 주변 도로가 붐빌 수 있으니, 예약 시간보다 조금 여유 있게 도착하시는 것을 권합니다."],
                ],
            },
            {
                "id": "rhythm", "num": "09", "title": "통원 리듬 — 오래 다니는 조건",
                "sub": "거리보다 ‘계속 갈 수 있는 일정’이 중요합니다.",
                "blocks": [
                    ["p", "지방분해주사나 장비 시술은 한 번으로 끝나지 않고 간격을 두고 반복하는 경우가 많습니다. 제로의원 인천은 예약제로 운영하므로, 평일 20:00까지 진료·수요일 정상 진료·토요일 09:30~16:00 시간대를 활용해 본인 일정에 맞는 통원 리듬을 만들면 좋습니다."],
                    ["table", {
                        "caption": "6개월 통원 시간 예산 (왕복 이동 + 진료·대기 40~60분 가정, 참고용)",
                        "head": ["통원 주기", "6개월 방문 횟수", "예상 소요 시간"],
                        "rows": [
                            ["월 1회", "6회", "약 10~12시간"],
                            ["월 2회", "12회", "약 19~23시간"],
                            ["격주", "13회", "약 21~25시간"],
                            ["주 1회", "26회", "약 42~50시간"],
                        ],
                    }],
                    ["p", "편도 이동 시간이 길수록 주 1회보다 격주·월 1회 리듬이 현실적일 수 있습니다. 자가용·대중교통 어느 쪽이 본인에게 맞는지는 아래 FAQ의 지역별 소요 시간을 참고해 정하세요."],
                ],
            },
        ],
        "faq": [
            ("송도·청라·논현동 등 인천 각 지역과 서울·수도권 인접 도시에서도 통원할 수 있나요?",
             "네. 제로의원 인천은 인천 1호선 인천터미널역 2번 출구·예술회관역 5·6번 출구 도보권에 있고 지하 무료주차 가능을 이용할 수 있어 인천 전 권역은 물론 서울 전역(강남·서초, 잠실·송파, 여의도·영등포, 서울역·시청, 홍대·신촌·마포, 신도림·구로, 강서·김포공항, 용산, 노원, 왕십리, 건대, 목동)과 경기도 인접 도시(시흥·안산·부천·광명·김포·파주·의정부·고양·남양주·안양·군포·의왕·과천·수원·화성·성남·용인·하남·광주·오산·평택)에서도 통원할 수 있습니다. 주소는 인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126)입니다."),
            ("송도에서 구월동까지 얼마나 걸리나요?",
             "인천 1호선 인천대입구역에서 인천터미널역까지 10정거장으로 약 19분이며, 도보를 포함하면 약 25분입니다. 센트럴파크역에서는 11정거장 약 20분(도보 포함 약 28분)이고, 자가용으로는 약 10km, 20~30분 안팎입니다. 소요 시간은 조회 시점과 교통 상황에 따라 달라질 수 있습니다."),
            ("청라에서 구월동까지 어떻게 가나요?",
             "청라국제도시역에서 공항철도로 2정거장(약 11분) 계양역까지 간 뒤 인천 1호선으로 환승해 16정거장(약 32분) 인천터미널역에 내리면, 도보 약 6분으로 병원에 닿습니다. 대중교통 약 56분이며, 자가용은 교통 상황에 따라 40~60분 안팎입니다."),
            ("논현동에서 구월동까지 얼마나 걸리나요?",
             "인천논현역에서 수인분당선으로 3정거장(약 6분) 원인재역까지 간 뒤 인천 1호선으로 환승해 4정거장(약 7분) 인천터미널역까지 가면, 도보 약 6분으로 병원에 닿습니다. 도보를 포함해 약 30분 안팎입니다."),
            ("부천에서 제로의원 인천까지 어떻게 가나요?",
             "부천역에서는 경인선 1호선으로 부평역까지 2정거장(약 7분) 간 뒤 인천 1호선으로 환승해 인천터미널역까지 6정거장(약 12분) 이동하면 도보 약 6분으로 도착합니다(총 약 32분). 부천시청역·상동역에서는 7호선으로 부평구청역까지 간 뒤 인천 1호선으로 환승하면 약 30분 안팎이며, 중동역은 약 39분, 소사역은 약 52분입니다. 자가용은 약 11~12km, 35~40분 안팎입니다."),
            ("시흥·안산에서도 통원할 수 있나요?",
             "네. 시흥 정왕역과 배곧(오이도역), 안산 중앙역·고잔역에서는 수인분당선으로 원인재역까지 간 뒤 인천 1호선으로 환승해 인천터미널역에 내리면 됩니다. 조회 시점 기준 약 43~54분이 걸리며, 시흥 은계지구에서는 22번 버스로 인천터미널까지 약 65~70분입니다."),
            ("인천 다른 구(간석·만수·서창·동춘·옥련·부평·계양·주안·검단)에서도 올 수 있나요?",
             "네. 간석오거리역·동춘역·부평역은 인천 1호선으로 환승 없이 인천터미널역까지 이동할 수 있고, 계양역·검암역은 공항철도에서 인천 1호선으로 환승합니다. 만수역·주안역·서창동·옥련동은 버스로 올 수 있습니다. 도보를 포함한 소요 시간은 약 15~50분 안팎입니다."),
            ("광명·김포·파주·의정부에서도 올 수 있나요?",
             "네. 광명 철산역에서는 7호선으로 부평구청역까지 12정거장(약 26분) 간 뒤 인천 1호선으로 환승해 인천터미널역까지 8정거장(약 16분) 이동합니다(약 52분). 광명사거리역은 약 47분, 광명역(경인선 1호선·구로역 환승)은 약 75분, 하안동(504번 버스→철산역)은 약 75분, 소하동(3001번·36번 버스)은 약 100~105분이 걸립니다. 자가용은 광명역 약 31분·하안동 약 32분·소하동 약 35분·광명사거리역 약 37분·철산역 약 42분입니다. 김포 구래역에서는 김포골드라인으로 김포공항역까지 8정거장(약 29분) 간 뒤 공항철도·인천 1호선을 차례로 환승해 약 81분(자가용 약 61분)입니다. 파주 운정중앙역에서는 GTX-A로 대곡역까지 2정거장(약 9분), 서해선으로 김포공항역까지 2정거장(약 10분), 공항철도 계양역, 인천 1호선 순으로 환승해 약 87분이고 금촌역은 경의중앙선으로 약 97분입니다. 의정부역에서는 1호선으로 부평역까지 37정거장(약 94분) 간 뒤 인천 1호선으로 환승해 약 124분입니다. 자가용은 파주 운정중앙역 약 82분, 의정부역 약 93분입니다."),
            ("서울에서도 통원할 수 있나요? 강남·잠실·여의도에서는 어떻게 오나요?",
             "네. 서울에서는 2호선·1호선·인천 1호선 환승 동선과 공항철도·인천 1호선 동선으로 올 수 있습니다. 강남역에서는 2호선으로 신도림역까지 12정거장(약 27분), 1호선으로 부평역까지 6정거장(약 22분), 인천 1호선으로 인천터미널역까지 6정거장(약 12분) 이동해 약 77분, 잠실역에서는 1801번 광역버스로 약 76분, 여의도역은 9호선 노량진역·1호선 환승으로 약 67분, 서울역·시청역은 1호선 환승으로 약 69~72분, 홍대입구역은 공항철도 계양역 환승으로 약 66분, 신도림역은 약 61분, 구로디지털단지역은 약 54분, 김포공항역은 공항철도·인천 1호선으로 약 49분이 걸립니다. 자가용은 강남역 약 55분, 잠실역 약 67분, 여의도역 약 60분, 서울역 약 70분, 김포공항역 약 60분입니다."),
            ("고양(일산)·안양·수원·성남(분당)·용인 등 경기 다른 도시에서도 통원할 수 있나요?",
             "네. 고양은 서해선 대곡역에서 김포공항역·계양역을 거쳐 약 65분, 일산 정발산역에서 약 79분입니다. 안양역은 1호선으로 약 69분, 범계역은 8839번 광역버스로 약 41분, 군포 산본역은 4호선·수인분당선 환승으로 약 84분, 의왕역은 약 85분, 과천역은 4호선·2호선·1호선 환승으로 약 83분입니다. 수원역은 경부선·1호선 환승으로 약 78분(수인분당선 이용 시 약 83분), 광교중앙역은 약 121분, 화성 동탄역은 약 132~133분, 성남 판교역은 약 103분, 야탑역·모란역은 1801번 광역버스로 약 98~101분, 용인 수지구청역은 약 114분, 기흥역은 수인분당선으로 약 101분입니다. 하남 미사역은 약 118~125분, 경기광주역은 약 119분, 오산역은 약 110분, 평택역은 약 98분이고, 자가용은 대부분 36~90분 안팎입니다."),
            ("주차는 가능한가요?",
             "네. 지하 무료주차 가능합니다. 내비게이션에 “인천광역시 남동구 예술로 126” 또는 “제로의원 인천”을 검색하면 됩니다."),
            ("평일 저녁이나 토요일에 통원해도 되나요?",
             "네. 평일 10:00~20:00(점심 13:00~14:00), 토요일 09:30~16:00(점심시간 없이) 진료하며 수요일도 정상 진료합니다. 일요일과 공휴일은 휴진입니다. 예약제로 운영하므로 전화 032-435-3337 또는 네이버 예약으로 시간을 정해 두시면 좋습니다."),
        ],
        "related": [
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/", "시술 Q&amp;A 허브", "진료시간·시술 비교표·자주 묻는 질문 40문항"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/guides/female-doctor/", "여의사 진료 가이드", "여성 대표원장 황희재 직접 진료"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/guides/hours-wednesday-night/", "진료시간 가이드", "수요일 정상 진료 · 평일 20:00까지 · 토요일 점심시간 없이"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/treatments/fat-dissolving/", "지방분해주사 상세", "제로컷·제로씬·조각주사 · 부위별 접근"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/treatments/obesity-medication/", "비만치료제 상세", "위고비·마운자로·에페 · 처방 기준"),
        ],
    },
    "en": {
        "title": "Getting to Zero Clinic Incheon from Incheon, Seoul and Gyeonggi",
        "desc": "How to reach Zero Clinic Incheon from Songdo, Cheongna, Nonhyeon-dong, Seoul and Gyeonggi by metro, bus or car; parking and travel times. Tel +82-32-435-3337.",
        "og_title": "Getting to Zero Clinic Incheon from Incheon, Seoul and Gyeonggi",
        "og_desc": "How to reach Zero Clinic Incheon from Songdo, Cheongna, Nonhyeon-dong, Seoul and Gyeonggi by metro, bus or car; parking and travel times. Tel +82-32-435-3337.",
        "eyebrow": "Incheon · Seoul · Nearby Gyeonggi cities",
        "h1": "Getting to our Guwol-dong clinic from across Incheon, Seoul and nearby Gyeonggi cities<br>Incheon Bus Terminal Stn Exit 2 · Arts Center Stn Exits 5·6 · free underground parking available",
        "lead": "Zero Clinic Incheon (제로의원 인천) is within walking distance of Incheon Metro Line 1 Incheon Bus Terminal Station Exit 2 and Arts Center Station Exits 5·6, with free underground parking available. Patients travel to it from Songdo, Cheongna and Nonhyeon-dong, from across Incheon (Guwol, Ganseok, Mansu and Seochang in Namdong-gu; Dongchun and Ongnyeon in Yeonsu-gu; Bupyeong; Gyeyang; Juan in Michuhol-gu; Geomdan in Seo-gu), from across Seoul (Gangnam, Seocho, Jamsil, Songpa, Yeouido, Yeongdeungpo, Seoul Station, City Hall, Hongdae, Sinchon, Mapo, Sindorim, Guro, Gimpo Airport, Yongsan, Nowon, Wangsimni, Konkuk and Mok-dong), and from nearby Gyeonggi cities — Siheung (Jeongwang, Baegot, Eungye), Ansan (Jungang, Gojan), Bucheon (Jung-dong, Sang-dong, Bucheon Station, Sosa), Gwangmyeong (Cheolsan, Haan, Soha, Gwangmyeong Station, Gwangmyeong Sageori), Gimpo, Paju (Unjeong, Geumchon), Uijeongbu, Goyang (Ilsan, Daegok), Namyangju (Byeollae), Anyang (Beomgye), Gunpo (Sanbon), Uiwang, Gwacheon, Suwon (Gwanggyo), Hwaseong (Dongtan), Seongnam (Pangyo, Yatap, Moran), Yongin (Suji, Giheung), Hanam (Misa), Gwangju, Osan and Pyeongtaek. Open weekdays 10:00–20:00, Wednesdays as usual, and Saturday 09:30–16:00.",
        "faq_name": "Getting to Zero Clinic Incheon from Incheon and nearby Gyeonggi cities — FAQ",
        "breadcrumb_name": "Getting here (Incheon & Gyeonggi)",
        "sections": [
            {
                "id": "summary", "num": "01", "title": "Key facts",
                "sub": "Key facts to check before your first visit to Zero Clinic Incheon.",
                "blocks": [
                    ["ul", [
                        "<strong>Address</strong> — 8F Room 801, 126 Yesul-ro, Namdong-gu, Incheon (Link126 / Link126, Guwol-dong)",
                        "<strong>Subway</strong> — Incheon Metro Line 1 <strong>Incheon Bus Terminal Station Exit 2</strong>, about 5 minutes on foot · <strong>Arts Center Station Exits 5·6</strong>, about 3 minutes on foot (8F of the NH Nonghyup building opposite Incheon Arts Center)",
                        "<strong>Parking</strong> — <strong>Free underground parking available</strong> in the building · search “126 Yesul-ro, Namdong-gu, Incheon” or “Zero Clinic Incheon” in your navigation app",
                        "<strong>Across Incheon</strong> — Guwol, Ganseok, Mansu, Seochang (Namdong-gu); Songdo, Dongchun, Ongnyeon (Yeonsu-gu); Bupyeong; Gyeyang; Juan (Michuhol-gu); Cheongna, Geomdan (Seo-gu); Nonhyeon-dong",
                        "<strong>Across Seoul</strong> — Gangnam, Seocho, Jamsil, Songpa, Yeouido, Yeongdeungpo, Seoul Station, City Hall, Hongdae, Sinchon, Mapo, Sindorim, Guro Digital Complex, Gimpo International Airport, Yongsan, Mok-dong, Wangsimni, Konkuk University, Nowon",
                        "<strong>Nearby Gyeonggi</strong> — Siheung (Jeongwang, Baegot, Eungye), Ansan (Jungang, Gojan), Bucheon (Jung-dong, Sang-dong, Bucheon Station, Sosa), Gwangmyeong (Cheolsan, Haan, Soha, Gwangmyeong Station, Gwangmyeong Sageori), Gimpo (Gurae), Paju (Unjeongjungang, Geumchon), Uijeongbu, Goyang (Daegok, Jeongbalsan/Ilsan), Namyangju (Byeollae), Anyang (Beomgye), Gunpo (Sanbon), Uiwang, Gwacheon, Suwon (Gwanggyojungang), Hwaseong (Dongtan), Seongnam (Pangyo, Yatap, Moran), Yongin (Suji-gu Office, Giheung), Hanam (Misa), Gwangju, Osan, Pyeongtaek",
                        "<strong>Hours</strong> — weekdays 10:00–20:00 (lunch 13:00–14:00) · open Wednesdays · Saturday 09:30–16:00 (no lunch break) · closed Sundays and Korean public holidays",
                        "<strong>Booking · phone</strong> — <a href=\"tel:+82324353337\">+82-32-435-3337</a> · <a href=\"https://booking.naver.com/booking/13/bizes/1294886/items/6403393\" target=\"_blank\" rel=\"noopener\">Naver Booking</a>",
                    ]],
                ],
            },
            {
                "id": "location", "num": "02", "title": "Location and station exits",
                "sub": "Two stations on Incheon Metro Line 1 are within walking distance.",
                "blocks": [
                    ["p", "The address is 8F Room 801, 126 Yesul-ro, Namdong-gu, Incheon (Link126, Guwol-dong) — 8F of the NH Nonghyup building opposite Incheon Arts Center (Link126). It is about 5 minutes on foot from Incheon Bus Terminal Station Exit 2 and about 3 minutes from Arts Center Station Exits 5·6 on Incheon Metro Line 1."],
                    ["cards", [
                        ("Incheon Bus Terminal Stn Exit 2", "<p>Incheon Metro Line 1 — about 5 minutes on foot. Convenient from Incheon Bus Terminal and Lotte Department Store.</p>"),
                        ("Arts Center Stn Exits 5·6", "<p>Incheon Metro Line 1 — about 3 minutes on foot. 8F of the NH Nonghyup building opposite Incheon Arts Center.</p>"),
                        ("Car · parking", "<p>Free underground parking available. You can also transfer from the Suin-Bundang Line at Woninjae Station, Incheon Metro Line 2, or intercity buses.</p>"),
                        ("Good to know", "<p>Weekdays until 20:00, open Wednesdays as usual, Saturday 09:30–16:00. The clinic runs on appointments.</p>"),
                    ]],
                ],
            },
            {
                "id": "incheon", "num": "03", "title": "From across Incheon",
                "sub": "Routes by Incheon Metro Line 1, Line 2, Airport Railroad, Suin-Bundang Line and bus. Travel times are Google Maps figures arriving 11:00 and vary with traffic.",
                "blocks": [
                    ["table", {
                        "caption": "Across Incheon → Zero Clinic Incheon (transit time including walking)",
                        "head": ["Origin", "Transit route", "Time (incl. walking)"],
                        "rows": [
                            ["Guwol-dong, Namdong-gu", "Incheon Bus Terminal Stn Exit 2 about 5 min on foot · Arts Center Stn Exits 5·6 about 3 min on foot", "3–5 min walk"],
                            ["Ganseok, Namdong-gu", "Incheon Line 1 Ganseogogeori Stn → Incheon Bus Terminal Stn, 3 stops (about 6 min) → about 6 min on foot", "about 15 min"],
                            ["Mansu, Namdong-gu", "Bus 6-1 near Mansu Stn (about 13 min ride) → get off toward Incheon Bus Terminal → walk", "about 30 min"],
                            ["Seochang, Namdong-gu", "Bus 21 (about 19 min ride) → Guwol-dong Rodeo / Incheon Bus Terminal area", "about 35–40 min"],
                            ["Songdo, Yeonsu-gu", "Incheon Line 1 Incheon National Univ. Stn → Incheon Bus Terminal Stn, 10 stops (about 19 min) · Central Park Stn, 11 stops (about 20 min) → about 6 min on foot", "about 25–28 min"],
                            ["Dongchun, Yeonsu-gu", "Incheon Line 1 Dongchun Stn → Incheon Bus Terminal Stn, 5 stops (about 9 min) → about 6 min on foot", "about 15 min"],
                            ["Ongnyeon, Yeonsu-gu", "Bus 111-2 (about 24 min ride) → get off toward Incheon Bus Terminal → walk", "about 45–50 min"],
                            ["Bupyeong-gu", "Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) → about 6 min on foot · Bupyeong-gu Office Stn (Line 7 transfer) → 8 stops (about 16 min)", "about 18 min"],
                            ["Gyeyang-gu", "Incheon Line 1 Gyeyang Stn (Airport Railroad transfer) → Incheon Bus Terminal Stn, 16 stops (about 32 min) → about 6 min on foot", "about 38 min"],
                            ["Juan, Michuhol-gu", "Bus 21 from Juan Stn (about 9 min ride) → Incheon Terminal intersection → walk", "about 30 min"],
                            ["Cheongna, Seo-gu", "Cheongna International City Stn → Airport Railroad 2 stops (about 11 min) → Gyeyang Stn → Incheon Line 1, 16 stops (about 32 min) → Incheon Bus Terminal Stn → about 6 min on foot", "about 56 min"],
                            ["Geomdan · Geomam, Seo-gu", "Airport Railroad Geomam Stn → Gyeyang Stn, 1 stop (about 6 min) → Incheon Line 1, 16 stops (about 32 min) → about 6 min on foot (from Incheon Line 2 Geomdan Oryu–Geomam, transfer at Incheon City Hall Stn to Incheon Line 1)", "about 51 min"],
                            ["Nonhyeon-dong, Namdong-gu", "Suin-Bundang Line Incheon Nonhyeon Stn → Woninjae Stn, 3 stops (about 6 min) → Incheon Line 1, 4 stops (about 7 min) → Incheon Bus Terminal Stn → about 6 min on foot", "about 30 min"],
                        ],
                    }],
                    ["note", "<strong>By car (across Incheon)</strong> — Dongchun Stn about 12 min · Juan Stn about 14 min · Incheon Nonhyeon Stn about 24 min · Bupyeong Stn about 27 min · Incheon National Univ. Stn (Songdo) about 28 min · Eungye about 32 min · Gyeyang Stn, Cheongna International City Stn and Geomam Stn about 40–60 min via expressways (Google Maps arriving 11:00; varies with traffic). Free underground parking available."],
                ],
            },
            {
                "id": "gyeonggi", "num": "04", "title": "From west and south Gyeonggi cities nearby",
                "sub": "Routes from Siheung (Jeongwang, Baegot, Eungye), Ansan (Jungang, Gojan), Bucheon (Jung-dong, Sang-dong, Bucheon Station, Sosa), Gwangmyeong (Cheolsan, Haan, Soha, Gwangmyeong Station) and Gimpo.",
                "blocks": [
                    ["table", {
                        "caption": "Nearby Gyeonggi → Zero Clinic Incheon (transit time including walking)",
                        "head": ["Origin", "Transit route", "Time (incl. walking)"],
                        "rows": [
                            ["Jeongwang, Siheung", "Jeongwang Stn (Suin-Bundang Line) → Woninjae Stn, 8 stops (about 19 min) → Incheon Line 1, 4 stops (about 6 min) → Incheon Bus Terminal Stn → about 6 min on foot", "about 43 min"],
                            ["Baegot, Siheung", "Walk about 9 min from Baegot to Oido Stn → Suin-Bundang Line Oido Stn → Woninjae Stn, 7 stops (about 15 min) → Incheon Line 1, 4 stops (about 7 min) → about 6 min on foot", "about 49 min"],
                            ["Eungye, Siheung", "Bus 22 from Eungye district (about 38 min ride) → Lotte Department Store (Incheon Terminal) → walk", "about 65–70 min"],
                            ["Ansan Jungang", "Jungang Stn (Suin-Bundang Line) → Woninjae Stn, 13 stops (about 32 min) → Incheon Line 1, 4 stops (about 6 min) → about 6 min on foot", "about 54 min"],
                            ["Ansan Gojan", "Gojan Stn (Suin-Bundang Line) → Woninjae Stn, 12 stops (about 30 min) → Incheon Line 1, 4 stops (about 6 min) → about 6 min on foot", "about 53 min"],
                            ["Bucheon Jung-dong", "Jung-dong Stn (Gyeongin Line 1) → Bupyeong Stn, 3 stops (about 6 min) → Incheon Line 1, 6 stops (about 12 min) → Incheon Bus Terminal Stn → about 6 min on foot", "about 39 min"],
                            ["Bucheon Sang-dong", "Sangdong Stn (Line 7) → Bupyeong-gu Office Stn, 3 stops (about 6 min) → Incheon Line 1, 8 stops (about 16 min) → Incheon Bus Terminal Stn → about 6 min on foot", "about 30 min"],
                            ["Bucheon Station", "Bucheon Stn (Gyeongin Line 1) → Bupyeong Stn, 2 stops (about 7 min) → Incheon Line 1, 6 stops (about 12 min) → Incheon Bus Terminal Stn → about 6 min on foot", "about 32 min"],
                            ["Sosa, Bucheon", "Sosa Stn (Gyeongin Line 1) → Bupyeong Stn, 5 stops (about 11 min) → Incheon Line 1, 6 stops (about 12 min) → Incheon Bus Terminal Stn → about 6 min on foot", "about 52 min"],
                            ["Bucheon City Hall · Jungang", "Bucheon City Hall Stn (Line 7) → Bupyeong-gu Office Stn, 4 stops (about 7 min) → Incheon Line 1, 8 stops (about 16 min) → about 6 min on foot", "about 31 min"],
                            ["Gwangmyeong Cheolsan", "Cheolsan Stn (Line 7) → Bupyeong-gu Office Stn, 12 stops (about 26 min) → Incheon Line 1, 8 stops (about 16 min) → Incheon Bus Terminal Stn → about 6 min on foot", "about 52 min"],
                            ["Gwangmyeong Haan", "Bus 504 from Haan-dong (about 6 min ride) → Cheolsan Stn → Line 7, 12 stops (about 26 min) → Incheon Line 1, 8 stops (about 16 min) → about 6 min on foot", "about 75 min"],
                            ["Gwangmyeong Soha", "Bus 3001 from Soha-dong (about 53 min ride) → Juan 7-dong → Bus 36 (about 7 min ride) → Lotte Department Store (Incheon Terminal) → walk", "about 100–105 min (car recommended)"],
                            ["Gwangmyeong Station", "Gwangmyeong Stn (Gyeongin Line 1) → Guro Stn, 4 stops (about 15 min) → Line 1, Guro → Bupyeong Stn, 5 stops (about 19 min) → Incheon Line 1, 6 stops (about 12 min) → about 6 min on foot", "about 75 min"],
                            ["Gwangmyeong Sageori", "Gwangmyeong Sageori Stn (Line 7) → Bupyeong-gu Office Stn, 11 stops (about 23 min) → Incheon Line 1, 8 stops (about 16 min) → about 6 min on foot", "about 47 min"],
                            ["Gimpo Gurae", "Gurae Stn (Gimpo Goldline) → Gimpo Int'l Airport Stn, 8 stops (about 29 min) → Airport Railroad Gimpo Int'l Airport Stn → Gyeyang Stn, 1 stop (about 6 min) → Incheon Line 1 Gyeyang Stn → Incheon Bus Terminal Stn, 16 stops (about 32 min) → about 6 min on foot", "about 81 min"],
                        ],
                    }],
                    ["note", "<strong>By car (nearby Gyeonggi)</strong> — Gwangmyeong Station about 31 min · Haan-dong about 32 min · Soha-dong about 35 min · Gwangmyeong Sageori Stn about 37 min · Cheolsan Stn about 42 min · Bucheon Stn about 37 min · Jeongwang Stn about 37 min · Bucheon City Hall Stn about 40 min · Ansan Jungang Stn about 42 min · Baegot about 28 min · Eungye about 32 min · Gimpo Gurae Stn about 61 min (Google Maps arriving 11:00; varies with traffic). From Bucheon and Gwangmyeong, drivers usually take the Capital Region First Ring Expressway (Jangsu IC) and the Second Gyeongin Expressway (Namdong IC), then Munemi-ro, Inju-daero and Yesul-ro."],
                    ["h3", "From Gwangmyeong (Cheolsan, Haan, Soha, Gwangmyeong Station) — summary"],
                    ["p", "From Gwangmyeong you can come by Line 7 (Cheolsan, Gwangmyeong Sageori), Gyeongin Line 1 (Gwangmyeong Station, via Guro and Bupyeong), bus (504 from Haan-dong, 3001 and 36 from Soha-dong) or by car. From Cheolsan Station, take Line 7 twelve stops (about 26 min) to Bupyeong-gu Office Station, transfer to Incheon Line 1 and ride eight stops (about 16 min) to Incheon Bus Terminal Station, then walk about 6 min — about 52 minutes in total. Gwangmyeong Sageori Station takes about 47 minutes; from Gwangmyeong Station, take Gyeongin Line 1 via Guro and Bupyeong Stations and transfer to Incheon Line 1 for about 75 minutes. From Haan-dong, bus 504 reaches Cheolsan Station and then Line 7 and Incheon Line 1 take about 75 minutes; from Soha-dong, buses 3001 and 36 take about 100–105 minutes, so a car is recommended. By car: Gwangmyeong Station about 31 min, Haan-dong about 32 min, Soha-dong about 35 min, Gwangmyeong Sageori Station about 37 min and Cheolsan Station about 42 min via the Second Gyeongin Expressway toward Namdong IC (varies with traffic), with free underground parking available."],
                    ["h3", "From Bucheon — summary"],
                    ["p", "Bucheon connects on two axes: Gyeongin Line 1 (Bucheon, Jung-dong and Sosa Stations) and Line 7 (Bucheon City Hall, Sangdong and others). From Bucheon Station, take Gyeongin Line 1 two stops to Bupyeong Station (about 7 min), transfer to Incheon Line 1 and ride six stops to Incheon Bus Terminal Station (about 12 min), then walk about 6 min — about 32 min in total. From Sangdong or Bucheon City Hall Station, take Line 7 to Bupyeong-gu Office Station and transfer to Incheon Line 1 for about 30 min. By car it is about 11–12 km and 35–40 min, with free underground parking available."],
                    ["h3", "From Gimpo — summary"],
                    ["p", "From Gimpo, take the Gimpo Goldline from Gurae Station eight stops to Gimpo International Airport Station (about 29 min), the Airport Railroad one stop to Gyeyang Station (about 6 min) and Incheon Line 1 sixteen stops to Incheon Bus Terminal Station (about 32 min), then walk about 6 min — about 81 minutes in total. By car it is about 61 min from Gurae Station (about 31 km), with free underground parking available. From Gimpo International Airport Station itself, the Airport Railroad and Incheon Line 1 take about 49 min (see the Seoul section below)."],
                ],
            },
            {
                "id": "seoul", "num": "05", "title": "From across Seoul",
                "sub": "Routes from major Seoul hubs — Gangnam and Seocho, Jamsil and Songpa, Yeouido and Yeongdeungpo, Seoul Station and City Hall, Hongdae, Sinchon and Mapo, Sindorim and Guro, and Gimpo International Airport. Travel times are Google Maps figures arriving 11:00 and vary with traffic.",
                "blocks": [
                    ["table", {
                        "caption": "Major Seoul hubs → Zero Clinic Incheon (transit time including walking)",
                        "head": ["Origin", "Transit route", "Time (incl. walking)"],
                        "rows": [
                            ["Gangnam · Seocho", "Line 2 Gangnam Stn → Sindorim Stn, 12 stops (about 27 min) → Line 1 Sindorim Stn → Bupyeong Stn, 6 stops (about 22 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) → about 6 min on foot", "about 77 min"],
                            ["Jamsil · Songpa", "Bus 1801 from Jamsil Stn → Incheon Bus Terminal (about 67 min ride) → about 7 min on foot · or Line 2 to Gangbyeon Stn → intercity bus from Dong Seoul Terminal → Incheon Bus Terminal", "about 76 min (about 89 min by intercity bus)"],
                            ["Yeouido · Yeongdeungpo", "Line 9 Yeouido Stn → Noryangjin Stn, 1 stop (about 3 min) → Line 1 Noryangjin Stn → Bupyeong Stn, 10 stops (about 31 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) → about 6 min on foot", "about 67 min"],
                            ["Seoul Station · City Hall", "Line 1 Seoul Station (City Hall Stn) → Sindorim Stn, 7 (8) stops (about 18–20 min) → Line 1 to Bupyeong Stn, 6 stops (about 22 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) · or Airport Railroad from Seoul Station → Gyeyang Stn → Incheon Line 1", "about 69–72 min"],
                            ["Hongdae · Sinchon · Mapo", "Airport Railroad Hongdae Entrance Stn → Gyeyang Stn, 4 stops (about 21 min) → Incheon Line 1 Gyeyang Stn → Incheon Bus Terminal Stn, 16 stops (about 32 min) → about 6 min on foot (from Sinchon Stn, Line 2 → Sindorim Stn → Line 1 → Incheon Line 1, about 73 min)", "about 66 min (Hongdae) · about 73 min (Sinchon)"],
                            ["Sindorim · Guro", "Line 1 Sindorim Stn → Bupyeong Stn, 6 stops (about 22 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) → about 6 min on foot (from Guro Digital Complex Stn, Line 2 two stops to Sindorim Stn, about 54 min)", "about 61 min (Sindorim) · about 54 min (Guro Digital Complex)"],
                            ["Gangseo · Gimpo Airport", "Airport Railroad Gimpo Int'l Airport Stn → Gyeyang Stn, 1 stop (about 6 min) → Incheon Line 1 Gyeyang Stn → Incheon Bus Terminal Stn, 16 stops (about 32 min) → about 6 min on foot", "about 49 min"],
                            ["Yongsan", "Line 1 Yongsan Stn → Bupyeong Stn, 11 stops (about 34 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) → about 6 min on foot", "about 61 min"],
                            ["Mok-dong · Yangcheon", "Line 5 Omokgyo Stn → Gimpo Int'l Airport Stn, 9 stops (about 18 min) → Airport Railroad Gimpo Int'l Airport Stn → Gyeyang Stn, 1 stop (about 6 min) → Incheon Line 1 Gyeyang Stn → Incheon Bus Terminal Stn, 16 stops (about 32 min)", "about 69 min"],
                            ["Wangsimni · Seongdong", "Line 2 Wangsimni Stn → Sindorim Stn, 17 stops (about 33 min) → Line 1 Sindorim Stn → Bupyeong Stn, 6 stops (about 22 min) → Incheon Line 1, 6 stops (about 12 min) → about 6 min on foot", "about 85 min"],
                            ["Konkuk · Gwangjin", "Line 2 Konkuk University Stn → Gangbyeon Stn, 2 stops (about 4 min) → intercity bus from Dong Seoul Terminal → Incheon Bus Terminal, 70 min", "about 88 min"],
                            ["Nowon · Dobong", "Line 4 Nowon Stn → Seoul Station, 15 stops (about 32 min) → Airport Railroad Seoul Station → Gyeyang Stn, 6 stops (about 29 min) → Incheon Line 1 Gyeyang Stn → Incheon Bus Terminal Stn, 16 stops (about 32 min) · or Line 7 Nowon Stn → Bupyeong-gu Office Stn, 46 stops → Incheon Line 1", "about 116–119 min"],
                        ],
                    }],
                    ["note", "<strong>By car (Seoul)</strong> — Gangnam Stn about 55 min · Jamsil Stn about 67 min · Yeouido Stn about 60 min · Seoul Station about 70 min · City Hall Stn about 75 min · Hongdae Entrance Stn about 70 min · Sinchon Stn about 82 min · Sindorim Stn about 54 min · Guro Digital Complex Stn about 56 min · Gimpo Int'l Airport Stn about 60 min · Yongsan Stn about 63 min · Nowon Stn about 95 min (TMAP arriving 11:00; varies with traffic). From Gangnam and Seocho, drivers usually take the Gyeongbu Expressway, Gangnam Ring Road, Seohaean Expressway and Second Gyeongin Expressway (Namdong IC); from central Seoul, roads toward Line 1 and the Airport Railroad and the Second Gyeongin Expressway (Namdong IC)."],
                    ["h3", "From Seoul — summary"],
                    ["p", "From Seoul, the two basic routes are Line 2/Line 1/Incheon Line 1 transfers (Gangnam, Seocho, Sinchon, Sindorim, Guro, Wangsimni) and the Airport Railroad to Gyeyang Station then Incheon Line 1 (Hongdae, Gimpo Airport, Seoul Station, Nowon). From Gangnam Station, take Line 2 twelve stops to Sindorim Station (about 27 min), Line 1 six stops to Bupyeong Station (about 22 min) and Incheon Line 1 six stops to Incheon Bus Terminal Station (about 12 min), then walk about 6 min — about 77 minutes in total. From Jamsil Station, bus 1801 reaches Incheon Bus Terminal in about 67 minutes and the clinic is about 7 min on foot (about 76 min). Gimpo International Airport Station is the shortest Seoul hub at about 49 minutes via the Airport Railroad to Gyeyang Station (1 stop, about 6 min) and Incheon Line 1 (16 stops, about 32 min). Wide-area bus M6439 runs toward Incheon Bus Terminal from Yeoksam, Dogok, Yangjae and Seocho-gu Office (headways of 30–130 min), but the subway transfer route is more dependable. Wide-area buses M6405 and M6450 run from Gangnam, Samseong and Yangjae toward Songdo and Central Park."],
                ],
            },
            {
                "id": "north", "num": "06", "title": "From northern Gyeonggi (Paju, Goyang, Uijeongbu, Namyangju)",
                "sub": "Routes from Paju (Unjeong, Geumchon), Goyang (Ilsan, Daegok), Uijeongbu and Namyangju (Byeollae). Travel times are Google Maps figures arriving 11:00 and vary with traffic.",
                "blocks": [
                    ["table", {
                        "caption": "Northern Gyeonggi → Zero Clinic Incheon (transit time including walking)",
                        "head": ["Origin", "Transit route", "Time (incl. walking)"],
                        "rows": [
                            ["Goyang Daegok", "Seohae Line Daegok Stn → Gimpo Int'l Airport Stn, 2 stops (about 10 min) → Airport Railroad Gimpo Int'l Airport Stn → Gyeyang Stn, 1 stop (about 6 min) → Incheon Line 1 Gyeyang Stn → Incheon Bus Terminal Stn, 16 stops (about 32 min) → about 6 min on foot", "about 65 min"],
                            ["Goyang Ilsan (Jeongbalsan)", "Line 3 Jeongbalsan Stn → Daegok Stn, 3 stops (about 8 min) → Seohae Line Daegok Stn → Gimpo Int'l Airport Stn, 2 stops (about 10 min) → Airport Railroad Gyeyang Stn, 1 stop (about 6 min) → Incheon Line 1 Gyeyang Stn → Incheon Bus Terminal Stn, 16 stops (about 32 min)", "about 79 min"],
                            ["Paju Unjeongjungang", "GTX-A Unjeongjungang Stn → Daegok Stn, 2 stops (about 9 min) → Seohae Line Daegok Stn → Gimpo Int'l Airport Stn, 2 stops (about 10 min) → Airport Railroad Gyeyang Stn, 1 stop (about 6 min) → Incheon Line 1 Gyeyang Stn → Incheon Bus Terminal Stn, 16 stops (about 32 min) → about 6 min on foot", "about 87 min"],
                            ["Paju Geumchon", "Gyeongui-Jungang Line Geumchon Stn → Daegok Stn, 9 stops (about 23 min) → Seohae Line Daegok Stn → Gimpo Int'l Airport Stn, 2 stops (about 10 min) → Airport Railroad Gyeyang Stn, 1 stop (about 6 min) → Incheon Line 1 Gyeyang Stn → Incheon Bus Terminal Stn, 16 stops (about 32 min)", "about 97 min"],
                            ["Uijeongbu", "Line 1 Uijeongbu Stn → Bupyeong Stn, 37 stops (about 94 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) → about 6 min on foot (via Sindorim Stn about 125 min)", "about 124–125 min"],
                            ["Namyangju Byeollae", "ITX-Cheongchun Byeollae Stn → Yongsan Stn, 14 stops (about 34 min) → Line 1 Yongsan Stn → Bupyeong Stn, 11 stops (about 34 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min)", "about 104 min"],
                        ],
                    }],
                    ["note", "<strong>By car (northern Gyeonggi)</strong> — Goyang Daegok Stn about 68 min · Jeongbalsan Stn about 76 min · Paju Unjeongjungang Stn about 82 min · Geumchon Stn about 89 min · Uijeongbu Stn about 93 min · Namyangju Byeollae Stn about 86 min (TMAP arriving 11:00; varies with traffic). From Paju and Goyang, drivers usually take Jayu-ro and the Capital Region First Ring Expressway (toward Jangsu and Nooji IC); from Uijeongbu and Namyangju, the Capital Region First Ring Expressway (Howon and Jangsu IC) and the Second Gyeongin Expressway (Namdong IC)."],
                    ["h3", "From Paju, Goyang and Uijeongbu — summary"],
                    ["p", "From Paju and Goyang, the fastest route gathers at Daegok Station by GTX-A, the Gyeongui-Jungang Line or Line 3, then takes the Seohae Line two stops to Gimpo International Airport Station (about 10 min), the Airport Railroad one stop to Gyeyang Station (about 6 min) and Incheon Line 1 sixteen stops to Incheon Bus Terminal Station (about 32 min): about 87 min from Unjeongjungang Stn, 97 min from Geumchon Stn, 79 min from Ilsan Jeongbalsan Stn and 65 min from Daegok Stn. From Uijeongbu, take Line 1 thirty-seven stops to Bupyeong Station (about 94 min) and transfer to Incheon Line 1 for about 124 min; from Namyangju Byeollae, take ITX-Cheongchun to Yongsan Station then Line 1 and Incheon Line 1 for about 104 min."],
                ],
            },
            {
                "id": "south", "num": "07", "title": "From southern and eastern Gyeonggi (Anyang, Gunpo, Uiwang, Gwacheon, Suwon, Hwaseong, Seongnam, Yongin, Hanam, Gwangju, Osan, Pyeongtaek)",
                "sub": "Routes from Anyang (Beomgye), Gunpo (Sanbon), Uiwang, Gwacheon, Suwon (Gwanggyo), Hwaseong (Dongtan), Seongnam (Pangyo, Yatap, Moran), Yongin (Suji, Giheung), Hanam (Misa), Gwangju, Osan and Pyeongtaek. Travel times are Google Maps figures arriving 11:00 and vary with traffic.",
                "blocks": [
                    ["table", {
                        "caption": "Southern and eastern Gyeonggi → Zero Clinic Incheon (transit time including walking)",
                        "head": ["Origin", "Transit route", "Time (incl. walking)"],
                        "rows": [
                            ["Anyang", "Line 1 Anyang Stn → Guro Stn, 6 stops (about 18 min) → Line 1 Guro Stn → Bupyeong Stn, 5 stops (about 19 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) → about 6 min on foot", "about 69 min"],
                            ["Beomgye · Pyeongchon, Anyang", "Bus 8839 from Beomgye Stn (Dongan Police Station) → Incheon Bus Terminal (about 31 min ride) → about 7 min on foot", "about 41 min"],
                            ["Sanbon, Gunpo", "Line 4 Sanbon Stn → Oido Stn, 12 stops (about 33 min) → Suin-Bundang Line Oido Stn → Woninjae Stn, 7 stops (about 15 min) → Incheon Line 1 Woninjae Stn → Incheon Bus Terminal Stn, 4 stops (about 7 min) → about 6 min on foot", "about 84 min"],
                            ["Uiwang", "Line 1 Uiwang Stn → Guro Stn, 11 stops (about 32 min) → Line 1 Guro Stn → Bupyeong Stn, 5 stops (about 19 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) → about 6 min on foot", "about 85 min"],
                            ["Gwacheon", "Line 4 Gwacheon Stn → Sadang Stn, 5 stops (about 11 min) → Line 2 Sadang Stn → Sindorim Stn, 8 stops (about 18 min) → Line 1 Sindorim Stn → Bupyeong Stn, 6 stops (about 22 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min)", "about 83 min"],
                            ["Suwon", "Gyeongbu Line Suwon Stn → Yeongdeungpo Stn (about 20 min) → Line 1 Yeongdeungpo Stn → Bupyeong Stn, 7 stops (about 24 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) · or Suin-Bundang Line Suwon Stn → Woninjae Stn, 20 stops (about 58 min) → Incheon Line 1", "about 78 min (about 83 min via Suin-Bundang Line)"],
                            ["Gwanggyojungang, Suwon", "Shinbundang Line Gwanggyojungang Stn → Gangnam Stn, 11 stops (about 36 min) → Line 2 Gangnam Stn → Sindorim Stn, 12 stops (about 28 min) → Line 1 Sindorim Stn → Bupyeong Stn, 6 stops (about 22 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) · or bus 11 to Suwon Stn → Suin-Bundang Line → Incheon Line 1", "about 121 min"],
                            ["Dongtan, Hwaseong", "GTX-A Dongtan Stn → Guseong Stn, 1 stop (about 7 min) → Suin-Bundang Line Guseong Stn → Woninjae Stn, 30 stops (about 84 min) → Incheon Line 1 Woninjae Stn → Incheon Bus Terminal Stn, 4 stops (about 6 min) · or GTX-A to Suseo Stn → Suin-Bundang Line → bus 1801", "about 132–133 min"],
                            ["Pangyo, Seongnam", "Shinbundang Line Pangyo Stn → Gangnam Stn, 4 stops (about 15 min) → Line 2 Gangnam Stn → Sindorim Stn, 12 stops (about 28 min) → Line 1 Sindorim Stn → Bupyeong Stn, 6 stops (about 22 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min) · or Gyeonggang/Suin-Bundang Line → Gachon Univ. Stn → bus 1801", "about 103 min (about 115 min by bus 1801)"],
                            ["Yatap, Seongnam", "Suin-Bundang Line Yatap Stn → Gachon Univ. Stn, 3 stops (about 7 min) → bus 1801 Gachon Univ. Stn → Incheon Bus Terminal (about 58 min ride) → about 7 min on foot", "about 101 min"],
                            ["Moran, Seongnam", "Suin-Bundang Line Moran Stn → Gachon Univ. Stn, 2 stops (about 4 min) → bus 1801 Gachon Univ. Stn → Incheon Bus Terminal (about 58 min ride) → about 7 min on foot", "about 98 min"],
                            ["Suji-gu Office, Yongin", "Shinbundang Line Suji-gu Office Stn → Gangnam Stn, 8 stops (about 27 min) → Line 2 Gangnam Stn → Sindorim Stn, 12 stops (about 28 min) → Line 1 Sindorim Stn → Bupyeong Stn, 6 stops (about 22 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min)", "about 114 min"],
                            ["Giheung, Yongin", "Suin-Bundang Line Giheung Stn → Woninjae Stn, 28 stops (about 79 min) → Incheon Line 1 Woninjae Stn → Incheon Bus Terminal Stn, 4 stops (about 6 min) → about 6 min on foot", "about 101 min"],
                            ["Misa, Hanam", "Line 5 Misa Stn → Gwangnaru Stn, 9 stops (about 19 min) → bus 95 Gwangnaru Stn → Gangbyeon Stn → intercity bus from Dong Seoul Terminal → Incheon Bus Terminal, 70 min · or Line 5 Gongdeok Stn → Airport Railroad Gyeyang Stn → Incheon Line 1", "about 118–125 min"],
                            ["Gwangju, Gyeonggi", "Gyeonggang Line Gyeonggi Gwangju Stn → Imae Stn, 2 stops (about 10 min) → Suin-Bundang Line Imae Stn → Gachon Univ. Stn, 4 stops (about 10 min) → bus 1801 Gachon Univ. Stn → Incheon Bus Terminal (about 58 min ride)", "about 119 min"],
                            ["Osan", "Line 1 Osan Stn → Songtan Stn, 2 stops (about 7 min) → Pyeongtaek–Incheon intercity bus Songtan → Incheon Terminal (about 70 min ride) → walk", "about 110 min"],
                            ["Pyeongtaek", "Gyeongbu Line Pyeongtaek Stn → Yeongdeungpo Stn (about 41 min) → Line 1 Yeongdeungpo Stn → Bupyeong Stn, 7 stops (about 24 min) → Incheon Line 1 Bupyeong Stn → Incheon Bus Terminal Stn, 6 stops (about 12 min)", "about 98 min"],
                        ],
                    }],
                    ["note", "<strong>By car (southern and eastern Gyeonggi)</strong> — Anyang Stn about 43 min · Beomgye Stn about 39 min · Sanbon Stn about 36 min · Uiwang Stn about 44 min · Gwacheon Stn about 48 min · Suwon Stn about 61 min · Gwanggyojungang Stn about 51 min · Dongtan Stn about 73 min · Pangyo Stn about 48 min · Yatap Stn about 57 min · Moran Stn about 47 min · Suji-gu Office Stn about 59 min · Giheung Stn about 63 min · Misa Stn about 78 min · Gyeonggi Gwangju Stn about 61 min · Osan Stn about 74 min · Pyeongtaek Stn about 90 min (TMAP arriving 11:00; varies with traffic). From Anyang, Gunpo, Uiwang, Gwacheon, Suwon and Hwaseong, drivers usually take the Second Gyeongin Expressway (Namdong IC), the Yeongdong Expressway and the Capital Region First Ring Expressway (Sanbon, Gunpo, Yangchon IC); from Seongnam, Yongin, Gwangju, Hanam and Pyeongtaek, the Capital Region First Ring Expressway (Pangyo, Sanseong, Sangil IC) and the Second Gyeongin Expressway (Namdong IC)."],
                    ["h3", "From southern and eastern Gyeonggi — summary"],
                    ["p", "From Anyang, Gunpo, Uiwang and Gwacheon, the basic route is Line 1 or Line 4 to Bupyeong Station, or via Sadang and Sindorim, then Incheon Line 1. Anyang Station takes about 69 min on Line 1 via Guro and Bupyeong Stations; Beomgye Station about 41 min by bus 8839; Sanbon Station about 84 min via Line 4 Oido Station and the Suin-Bundang Line to Woninjae Station; Gwacheon Station about 83 min via Line 4 Sadang Station and Line 2 Sindorim Station; and Uiwang Station about 85 min on Line 1. From Suwon Station, the Gyeongbu Line to Yeongdeungpo Station takes 20 min and the transfer to Line 1 and Incheon Line 1 gives about 78 min (about 83 min via the Suin-Bundang Line to Woninjae Station); Gwanggyojungang Station takes about 121 min. From Dongtan Station in Hwaseong, GTX-A to Guseong Station then the Suin-Bundang Line to Woninjae Station takes about 132 min; Pangyo Station about 103 min via the Shinbundang Line, Line 2, Line 1 and Incheon Line 1; Yatap and Moran Stations about 98–101 min via the Suin-Bundang Line to Gachon University Station and bus 1801; Suji-gu Office Station about 114 min; and Giheung Station about 101 min via the Suin-Bundang Line to Woninjae Station. Misa Station in Hanam takes about 118–125 min, Gyeonggi Gwangju Station about 119 min, Osan Station about 110 min and Pyeongtaek Station about 98 min."],
                ],
            },
            {
                "id": "drive", "num": "08", "title": "Driving and parking",
                "sub": "Free underground parking available.",
                "blocks": [
                    ["ul", [
                        "<strong>Navigation</strong> — search “126 Yesul-ro, Namdong-gu, Incheon” or “Zero Clinic Incheon”",
                        "<strong>Parking</strong> — free underground parking available · take the elevator to 8F Room 801",
                        "<strong>Expressways</strong> — Capital Region First Ring Expressway (Jangsu IC), Second Gyeongin Expressway (Namdong IC), Incheon International Airport Expressway",
                        "<strong>Incheon International Airport</strong> — about 1 hour by car or airport limousine bus (varies with traffic)",
                    ]],
                    ["note", "<strong>Parking tip</strong> — roads around the clinic can be busy during the evening commute and on weekends, so arriving a little before your appointment time is recommended."],
                ],
            },
            {
                "id": "rhythm", "num": "09", "title": "Keeping up a treatment rhythm",
                "sub": "A schedule you can sustain matters more than distance.",
                "blocks": [
                    ["p", "Fat-dissolving injections and device treatments usually take more than one visit at set intervals. Zero Clinic Incheon runs on appointments, so it helps to build a rhythm that fits your calendar using weekdays until 20:00, Wednesdays as usual, and Saturday 09:30–16:00."],
                    ["table", {
                        "caption": "Six-month time budget (round trip + 40–60 min for consultation and waiting, for reference)",
                        "head": ["Visit rhythm", "Visits in 6 months", "Estimated time"],
                        "rows": [
                            ["Once a month", "6", "about 10–12 hours"],
                            ["Twice a month", "12", "about 19–23 hours"],
                            ["Every other week", "13", "about 21–25 hours"],
                            ["Once a week", "26", "about 42–50 hours"],
                        ],
                    }],
                    ["p", "The longer the one-way trip, the more realistic an every-other-week or monthly rhythm may be than weekly visits. Use the regional travel times in the FAQ below to decide whether transit or driving suits you better."],
                ],
            },
        ],
        "faq": [
            ("Can I travel to Zero Clinic Incheon from across Incheon — Songdo, Cheongna, Nonhyeon-dong and other districts — and from Seoul or nearby Gyeonggi cities?",
             "Yes. Zero Clinic Incheon is within walking distance of Incheon Metro Line 1 Incheon Bus Terminal Station Exit 2 and Arts Center Station Exits 5·6, and offers free underground parking available, so patients come from across Incheon, from across Seoul (Gangnam, Seocho, Jamsil, Songpa, Yeouido, Yeongdeungpo, Seoul Station, City Hall, Hongdae, Sinchon, Mapo, Sindorim, Guro, Gimpo Airport, Yongsan, Nowon, Wangsimni, Konkuk, Mok-dong) and from nearby Gyeonggi cities (Siheung, Ansan, Bucheon, Gwangmyeong, Gimpo, Paju, Uijeongbu, Goyang, Namyangju, Anyang, Gunpo, Uiwang, Gwacheon, Suwon, Hwaseong, Seongnam, Yongin, Hanam, Gwangju, Osan, Pyeongtaek). The address is 8F Room 801, 126 Yesul-ro, Namdong-gu, Incheon (Link126, Guwol-dong)."),
            ("How long does it take from Songdo to Guwol-dong?",
             "From Incheon Metro Line 1 Incheon National University Station to Incheon Bus Terminal Station is 10 stops, about 19 minutes, or about 25 minutes including walking. From Central Park Station it is 11 stops, about 20 minutes (about 28 minutes including walking). By car it is about 10 km and 20–30 minutes. Times depend on when you look them up and on traffic."),
            ("How do I get from Cheongna to Guwol-dong?",
             "From Cheongna International City Station take the Airport Railroad two stops (about 11 min) to Gyeyang Station, transfer to Incheon Line 1 and ride 16 stops (about 32 min) to Incheon Bus Terminal Station, then walk about 6 min. Total transit time is about 56 minutes; by car it is about 40–60 minutes depending on traffic."),
            ("How long does it take from Nonhyeon-dong to Guwol-dong?",
             "From Incheon Nonhyeon Station take the Suin-Bundang Line three stops (about 6 min) to Woninjae Station, transfer to Incheon Line 1 and ride four stops (about 7 min) to Incheon Bus Terminal Station, then walk about 6 min — about 30 minutes in total."),
            ("How do I get to Zero Clinic Incheon from Bucheon?",
             "From Bucheon Station take Gyeongin Line 1 two stops (about 7 min) to Bupyeong Station, transfer to Incheon Line 1 and ride six stops (about 12 min) to Incheon Bus Terminal Station, then walk about 6 min — about 32 minutes in total. From Bucheon City Hall or Sangdong Station, take Line 7 to Bupyeong-gu Office Station and transfer to Incheon Line 1 for about 30 minutes. Jung-dong Station takes about 39 minutes and Sosa Station about 52 minutes. By car it is about 11–12 km and 35–40 minutes."),
            ("Can I travel from Siheung or Ansan?",
             "Yes. From Siheung Jeongwang Station, Baegot (Oido Station) and Ansan Jungang or Gojan Station, take the Suin-Bundang Line to Woninjae Station, transfer to Incheon Line 1 and get off at Incheon Bus Terminal Station. As looked up, the trip takes about 43–54 minutes; from Eungye district in Siheung, bus 22 reaches Incheon Bus Terminal in about 65–70 minutes."),
            ("Can I come from other Incheon districts — Ganseok, Mansu, Seochang, Dongchun, Ongnyeon, Bupyeong, Gyeyang, Juan or Geomdan?",
             "Yes. Ganseogogeori, Dongchun and Bupyeong Stations reach Incheon Bus Terminal Station on Incheon Line 1 without a transfer, and Gyeyang and Geomam Stations connect via the Airport Railroad to Incheon Line 1. Mansu Station, Juan Station, Seochang-dong and Ongnyeon-dong can be reached by bus. Including walking, the trip takes about 15–50 minutes."),
            ("Can I travel from Gwangmyeong, Gimpo, Paju or Uijeongbu?",
             "Yes. From Cheolsan Station take Line 7 twelve stops (about 26 min) to Bupyeong-gu Office Station, transfer to Incheon Line 1 and ride eight stops (about 16 min) to Incheon Bus Terminal Station — about 52 minutes. Gwangmyeong Sageori Station takes about 47 minutes; Gwangmyeong Station (Gyeongin Line 1, via Guro) about 75 minutes; Haan-dong (bus 504 to Cheolsan Station) about 75 minutes; Soha-dong (buses 3001 and 36) about 100–105 minutes. By car: Gwangmyeong Station about 31 min, Haan-dong about 32 min, Soha-dong about 35 min, Gwangmyeong Sageori Station about 37 min and Cheolsan Station about 42 min. From Gimpo Gurae Station take the Gimpo Goldline to Gimpo International Airport Station, then transfer to the Airport Railroad and Incheon Line 1 for about 81 minutes From Paju Unjeongjungang Station, GTX-A two stops to Daegok Station (about 9 min), the Seohae Line two stops to Gimpo International Airport Station (about 10 min), the Airport Railroad to Gyeyang Station and Incheon Line 1 give about 87 minutes; Geumchon Station takes about 97 minutes on the Gyeongui-Jungang Line. From Uijeongbu Station, Line 1 thirty-seven stops to Bupyeong Station (about 94 min) and Incheon Line 1 give about 124 minutes. By car: Paju Unjeongjungang Station about 82 min and Uijeongbu Station about 93 min."),
            ("Can I travel from Seoul? How do I get here from Gangnam, Jamsil or Yeouido?",
             "Yes. From Seoul, take Line 2, Line 1 and Incheon Line 1, or the Airport Railroad and Incheon Line 1. From Gangnam Station, Line 2 twelve stops to Sindorim Station (about 27 min), Line 1 six stops to Bupyeong Station (about 22 min) and Incheon Line 1 six stops to Incheon Bus Terminal Station (about 12 min) take about 77 minutes; from Jamsil Station, bus 1801 takes about 76 minutes; from Yeouido Station, Line 9 to Noryangjin Station and Line 1 take about 67 minutes; from Seoul Station or City Hall Station, Line 1 takes about 69–72 minutes; from Hongdae Entrance Station, the Airport Railroad to Gyeyang Station takes about 66 minutes; Sindorim Station takes about 61 minutes; Guro Digital Complex Station about 54 minutes; and Gimpo International Airport Station about 49 minutes via the Airport Railroad and Incheon Line 1. By car: Gangnam Station about 55 min, Jamsil Station about 67 min, Yeouido Station about 60 min, Seoul Station about 70 min and Gimpo International Airport Station about 60 min."),
            ("Can I come from Goyang (Ilsan), Anyang, Suwon, Seongnam (Bundang) or Yongin?",
             "Yes. From Goyang, the Seohae Line from Daegok Station via Gimpo International Airport and Gyeyang Stations takes about 65 min, and Ilsan Jeongbalsan Station about 79 min. Anyang Station takes about 69 min on Line 1; Beomgye Station about 41 min by bus 8839; Sanbon Station in Gunpo about 84 min via Line 4 and the Suin-Bundang Line; Uiwang Station about 85 min; Gwacheon Station about 83 min via Line 4, Line 2 and Line 1; Suwon Station about 78 min via the Gyeongbu Line and Line 1 (about 83 min via the Suin-Bundang Line); Gwanggyojungang Station about 121 min; Dongtan Station in Hwaseong about 132–133 min; Pangyo Station about 103 min; Yatap and Moran Stations about 98–101 min by bus 1801; Suji-gu Office Station in Yongin about 114 min; and Giheung Station about 101 min via the Suin-Bundang Line. Misa Station in Hanam takes about 118–125 min, Gyeonggi Gwangju Station about 119 min, Osan Station about 110 min and Pyeongtaek Station about 98 min; by car most take about 36–90 min."),
            ("Is parking available?",
             "Yes. Free underground parking available. Search “126 Yesul-ro, Namdong-gu, Incheon” or “Zero Clinic Incheon” in your navigation app."),
            ("Can I visit on a weekday evening or on Saturday?",
             "Yes. Weekdays are 10:00–20:00 (lunch 13:00–14:00) and Saturday 09:30–16:00 without a lunch break; Wednesdays are open as usual. Closed Sundays and Korean public holidays. The clinic runs on appointments, so set a time by phone +82-32-435-3337 or Naver Booking."),
        ],
        "related": [
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/", "Treatment Q&amp;A hub (English)", "Hours, treatment comparison and FAQ"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/guides/female-doctor/", "Female doctor guide", "Female medical director Dr. Hwang Hee-jae leads treatment"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/guides/hours-wednesday-night/", "Hours guide", "Open Wednesdays · weekdays until 20:00 · Saturday without a lunch break"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/treatments/fat-dissolving/", "Fat-dissolving injection", "ZeroCut · ZeroThin · Sculpting Injection"),
            ("https://colbejh-ctrl.github.io/zeroincheon-faq/en/treatments/obesity-medication/", "Obesity medication", "Wegovy · Mounjaro · EPPÉ"),
        ],
    },
}


GUIDES = {
    "female-doctor": FEMALE_DOCTOR,
    "hours-wednesday-night": HOURS,
    "songdo-cheongna-nonhyeon": COMMUTE,
}


def build_page(lang, slug, page):
    common = COMMON[lang]
    url = url_for(lang, slug)
    hub = hub_url(lang)
    gh = guide_hub_url(lang)
    css = load_css(lang)
    html_lang = common["html_lang"]

    alternates = "\n".join([
        f"<link rel=\"alternate\" hreflang=\"ko\" href=\"{url_for('ko', slug)}\">",
        f"<link rel=\"alternate\" hreflang=\"en\" href=\"{url_for('en', slug)}\">",
        f"<link rel=\"alternate\" hreflang=\"x-default\" href=\"{url_for('ko', slug)}\">",
    ])

    clinic_ld = {
        "@context": "https://schema.org",
        "@type": "MedicalClinic",
        "@id": CLINIC_ID,
        "name": common["clinic_ld"]["name"],
        "legalName": common["clinic_ld"]["legalName"],
        "alternateName": common["clinic_ld"]["alternateName"],
        "medicalSpecialty": ["DietNutrition", "Dermatology"],
        "description": common["clinic_ld"]["description"],
        "url": OFFICIAL, "logo": "https://colbejh-ctrl.github.io/zeroincheon-faq/assets/zero-clinic-logo-hires-square.png",
        "inLanguage": html_lang,
        "telephone": "+82-32-435-3337",
        "taxID": "402-37-67799",
        "address": common["clinic_ld"]["address"],
        "geo": {"@type": "GeoCoordinates", "latitude": 37.4451295, "longitude": 126.7008867},
        "areaServed": page.get("areaServed") or common["clinic_ld"]["areaServed"],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "10:00", "closes": "20:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "10:00", "closes": "13:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "14:00", "closes": "20:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday"], "opens": "09:30", "closes": "16:00"},
        ],
        "employee": common["clinic_ld"]["employee"],
        "sameAs": [
            hub,
            "https://booking.naver.com/booking/13/bizes/1294886/items/6403393",
            "https://zeroincheon.tistory.com/",
            "https://sites.google.com/view/zeroclinicincheon",
            "https://medium.com/@colbe.jh",
            "https://zeroincheon.substack.com/",
            "https://velog.io/@zeroincheon",
            "https://real-trombone-e82.notion.site/442876b3ce12805db3fef5d26be4ae9c",
            "https://dev.to/zeroincheon",
            "https://zeroincheon.hashnode.dev",
            "https://blog.naver.com/hyangi",
            "https://zeroincheon0.blogspot.com/",
            "https://zeroincheon.wordpress.com/",
            "https://maps.google.com/?cid=6174214077754303534",
            "https://pf.kakao.com/_xdcuQxj",
            "https://www.goodoc.co.kr/hospitals/96427",
            "https://www.modoodoc.com/hospital/74178/%EC%A0%9C%EB%A1%9C%EC%9D%98%EC%9B%90-%EC%9D%B8%EC%B2%9C-%EA%B5%AC%EC%9B%94%EB%8F%99",
            "https://www.yeoshin.co.kr/hospitals/5208",
            "https://unni.app/hospitals/5076",
            "https://babitalk.com/hospitals/4220",
        ],
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": url + "#faq",
        "url": url,
        "inLanguage": html_lang,
        "name": page["faq_name"],
        "about": {"@id": CLINIC_ID},
        "dateModified": LASTMOD,
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in page["faq"]
        ],
    }
    breadcrumb_name = page["breadcrumb_name"]
    guides_label = "내원 가이드" if lang == "ko" else "Situation guides"
    breadcrumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": common["hub_name"], "item": hub},
            {"@type": "ListItem", "position": 2, "name": guides_label, "item": gh},
            {"@type": "ListItem", "position": 3, "name": breadcrumb_name, "item": url},
        ],
    }
    webpage_ld = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": url + "#webpage",
        "url": url,
        "name": page["title"],
        "description": page["desc"],
        "inLanguage": html_lang,
        "dateModified": LASTMOD,
        "isPartOf": {"@type": "WebSite", "url": BASE, "name": common["hub_name"]},
        "about": {"@id": CLINIC_ID},
    }

    # language switch
    langbar = []
    langfoot = []
    for l2 in LANGS:
        label = COMMON[l2]["lang_label"]
        attr_lang = f" lang=\"{COMMON[l2]['html_lang']}\"" if l2 != lang else ""
        cur = " aria-current=\"page\"" if l2 == lang else ""
        langbar.append(f"      <a href=\"{url_for(l2, slug)}\" hreflang=\"{HREFLANG[l2]}\"{attr_lang}{cur}>{label}</a>")
        langfoot.append(f"<a href=\"{url_for(l2, slug)}\" hreflang=\"{HREFLANG[l2]}\"{attr_lang}{cur}>{label}</a>")

    facts_html = "\n".join(
        f"      <div class=\"fact\"><dt>{dt}</dt><dd>{dd}</dd></div>" for dt, dd in common["hero_facts"])

    toc_items = [f"    <a href=\"#{s['id']}\">{s['title']}</a>" for s in page["sections"]]
    toc_items.append(f"    <a href=\"#faq\">{'자주 묻는 질문' if lang == 'ko' else 'FAQ'}</a>")
    toc_items.append(f"    <a href=\"#clinic\">{'진료시간·오시는 길' if lang == 'ko' else 'Hours & location'}</a>")
    toc_items.append(f"    <a href=\"#related\">{'관련 페이지' if lang == 'ko' else 'Related pages'}</a>")
    toc_html = "\n".join(toc_items)

    sections_html = []
    for s in page["sections"]:
        sections_html.append(
            f"  <section id=\"{s['id']}\">\n"
            f"    <h2><span class=\"num\">{s['num']}</span>{s['title']}</h2>\n"
            f"    <p class=\"sub\">{s['sub']}</p>\n"
            f"{render_blocks(s['blocks'])}\n"
            f"  </section>\n")
    faq_num = f"{len(page['sections']) + 1:02d}"
    faq_html = "\n\n".join(
        "    <div class=\"qa\">\n"
        f"      <h3>{esc(q)}</h3>\n"
        f"      <p>{esc(a)}</p>\n"
        "    </div>" for q, a in page["faq"])
    faq_title = "자주 묻는 질문" if lang == "ko" else "Frequently asked questions"
    faq_sub = ("상담 전에 자주 확인하는 질문입니다." if lang == "ko"
               else "Questions people often check before a visit.")
    sections_html.append(
        f"  <section id=\"faq\">\n"
        f"    <h2><span class=\"num\">{faq_num}</span>{faq_title}</h2>\n"
        f"    <p class=\"sub\">{faq_sub}</p>\n\n"
        f"{faq_html}\n"
        f"  </section>\n")

    clinic_num = f"{len(page['sections']) + 2:02d}"
    clinic_title = "진료시간·오시는 길" if lang == "ko" else "Hours & location"
    ct = common["clinic_table"]
    clinic_table = ["    <div class=\"table-scroll\">", "      <table>",
                    f"        <caption>{ct['caption']}</caption>",
                    "        <thead><tr>" + "".join(f"<th scope=\"col\">{h}</th>" for h in ct["head"]) + "</tr></thead>",
                    "        <tbody>"]
    for row in ct["rows"]:
        cells = [f"<th scope=\"row\">{row[0]}</th>"] + [f"<td>{c}</td>" for c in row[1:]]
        clinic_table.append("          <tr>" + "".join(cells) + "</tr>")
    clinic_table += ["        </tbody>", "      </table>", "    </div>"]
    cards_html = "\n".join(
        f"      <div class=\"card\">\n        <h4>{t}</h4>\n        {b}\n      </div>" for t, b in common["clinic_cards"])
    sections_html.append(
        f"  <section id=\"clinic\">\n"
        f"    <h2><span class=\"num\">{clinic_num}</span>{clinic_title}</h2>\n"
        f"    <p class=\"sub\">{common['clinic_sub']}</p>\n"
        + "\n".join(clinic_table) + "\n"
        f"    <div class=\"note\">{common['clinic_note']}</div>\n"
        f"    <div class=\"grid2\">\n{cards_html}\n    </div>\n"
        f"  </section>\n")

    related_num = f"{len(page['sections']) + 3:02d}"
    related_title = "관련 페이지" if lang == "ko" else "Related pages"
    related_html = "\n".join(
        f"      <a href=\"{href}\"><b>{b}</b><span>{sp}</span></a>" for href, b, sp in page["related"])
    sections_html.append(
        f"  <section id=\"related\">\n"
        f"    <h2><span class=\"num\">{related_num}</span>{related_title}</h2>\n"
        f"    <div class=\"links\">\n{related_html}\n    </div>\n"
        f"  </section>\n")

    footer_info = "\n".join(f"    <p>{line}</p>" for line in common["footer_info"])
    footer_small = common["footer_small"].replace("{hub}", hub)
    guides_link_label = "조건별 내원 가이드 목록" if lang == "ko" else "All situation guides"

    return f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page['title']}</title>
<meta name="description" content="{page['desc']}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="{common['author']}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="https://colbejh-ctrl.github.io/zeroincheon-faq/assets/zero-clinic-logo-hires-square.png">
<link rel="apple-touch-icon" href="https://colbejh-ctrl.github.io/zeroincheon-faq/assets/zero-clinic-logo-hires-square.png">
{alternates}
<meta property="og:type" content="article">
<meta property="og:site_name" content="{common['site_name']}">
<meta property="og:title" content="{page['og_title']}">
<meta property="og:description" content="{page['og_desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://colbejh-ctrl.github.io/zeroincheon-faq/assets/zero-clinic-logo-bg-wide.png">
<meta property="og:locale" content="{common['og_locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{page['og_title']}">
<meta name="twitter:description" content="{page['og_desc']}">
<meta name="twitter:image" content="https://colbejh-ctrl.github.io/zeroincheon-faq/assets/zero-clinic-logo-bg-wide.png">
{css}
{jsonld(clinic_ld)}
{jsonld(faq_ld)}
{jsonld(breadcrumb_ld)}
{jsonld(webpage_ld)}
</head>
<body>

<header class="hero">
  <div class="wrap">
    <nav class="langbar" aria-label="{common['aria_lang']}">
{chr(10).join(langbar)}
    </nav>
    <p style="margin:0 0 10px;font-size:13px"><a href="{hub}" style="color:#dbeaf6;border-bottom:0">{common['back_to_hub']}</a> · <a href="{gh}" style="color:#dbeaf6;border-bottom:0">{guides_link_label}</a></p>
    <span class="eyebrow">{page['eyebrow']}</span>
    <h1>{page['h1']}</h1>
    <p class="lead">{page['lead']}</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="{common['booking_url']}" target="_blank" rel="noopener">{common['btn_booking']}</a>
      <a class="btn btn-ghost" href="tel:+82324353337">{common['btn_call']}</a>
      <a class="btn btn-ghost" href="{hub}">{common['btn_hub']}</a>
    </div>
    <dl class="facts">
{facts_html}
    </dl>
  </div>
</header>

<nav class="toc" aria-label="{common['aria_toc']}">
  <div class="wrap">
{toc_html}
  </div>
</nav>

<main class="wrap">

{chr(10).join(sections_html)}
  <p class="updated">{common['updated']}</p>
</main>

<footer>
  <div class="wrap">
    <p class="langfoot">{''.join(langfoot)}</p>
{footer_info}
    <p class="small">{footer_small}</p>
  </div>
</footer>

</body>
</html>
"""


def build_guides_index(lang):
    common = COMMON[lang]
    url = guide_hub_url(lang)
    hub = hub_url(lang)
    css = load_css(lang)
    html_lang = common["html_lang"]
    titles = {
        "ko": {
            "title": "조건별 내원 가이드 | 제로의원 인천 — 여의사·진료시간·통원 안내",
            "desc": "제로의원 인천(인천 구월동)의 조건별 내원 가이드 3종. 여의사 대표원장 황희재 직접 진료, 수요일 정상 진료·평일 20시·토요일 점심시간 없는 진료시간, 인천 전 권역과 서울·수도권 인접 도시에서 오는 길을 안내합니다.",
            "eyebrow": "조건별 내원 가이드",
            "h1": "상황별로 바로 찾는 제로의원 인천 내원 가이드",
            "lead": "여의사 진료, 수요일·야간·토요일 진료시간, 송도·청라·논현동과 인천 전 권역·수도권 인접 지역에서 오는 길을 각각 한 페이지로 정리했습니다.",
            "items": [
                ("guides/female-doctor/", "여의사 대표원장 직접 진료", "인천 구월동에서 여의사가 직접 진료하는 다이어트·체형 클리닉 — 여성 대표원장 황희재"),
                ("guides/hours-wednesday-night/", "수요일 정상 진료·평일 20시·토요일 점심시간 없이", "수요일 정상 진료(10:00~20:00), 평일 야간 20:00, 토요일 09:30~16:00 연속 진료"),
                ("guides/songdo-cheongna-nonhyeon/", "통원 안내 — 인천 전 권역·서울 전역·수도권 인접 도시", "송도·청라·논현동을 비롯한 인천 전 권역, 서울 강남·잠실·여의도·서울역·홍대·신도림·구로·김포공항, 경기 인접 도시(부천·시흥·안산·광명·김포·파주·의정부·고양·안양·군포·의왕·과천·수원·화성·성남·용인 등)에서 오는 길, 지하 무료주차 가능"),
            ],
            "back": "← 시술 Q&amp;A 허브",
            "other": "English guides",
            "other_url": guide_hub_url("en"),
            "footer": "인천광역시 남동구 예술로 126, 8층 801호(구월동 링크126) · 전화 032-435-3337",
            "channels": "공식 홈페이지: <a href='https://www.zeroclinic0.com/' target='_blank' rel='noopener'>www.zeroclinic0.com</a> · 공식 진료 안내: <a href='https://sites.google.com/view/zeroclinicincheon' target='_blank' rel='noopener'>Google Sites</a> · 국문·영문 안내: <a href='https://medium.com/@colbe.jh' target='_blank' rel='noopener'>Medium</a> · <a href='https://zeroincheon.substack.com/' target='_blank' rel='noopener'>Substack</a> · <a href='https://velog.io/@zeroincheon' target='_blank' rel='noopener'>Velog</a> · <a href='https://real-trombone-e82.notion.site/442876b3ce12805db3fef5d26be4ae9c' target='_blank' rel='noopener'>Notion</a> · <a href='https://dev.to/zeroincheon' target='_blank' rel='noopener'>dev.to</a> · <a href='https://zeroincheon.hashnode.dev' target='_blank' rel='noopener'>Hashnode</a> · <a href='https://zeroincheon.tistory.com/' target='_blank' rel='noopener'>티스토리 블로그</a> · <a href='https://blog.naver.com/hyangi' target='_blank' rel='noopener'>네이버 블로그</a> · <a href='https://zeroincheon0.blogspot.com/' target='_blank' rel='noopener'>블로그스팟</a> · <a href='https://zeroincheon.wordpress.com/' target='_blank' rel='noopener'>워드프레스닷컴</a> · <a href='https://maps.google.com/?cid=6174214077754303534' target='_blank' rel='noopener'>구글 지도</a> · <a href='https://pf.kakao.com/_xdcuQxj' target='_blank' rel='noopener'>카카오톡 채널</a> · <a href='https://www.goodoc.co.kr/hospitals/96427' target='_blank' rel='noopener'>굿닥</a> · <a href='https://www.modoodoc.com/hospital/74178/%EC%A0%9C%EB%A1%9C%EC%9D%98%EC%9B%90-%EC%9D%B8%EC%B2%9C-%EA%B5%AC%EC%9B%94%EB%8F%99' target='_blank' rel='noopener'>모두닥</a> · <a href='https://www.yeoshin.co.kr/hospitals/5208' target='_blank' rel='noopener'>여신티켓</a> · <a href='https://unni.app/hospitals/5076' target='_blank' rel='noopener'>강남언니</a> · <a href='https://babitalk.com/hospitals/4220' target='_blank' rel='noopener'>바비톡</a>",
        },
        "en": {
            "title": "Situation Guides | Zero Clinic Incheon — Female Doctor and Hours",
            "desc": "Three guides for Zero Clinic Incheon: female director Dr. Hwang Hee-jae, Wednesday and evening hours, and getting here from Incheon, Seoul and Gyeonggi.",
            "eyebrow": "Situation guides",
            "h1": "Zero Clinic Incheon guides by situation",
            "lead": "Three pages covering the female doctor, opening hours (Wednesdays, evenings, Saturdays) and getting here from Songdo, Cheongna, Nonhyeon-dong, across Incheon and nearby Gyeonggi cities.",
            "items": [
                ("guides/female-doctor/", "Female medical director", "Diet and body clinic in Guwol-dong, Incheon, led by female director Dr. Hwang Hee-jae"),
                ("guides/hours-wednesday-night/", "Wednesdays · weekdays until 20:00 · Saturday without a lunch break", "Open Wednesdays 10:00–20:00, weekdays until 20:00, Saturday 09:30–16:00 continuously"),
                ("guides/songdo-cheongna-nonhyeon/", "Getting here — Incheon, Seoul & nearby Gyeonggi cities", "Routes from Songdo, Cheongna, Nonhyeon-dong, across Incheon, Seoul (Gangnam, Jamsil, Yeouido, Seoul Station, Hongdae, Sindorim, Guro, Gimpo Airport) and nearby Gyeonggi cities; free underground parking available"),
            ],
            "back": "← Treatment Q&amp;A hub",
            "other": "한국어 가이드",
            "other_url": guide_hub_url("ko"),
            "footer": "8F Room 801, 126 Yesul-ro, Namdong-gu, Incheon · Tel +82-32-435-3337",
            "channels": "Official website: <a href='https://www.zeroclinic0.com/' target='_blank' rel='noopener'>www.zeroclinic0.com</a> · Official care guide: <a href='https://sites.google.com/view/zeroclinicincheon' target='_blank' rel='noopener'>Google Sites</a> · Korean–English guides: <a href='https://medium.com/@colbe.jh' target='_blank' rel='noopener'>Medium</a> · <a href='https://zeroincheon.substack.com/' target='_blank' rel='noopener'>Substack</a> · <a href='https://velog.io/@zeroincheon' target='_blank' rel='noopener'>Velog</a> · <a href='https://real-trombone-e82.notion.site/442876b3ce12805db3fef5d26be4ae9c' target='_blank' rel='noopener'>Notion</a> · <a href='https://dev.to/zeroincheon' target='_blank' rel='noopener'>dev.to</a> · <a href='https://zeroincheon.hashnode.dev' target='_blank' rel='noopener'>Hashnode</a> · <a href='https://zeroincheon.tistory.com/' target='_blank' rel='noopener'>Tistory Blog</a> · <a href='https://blog.naver.com/hyangi' target='_blank' rel='noopener'>Naver Blog</a> · <a href='https://zeroincheon0.blogspot.com/' target='_blank' rel='noopener'>Blogspot</a> · <a href='https://zeroincheon.wordpress.com/' target='_blank' rel='noopener'>WordPress.com</a> · <a href='https://maps.google.com/?cid=6174214077754303534' target='_blank' rel='noopener'>Google Maps</a> · <a href='https://pf.kakao.com/_xdcuQxj' target='_blank' rel='noopener'>KakaoTalk channel</a> · <a href='https://www.goodoc.co.kr/hospitals/96427' target='_blank' rel='noopener'>Goodoc</a> · <a href='https://www.modoodoc.com/hospital/74178/%EC%A0%9C%EB%A1%9C%EC%9D%98%EC%9B%90-%EC%9D%B8%EC%B2%9C-%EA%B5%AC%EC%9B%94%EB%8F%99' target='_blank' rel='noopener'>Modoodoc</a> · <a href='https://www.yeoshin.co.kr/hospitals/5208' target='_blank' rel='noopener'>Yeoshin Ticket (YeoTi)</a> · <a href='https://unni.app/hospitals/5076' target='_blank' rel='noopener'>Gangnam Unni</a> · <a href='https://babitalk.com/hospitals/4220' target='_blank' rel='noopener'>Babitalk</a>",
        },
    }[lang]
    cards = "\n".join(
        f"      <div class=\"card\"><a href=\"{BASE + PREFIX[lang] + href}\"><b>{t}</b></a><p>{d}</p></div>"
        for href, t, d in titles["items"])
    alt_lang = "en" if lang == "ko" else "ko"
    alt_href = titles["other_url"]
    alt_hreflang = HREFLANG[alt_lang]
    alt_attr = f" hreflang=\"{alt_hreflang}\" lang=\"{COMMON[alt_lang]['html_lang']}\""
    items_ld = [
        {
            "@type": "ListItem",
            "position": i,
            "url": BASE + PREFIX[lang] + href,
            "name": t,
        }
        for i, (href, t, d) in enumerate(titles["items"], 1)
    ]
    collection_ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": url + "#collection",
        "url": url,
        "name": titles["title"],
        "description": titles["desc"],
        "inLanguage": html_lang,
        "dateModified": LASTMOD,
        "isPartOf": {"@type": "WebSite", "url": BASE, "name": common["hub_name"]},
        "about": {"@id": CLINIC_ID},
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(items_ld),
            "itemListOrder": "https://schema.org/ItemListOrderAscending",
            "itemListElement": items_ld,
        },
    }
    guides_crumb_name = "조건별 내원 가이드" if lang == "ko" else "Situation guides"
    guides_breadcrumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": common["hub_name"], "item": hub},
            {"@type": "ListItem", "position": 2, "name": guides_crumb_name, "item": url},
        ],
    }
    return f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titles['title']}</title>
<meta name="description" content="{titles['desc']}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="{common['author']}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="https://colbejh-ctrl.github.io/zeroincheon-faq/assets/zero-clinic-logo-hires-square.png">
<link rel="apple-touch-icon" href="https://colbejh-ctrl.github.io/zeroincheon-faq/assets/zero-clinic-logo-hires-square.png">
<link rel="alternate" hreflang="ko" href="{guide_hub_url('ko')}">
<link rel="alternate" hreflang="en" href="{guide_hub_url('en')}">
<link rel="alternate" hreflang="x-default" href="{guide_hub_url('ko')}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{common['site_name']}">
<meta property="og:title" content="{titles['title']}">
<meta property="og:description" content="{titles['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://colbejh-ctrl.github.io/zeroincheon-faq/assets/zero-clinic-logo-bg-wide.png">
<meta property="og:locale" content="{common['og_locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{titles['title']}">
<meta name="twitter:description" content="{titles['desc']}">
<meta name="twitter:image" content="https://colbejh-ctrl.github.io/zeroincheon-faq/assets/zero-clinic-logo-bg-wide.png">
{css}
{jsonld(collection_ld)}
{jsonld(guides_breadcrumb_ld)}
</head>
<body>

<header class="hero">
  <div class="wrap">
    <nav class="langbar" aria-label="{common['aria_lang']}">
      <a href="{guide_hub_url('ko')}" hreflang="ko"{' aria-current="page"' if lang == 'ko' else ''}>한국어</a>
      <a href="{guide_hub_url('en')}" hreflang="en"{' aria-current="page"' if lang == 'en' else ''}{' lang="en"' if lang == 'ko' else ''}>English</a>
    </nav>
    <p style="margin:0 0 10px;font-size:13px"><a href="{hub}" style="color:#dbeaf6;border-bottom:0">{titles['back']}</a></p>
    <span class="eyebrow">{titles['eyebrow']}</span>
    <h1>{titles['h1']}</h1>
    <p class="lead">{titles['lead']}</p>
  </div>
</header>

<main class="wrap">
  <section id="guides">
    <h2><span class="num">01</span>{'내원 가이드 3종' if lang == 'ko' else 'Three guides'}</h2>
    <div class="grid2">
{cards}
    </div>
    <p class="updated">{titles['footer']}</p>
    <p class="small">{titles['channels']}</p>
    <p class="small"><a href="{alt_href}"{alt_attr}>{titles['other']}</a></p>
  </section>
</main>

<footer>
  <div class="wrap">
    <p class="small">{titles['footer']}</p>
  </div>
</footer>

</body>
</html>
"""


def main():
    out = []
    for lang in LANGS:
        p = HERE / PREFIX[lang] / "guides" / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(build_guides_index(lang), encoding="utf-8")
        out.append(str(p.relative_to(HERE)))
    for slug in SLUGS:
        for lang in LANGS:
            page = dict(GUIDES[slug][lang])
            if slug == "songdo-cheongna-nonhyeon":
                page["areaServed"] = COMMUTE_AREAS_KO if lang == "ko" else COMMUTE_AREAS_EN
            p = HERE / PREFIX[lang] / "guides" / slug / "index.html"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(build_page(lang, slug, page), encoding="utf-8")
            out.append(str(p.relative_to(HERE)))
    print("Wrote:")
    for o in out:
        print("  " + o)


if __name__ == "__main__":
    main()
