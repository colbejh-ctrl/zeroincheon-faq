#!/usr/bin/env python3
"""Build the 20 multilingual treatment detail pages for zeroincheon-faq.

Reads content from treatments_content/{ko,en,ja,zh,ar}.py and the CSS from the
hub pages, then writes [lang/]treatments/<slug>/index.html inside this repo.
Arabic (ar) pages are RTL (<html lang="ar" dir="rtl">).
Usage: python3 build_treatments.py
"""
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parent.parent
REPO = HERE
BASE = "https://colbejh-ctrl.github.io/zeroincheon-faq/"
OFFICIAL = 'https://www.zeroclinic0.com/'  # 병원 대표 URL (FAQ는 보조 채널)
CLINIC_ID = OFFICIAL + '#clinic'

sys.path.insert(0, str(HERE / "treatments_content"))
import ko as content_ko  # noqa: E402
import en as content_en  # noqa: E402
import ja as content_ja  # noqa: E402
import zh as content_zh  # noqa: E402
import ar as content_ar  # noqa: E402

CONTENT = {
    "ko": content_ko,
    "en": content_en,
    "ja": content_ja,
    "zh": content_zh,
    "ar": content_ar,
}
PREFIX = {"ko": "", "en": "en/", "ja": "ja/", "zh": "zh/", "ar": "ar/"}
SLUGS = ["fat-dissolving", "onda-lifting", "obesity-medication", "contour-injection"]
LANGS = ["ko", "en", "ja", "zh", "ar"]
HREFLANG = {"ko": "ko", "en": "en", "ja": "ja", "zh": "zh-Hans", "ar": "ar"}
RTL = {"ar"}


def url_for(lang, slug):
    return BASE + PREFIX[lang] + "treatments/" + slug + "/"


def hub_url(lang):
    return BASE + PREFIX[lang]


def esc(text):
    return html.escape(text, quote=False)


def load_css(lang):
    hub = REPO / PREFIX[lang] / "index.html"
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
        elif kind == "p_small":
            out.append(f"    <p class=\"small\">{block[1]}</p>")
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


def build_page(lang, slug):
    mod = CONTENT[lang]
    common = mod.COMMON
    page = mod.PAGES[slug]
    html_lang = common["html_lang"]
    url = url_for(lang, slug)
    hub = hub_url(lang)
    css = load_css(lang)

    # --- head links ---
    alternates = []
    for l2 in LANGS:
        alternates.append(
            f"<link rel=\"alternate\" hreflang=\"{HREFLANG[l2]}\" href=\"{url_for(l2, slug)}\">")
    alternates.append(f"<link rel=\"alternate\" hreflang=\"x-default\" href=\"{url_for('ko', slug)}\">")
    alternates_html = "\n".join(alternates)

    og_alt = "\n".join(
        f"<meta property=\"og:locale:alternate\" content=\"{loc}\">" for loc in common["og_alt"])

    # --- JSON-LD ---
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
        "areaServed": common["clinic_ld"]["areaServed"],
        "openingHoursSpecification": common["clinic_ld"]["openingHoursSpecification"],
        "availableService": common["clinic_ld"]["availableService"],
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
            "https://babitalk.com/hospitals/4220"
        ]
    }
    proc = page["procedure"]
    procedure_ld = {
        "@context": "https://schema.org",
        "@type": "MedicalProcedure",
        "@id": url + "#procedure",
        "name": proc["name"],
        "alternateName": proc.get("alternateName", []),
        "description": proc["description"],
        "procedureType": "https://schema.org/NoninvasiveProcedure",
        "bodyLocation": proc["bodyLocation"],
        "howPerformed": proc["howPerformed"],
        "preparation": proc["preparation"],
        "followup": proc["followup"],
        "url": url,
        "inLanguage": html_lang,
        "provider": {"@id": CLINIC_ID}
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": url + "#faq",
        "url": url,
        "inLanguage": html_lang,
        "name": page["faq_name"],
        "about": {"@id": url + "#procedure"},
        "dateModified": "2026-12-22",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a}
            } for q, a in page["faq"]
        ]
    }
    breadcrumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": common["hub_name"], "item": hub},
            {"@type": "ListItem", "position": 2, "name": proc["name"], "item": url}
        ]
    }

    # --- header langbar (same treatment in each language) ---
    langbar = []
    langfoot = []
    for l2 in LANGS:
        label = CONTENT[l2].COMMON["lang_label"]
        attr_lang = f" lang=\"{CONTENT[l2].COMMON['html_lang']}\"" if l2 != lang else ""
        cur = " aria-current=\"page\"" if l2 == lang else ""
        langbar.append(
            f"      <a href=\"{url_for(l2, slug)}\" hreflang=\"{HREFLANG[l2]}\"{attr_lang}{cur}>{label}</a>")
        langfoot.append(
            f"<a href=\"{url_for(l2, slug)}\" hreflang=\"{HREFLANG[l2]}\"{attr_lang}{cur}>{label}</a>")
    langbar_html = "\n".join(langbar)
    langfoot_html = "".join(langfoot)

    # --- hero facts ---
    facts_html = "\n".join(
        f"      <div class=\"fact\"><dt>{dt}</dt><dd>{dd}</dd></div>" for dt, dd in common["hero_facts"])

    # --- toc ---
    toc_html = "\n".join(
        f"    <a href=\"#{tid}\">{label}</a>" for tid, label in common["toc"])
    toc = dict(common["toc"])

    # --- summary ---
    summary_items = "\n".join(
        f"      <li><strong>{label}</strong> — {body}</li>" for label, body in page["summary_items"])

    # --- faq ---
    faq_html = "\n\n".join(
        "    <div class=\"qa\">\n"
        f"      <h3>{esc(q)}</h3>\n"
        f"      <p>{esc(a)}</p>\n"
        "    </div>" for q, a in page["faq"])

    # --- others ---
    others_cards = []
    for other in SLUGS:
        if other == slug:
            continue
        name, desc = common["others_items"][other]
        others_cards.append(
            f"      <a href=\"{url_for(lang, other)}\"><b>{name}</b><span>{desc}</span></a>")
    others_cards.append(
        f"      <a href=\"{hub}\"><b>{common['others_hub'][0]}</b><span>{common['others_hub'][1]}</span></a>")
    others_html = "\n".join(others_cards)

    clinic_blocks_html = render_blocks(common["clinic_blocks"])

    footer_small = common["footer_small"].replace("{hub_link}", f"<a href=\"{hub}\">{common['hub_name']}</a>")
    dir_attr = ' dir="rtl"' if lang in RTL else ""
    doctor_html = (f"\n    <div class=\"doc-highlight\">{page['doctor_note']}</div>" if page.get("doctor_note") else "")

    out = f"""<!DOCTYPE html>
<html lang="{html_lang}"{dir_attr}>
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
{alternates_html}
<meta property="og:type" content="article">
<meta property="og:site_name" content="{common['site_name']}">
<meta property="og:title" content="{page['og_title']}">
<meta property="og:description" content="{page['og_desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://colbejh-ctrl.github.io/zeroincheon-faq/assets/zero-clinic-logo-bg-wide.png">
<meta property="og:locale" content="{common['og_locale']}">
{og_alt}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{page['og_title']}">
<meta name="twitter:description" content="{page['og_desc']}">
<meta name="twitter:image" content="https://colbejh-ctrl.github.io/zeroincheon-faq/assets/zero-clinic-logo-bg-wide.png">
{css}
{jsonld(clinic_ld)}
{jsonld(procedure_ld)}
{jsonld(faq_ld)}
{jsonld(breadcrumb_ld)}
</head>
<body>

<header class="hero">
  <div class="wrap">
    <nav class="langbar" aria-label="{common['aria_lang']}">
{langbar_html}
    </nav>
    <p style="margin:0 0 10px;font-size:13px"><a href="{hub}" style="color:#dbeaf6;border-bottom:0">{common['back_to_hub']}</a></p>
    <span class="eyebrow">{page['eyebrow']}</span>
    <h1>{page['h1']}</h1>
    <p class="lead">{page['lead']}</p>{doctor_html}
    <div class="hero-actions">
      <a class="btn btn-primary" href="https://booking.naver.com/booking/13/bizes/1294886/items/6403393" target="_blank" rel="noopener">{common['btn_booking']}</a>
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

  <section id="summary">
    <h2><span class="num">01</span>{toc['summary']}</h2>
    <p class="sub">{page['summary_sub']}</p>
    <ul>
{summary_items}
    </ul>
    <p class="updated">{common['updated']}</p>
  </section>

  <section id="about">
    <h2><span class="num">02</span>{toc['about']}</h2>
    <p class="sub">{page['about_sub']}</p>
{render_blocks(page['about_blocks'])}
  </section>

  <section id="process">
    <h2><span class="num">03</span>{toc['process']}</h2>
    <p class="sub">{page['process_sub']}</p>
{render_blocks(page['process_blocks'])}
  </section>

  <section id="fee">
    <h2><span class="num">04</span>{toc['fee']}</h2>
    <p class="sub">{page['fee_sub']}</p>
{render_blocks(page['fee_blocks'])}
  </section>

  <section id="faq">
    <h2><span class="num">05</span>{toc['faq']}</h2>
    <p class="sub">{page['faq_sub']}</p>

{faq_html}
  </section>

  <section id="others">
    <h2><span class="num">06</span>{toc['others']}</h2>
    <p class="sub">{common['others_sub']}</p>
    <div class="links">
{others_html}
    </div>
  </section>

  <section id="clinic">
    <h2><span class="num">07</span>{toc['clinic']}</h2>
    <p class="sub">{common['clinic_sub']}</p>
{clinic_blocks_html}
  </section>

</main>

<footer>
  <div class="wrap">
    <p class="langfoot">{langfoot_html}</p>
    <p>{common['footer_line1']}</p>
    <p>{common['footer_line2']}</p>
    <p>{common['footer_line3']}</p>
    <p class="small">{common['footer_disclaimer']}</p>
    <p class="small">{footer_small}</p>
  </div>
</footer>

</body>
</html>
"""
    out_path = REPO / PREFIX[lang] / "treatments" / slug / "index.html"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out, encoding="utf-8")
    return out_path


def main():
    written = []
    for lang in LANGS:
        for slug in SLUGS:
            written.append(build_page(lang, slug))
    for p in written:
        print(p.relative_to(WORKSPACE))


if __name__ == "__main__":
    main()
