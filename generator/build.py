#!/usr/bin/env python3
"""Build drivrhud.com: copy the hand-made pages and generate the guide pages.

    python3 generator/build.py --out _site            # build into _site
    python3 generator/build.py --out _site --offline  # use the cached manifests only
    python3 generator/build.py --update-cache         # refresh generator/data/manifests.json

No dependencies outside the Python standard library.
"""
import argparse
import html
import json
import math
import shutil
import statistics
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import config  # noqa: E402
from i18n import UI, fmt_date, fmt_int, fmt_dec, fmt_mb, region_name  # noqa: E402
from features import FEATURES  # noqa: E402
from countries import COUNTRIES, LIMIT_TEXT  # noqa: E402
from cameras import CAMERA, AVERAGE, CAMERA_HREFLANG  # noqa: E402

CACHE = HERE / "data" / "manifests.json"
EXCLUDE = {".git", ".github", "generator", "_site", "README.md", ".DS_Store", ".gitignore"}
LANG_NAMES = {"en": "English", "nl": "Nederlands", "de": "Deutsch", "fr": "Français", "es": "Español", "it": "Italiano"}
FORBIDDEN = ["—", "–"]  # em and en dash: never in user-facing text
esc = html.escape


# ------------------------------------------------------------------ data
def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "drivrhud-site-builder"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def load_manifests(offline):
    if not offline:
        try:
            first = fetch_json(config.MANIFEST_URL)
            out = {first["site"]: first}
            for key, base in first.get("sites", {}).items():
                if key not in out:
                    out[key] = fetch_json(base.rstrip("/") + "/manifest.json")
            print(f"manifests: fetched {', '.join(sorted(out))}")
            return out
        except Exception as e:  # network trouble: fall back to the cache
            print(f"manifests: fetch failed ({e}), using cache", file=sys.stderr)
    return json.loads(CACHE.read_text())


def regions_from(manifests):
    regions, dates = {}, []
    for m in manifests.values():
        dates.append(m["datum"])
        for r in m["regions"]:
            regions[r["id"]] = r
    return regions, min(dates)


def tile_km(region):
    lat = (region["bbox"][1] + region["bbox"][3]) / 2
    return 40075.016 * math.cos(math.radians(lat)) / 8192


# ------------------------------------------------------------------ page model
class Page:
    def __init__(self, key, lang, slug, group, hreflang=None, **kw):
        self.key, self.lang, self.group = key, lang, group
        self.path = f"/{lang}/" + (f"{slug}/" if slug else "")
        self.hreflang = hreflang or lang
        self.title = kw.get("title", "")
        self.desc = kw.get("desc", "")
        self.h1 = kw.get("h1", "")
        self.lead = kw.get("lead", "")
        self.sections = kw.get("sections", [])
        self.faq = kw.get("faq", [])
        self.upcoming = kw.get("upcoming", False)
        self.currency = kw.get("currency", "EUR")
        self.lastmod = kw.get("lastmod", config.CONTENT_DATE)
        self.kind = kw.get("kind", "")
        self.country = kw.get("country")
        self.label = kw.get("label", self.h1)

    @property
    def url(self):
        return config.SITE + self.path


def store_url(ct):
    assert len(ct) <= 40, ct
    pt = f"pt={config.PROVIDER_TOKEN}&" if config.PROVIDER_TOKEN else ""
    return f"https://apps.apple.com/app/apple-store/id{config.APP_ID}?{pt}ct={ct}&mt=8"


# ------------------------------------------------------------------ builders
def feature_pages():
    pages = []
    for fid, by_lang in FEATURES.items():
        for lang, t in by_lang.items():
            pages.append(Page(f"{fid}-{lang}", lang, t["slug"], f"feature:{fid}", kind="feature", label=t["h1"], **{k: v for k, v in t.items() if k != "slug"}))
    return pages


def limit_table(rows, lang, unit):
    ui = UI[lang]
    out = [f"<div class='tbl'><table><thead><tr><th>{ui['road']}</th><th>{ui['limit']} ({unit})</th></tr></thead><tbody>"]
    for key, val in rows:
        v = val if isinstance(val, str) else val[lang]
        out.append(f"<tr><td>{ui[key]}</td><td>{esc(v)}</td></tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def stats_box(rows):
    cells = "".join(f"<div><span class='k'>{esc(k)}</span><span class='v'>{esc(v)}</span></div>" for k, v in rows)
    return f"<div class='stats'>{cells}</div>"


def us_table(regions, lang):
    ui = UI[lang]
    states = sorted((r for r in regions.values() if r["group"] == "us"), key=lambda r: r.get("name", r["id"]))
    rows = "".join(f"<tr><td>{esc(r.get('name', r['id']))}</td><td class='num'>{fmt_int(r['tiles'], lang)}</td><td class='num'>{fmt_mb(r['pack'], lang)}</td></tr>" for r in states)
    return (f"<div class='tbl'><table><thead><tr><th>{ui['region']}</th><th class='num'>{ui['tiles']}</th><th class='num'>{ui['size']}</th></tr></thead>"
            f"<tbody>{rows}</tbody></table></div>")


def limit_pages(regions, datum, cam_links):
    pages = []
    lastmod = max(datum, config.CONTENT_DATE)
    for cid, c in COUNTRIES.items():
        if c["regions"] == "us":
            rs = [r for r in regions.values() if r["group"] == "us"]
        else:
            rs = [regions[i] for i in c["regions"] if i in regions]
        if not rs:
            print(f"skip {cid}: no data")
            continue
        tiles = sum(r["tiles"] for r in rs)
        pack = sum(r["pack"] for r in rs)
        for lang in c["langs"]:
            t, ui = LIMIT_TEXT[lang], UI[lang]
            country, in_country = c["names"][lang]
            date = fmt_date(datum, lang)
            if cid == "us":
                med = statistics.median(r["pack"] for r in rs)
                size = fmt_mb(med, lang) + (" per state" if lang == "en" else " por estado")
                dl = "the states you drive through" if lang == "en" else "los estados por los que pasas"
            else:
                size, dl = fmt_mb(pack, lang), country
            v = dict(country=country, in_country=in_country, tiles=fmt_int(tiles, lang), size=size, date=date)
            stats = [(ui["tiles"], fmt_int(tiles, lang))]
            if cid != "us":
                km = tile_km(rs[0])
                stats += [(ui["tile_size"], ui["about_km"].format(fmt_dec(km, lang))),
                          (ui["area"], fmt_int(tiles * km * km, lang) + " km²")]
            stats += [(ui["size"], fmt_mb(pack, lang)), (ui["data_from"], date)]
            if len(rs) == 1 and rs[0]["id"] != cid:
                stats.insert(0, (ui["region"], region_name(rs[0]["id"], lang)))
            how = t["how"].format(**{**v, "country": dl})
            sections = [
                (t["how_h"].format(**v), f"<p>{how}</p><p class='muted'>{t['pro_tag']} {ui['signs']}</p>"),
                (t["data_h"].format(**v), stats_box(stats) + (us_table(regions, lang) if cid == "us" else "")),
                (t["limits_h"].format(**v), f"<p>{t['limits_intro']}</p>" + limit_table(c["limits"], lang, c["unit"])),
                (t["local_h"], "<ul>" + "".join(f"<li>{x}</li>" for x in c["local"][lang]) + "</ul>"),
            ]
            cam = c.get("camera")
            soon = "" if config.CAMERAS_LIVE else t["soon"]
            cam_html = None
            if cam == "legal":
                link = cam_links.get((cid, lang))
                txt = c.get("cam_text", {}).get(lang, t["cam_legal"].split(". ")[0] + ".").format(in_country=in_country, soon=soon)
                if link:
                    txt += " " + t["cam_legal"].split(". ", 1)[1].format(link=link)
                cam_html = txt
            elif cam == "banned":
                cam_html = t["cam_banned"].format(law=c["camera_law"][lang], in_country=in_country)
            elif cam == "danger":
                law = {"fr": "En France, signaler l'emplacement exact des radars est interdit : seules des zones de danger de plusieurs kilomètres peuvent être indiquées.",
                       "en": "In France, showing the exact location of speed cameras is banned: only danger zones several kilometres long may be shown."}[lang]
                cam_html = t["cam_danger"].format(law=law, soon=soon, link=cam_links.get((cid, lang), ""))
            if cam_html:
                sections.append((t["cam_h"], f"<p>{cam_html}</p>"))
            fo, ff, fr = t["faq_offline"], t["faq_fresh"], t["faq_free"]
            faq = [(fo[0].format(**v), fo[1].format(**v))]
            faq += c["faq"][lang]
            faq += [(ff[0], ff[1].format(**v)), fr]
            if cid == "us":  # "Download the states..." reads better than the generic sentence
                faq[0] = (fo[0].format(**v), {"en": f"Yes. Download the states you drive through once in Settings (Drivr Pro). That is about {size}. After that the limit appears without mobile data.",
                                              "es": f"Sí. Descarga una vez en Ajustes los estados por los que pasas (Drivr Pro). Son unos {size}. Después el límite aparece sin datos móviles."}[lang])
            pages.append(Page(f"limits-{cid}-{lang}", lang, c["slugs"][lang], f"limits:{cid}", hreflang=c["hreflang"].get(lang, lang),
                              title=t["title"].format(**v), desc=t["desc"].format(**v), h1=t["h1"].format(**v), lead=t["lead"].format(**v),
                              sections=sections, faq=faq, lastmod=lastmod, kind="limits", country=cid, label=t["h1"].format(**v),
                              currency={"us": "USD", "uk": "GBP"}.get(cid, "EUR")))
    return pages


def camera_pages():
    pages, links = [], {}
    for kind, table in (("camera", CAMERA), ("average", AVERAGE)):
        for cid, by_lang in table.items():
            for lang, t in by_lang.items():
                p = Page(f"{kind}-{cid}-{lang}", lang, t["slug"], f"{kind}:{cid}", hreflang=CAMERA_HREFLANG[cid].get(lang, lang),
                         kind=kind, country=cid, upcoming=not config.CAMERAS_LIVE, label=t["h1"],
                         currency={"us": "USD", "uk": "GBP"}.get(cid, "EUR"),
                         **{k: v for k, v in t.items() if k != "slug"})
                pages.append(p)
                if kind == "camera":
                    links[(cid, lang)] = p.path
    # Fill {avg} links in camera pages (average page of same country and language).
    avg = {(p.country, p.lang): p.path for p in pages if p.kind == "average"}
    for p in pages:
        if p.kind == "camera":
            target = avg.get((p.country, p.lang))
            fixed = []
            for h, body in p.sections:
                if "{avg}" in body:
                    if target:
                        body = body.replace("{avg}", target)
                    else:  # no average page in this language: keep the text, drop the link
                        import re
                        body = re.sub(r"<a href=\"\{avg\}\">(.*?)</a>", r"\1", body)
                fixed.append((h, body))
            p.sections = fixed
    return pages, links


HUB = {
    "en": dict(title="Drivr guides: speed limits by country, lean angle, OBD and HUD", h1="Guides",
               lead="Everything Drivr does, explained per feature and per country. The speed limit data covers {n} regions in Europe and the United States, {tiles} map tiles in total, rebuilt every month from OpenStreetMap.",
               table_h="All regions with speed limits", table_intro="Every region you can download for offline speed limits, with its size. Data from {date}.",
               desc="Guides to Drivr for iPhone: offline speed limits in {n} regions, motorcycle lean angle, OBD2, HUD mode and the 0-100 timer."),
    "nl": dict(title="Uitleg over Drivr: limieten per land, hellingshoek, OBD en HUD", h1="Uitleg",
               lead="Alles wat Drivr doet, uitgelegd per functie en per land. De limietgegevens beslaan {n} gebieden in Europa en de Verenigde Staten, samen {tiles} kaarttegels, elke maand opnieuw gemaakt uit OpenStreetMap.",
               table_h="Alle gebieden met limieten", table_intro="Elk gebied dat je kunt downloaden voor offline limieten, met de grootte. Gegevens van {date}.",
               desc="Uitleg over Drivr voor iPhone: offline snelheidslimieten in {n} gebieden, hellingshoek op de motor, OBD, HUD-stand en de 0-100-timer."),
    "de": dict(title="Drivr-Ratgeber: Tempolimits nach Land, Schräglage, OBD2 und HUD", h1="Ratgeber",
               lead="Alles, was Drivr kann, erklärt nach Funktion und nach Land. Die Tempolimit-Daten umfassen {n} Gebiete in Europa und den USA, zusammen {tiles} Kartenkacheln, jeden Monat neu aus OpenStreetMap erstellt.",
               table_h="Alle Gebiete mit Tempolimits", table_intro="Jedes Gebiet, das du für Offline-Tempolimits laden kannst, mit Größe. Datenstand {date}.",
               desc="Ratgeber zu Drivr fürs iPhone: Offline-Tempolimits in {n} Gebieten, Schräglage auf dem Motorrad, OBD2, HUD-Modus und 0-100-Messung."),
    "fr": dict(title="Guides Drivr : limitations par pays, angle d'inclinaison, OBD2 et HUD", h1="Guides",
               lead="Tout ce que fait Drivr, expliqué par fonction et par pays. Les données de limitation couvrent {n} zones en Europe et aux États-Unis, soit {tiles} tuiles de carte, refaites chaque mois à partir d'OpenStreetMap.",
               table_h="Toutes les zones avec limitations", table_intro="Chaque zone téléchargeable pour les limitations hors ligne, avec sa taille. Données du {date}.",
               desc="Guides de Drivr pour iPhone : limitations hors ligne dans {n} zones, angle d'inclinaison à moto, OBD2, mode HUD et chrono 0 à 100."),
    "es": dict(title="Guías de Drivr: límites por país, inclinación en moto, OBD2 y HUD", h1="Guías",
               lead="Todo lo que hace Drivr, explicado por función y por país. Los datos de límites cubren {n} zonas de Europa y Estados Unidos, {tiles} teselas de mapa en total, regeneradas cada mes a partir de OpenStreetMap.",
               table_h="Todas las zonas con límites", table_intro="Cada zona que puedes descargar para tener límites sin conexión, con su tamaño. Datos del {date}.",
               desc="Guías de Drivr para iPhone: límites sin conexión en {n} zonas, ángulo de inclinación en moto, OBD2, modo HUD y cronómetro 0-100."),
    "it": dict(title="Guide Drivr: limiti per paese, angolo di piega, OBD2 e HUD", h1="Guide",
               lead="Tutto quello che fa Drivr, spiegato per funzione e per paese. I dati dei limiti coprono {n} zone in Europa e negli Stati Uniti, {tiles} riquadri di mappa in tutto, rigenerati ogni mese da OpenStreetMap.",
               table_h="Tutte le zone con limiti", table_intro="Ogni zona che puoi scaricare per i limiti offline, con la dimensione. Dati del {date}.",
               desc="Guide di Drivr per iPhone: limiti offline in {n} zone, angolo di piega in moto, OBD2, modalità HUD e cronometro 0-100."),
}


def hub_pages(pages, regions, datum):
    out = []
    n, tiles = len(regions), sum(r["tiles"] for r in regions.values())
    for lang in config.LANGS:
        h, ui = HUB[lang], UI[lang]
        v = dict(n=fmt_int(n, lang), tiles=fmt_int(tiles, lang), date=fmt_date(datum, lang))

        def links(kind):
            items = [p for p in pages if p.lang == lang and p.kind in kind]
            return "<ul class='links'>" + "".join(f"<li><a href='{p.path}'>{esc(p.label)}</a></li>" for p in items) + "</ul>" if items else ""
        sections = [(ui["features"], links({"feature"})), (ui["limits"], links({"limits"}))]
        cams = links({"camera", "average"})
        if cams:
            sections.append((ui["cameras"], cams))
        eu = sorted((r for r in regions.values() if r["group"] != "us"), key=lambda r: region_name(r["id"], lang, r.get("name")))
        us = [r for r in regions.values() if r["group"] == "us"]
        rows = [(region_name(r["id"], lang, r.get("name")), r["tiles"], r["pack"]) for r in eu]
        if us:
            rows.append((region_name("us", lang) + f" ({len(us)})", sum(r["tiles"] for r in us), sum(r["pack"] for r in us)))
        body = "".join(f"<tr><td>{esc(a)}</td><td class='num'>{fmt_int(b, lang)}</td><td class='num'>{fmt_mb(c, lang)}</td></tr>" for a, b, c in rows)
        body += f"<tr class='sum'><td>{ui['total']}</td><td class='num'>{fmt_int(tiles, lang)}</td><td class='num'>{fmt_mb(sum(r['pack'] for r in regions.values()), lang)}</td></tr>"
        table = (f"<p>{h['table_intro'].format(**v)}</p><div class='tbl'><table><thead><tr><th>{ui['region']}</th><th class='num'>{ui['tiles']}</th>"
                 f"<th class='num'>{ui['size']}</th></tr></thead><tbody>{body}</tbody></table></div>")
        sections.append((h["table_h"], table))
        out.append(Page(f"hub-{lang}", lang, "", "hub", title=h["title"] + " | Drivr", desc=h["desc"].format(**v), h1=h["h1"],
                        lead=h["lead"].format(**v), sections=sections, lastmod=max(datum, config.CONTENT_DATE), kind="hub", label=h["h1"]))
    return out


# ------------------------------------------------------------------ rendering
def related(page, pages):
    same = [p for p in pages if p.lang == page.lang and p is not page and p.kind != "hub"]
    pick = [p for p in same if page.country and p.country == page.country]
    if page.kind == "limits":
        pick += [p for p in same if p.kind == "limits" and p not in pick][:3]
    pick += [p for p in same if p.kind == "feature" and p not in pick]
    if page.kind == "feature":
        pick += [p for p in same if p.kind == "limits" and p not in pick][:4]
    return pick[:8]


def jsonld(page, groups):
    app = {
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Drivr HUD",
        "operatingSystem": "iOS", "applicationCategory": "TravelApplication", "inLanguage": page.lang,
        "url": page.url, "downloadUrl": f"https://apps.apple.com/app/id{config.APP_ID}",
        "description": page.desc,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": page.currency},
    }
    blocks = [app]
    if page.faq:
        blocks.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": page.lang,
                       "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in page.faq]})
    blocks.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Drivr", "item": config.SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": UI[page.lang]["guides"], "item": f"{config.SITE}/{page.lang}/"},
    ] + ([{"@type": "ListItem", "position": 3, "name": page.h1, "item": page.url}] if page.kind != "hub" else [])})
    return "\n".join(f"<script type=\"application/ld+json\">{json.dumps(b, ensure_ascii=False)}</script>" for b in blocks)


def alternates(page, groups):
    group = groups[page.group]
    if len(group) < 2:
        return ""
    lines = [f"<link rel=\"alternate\" hreflang=\"{p.hreflang}\" href=\"{p.url}\">" for p in group]
    default = next((p for p in group if p.lang == "en"), group[0])
    lines.append(f"<link rel=\"alternate\" hreflang=\"x-default\" href=\"{default.url}\">")
    return "\n".join(lines)


def render(page, pages, groups):
    ui = UI[page.lang]
    ct = "seo-" + page.key
    cta = (f"<p class='cta-row'><a class='cta' href='{esc(store_url(ct))}'>{ui['download']}</a></p>"
           f"<p class='muted'>{ui['free']}</p>")
    notes = ""
    if page.upcoming:
        notes += f"<p class='note'>{ui['upcoming']}</p>"
    if page.lang not in config.APP_LANGS and ui["app_langs"]:
        notes += f"<p class='note'>{ui['app_langs']}</p>"
    body = "".join(f"<h2>{esc(h)}</h2>{b}" for h, b in page.sections if b)
    faq = ""
    if page.faq:
        faq = f"<h2>{ui['faq']}</h2><div class='card faq'>" + "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in page.faq) + "</div>"
    rel = related(page, pages)
    rel_html = (f"<h2>{ui['related']}</h2><ul class='links'>" + "".join(f"<li><a href='{p.path}'>{esc(p.label)}</a></li>" for p in rel) + "</ul>") if rel else ""
    others = [p for p in groups[page.group] if p is not page]
    langs = (f"<p class='muted'>{ui['other_langs']}: " + " · ".join(f"<a href='{p.path}' hreflang='{p.hreflang}' lang='{p.lang}'>{LANG_NAMES[p.lang]}</a>" for p in others) + "</p>") if others else ""
    crumbs = f"<nav class='crumbs'><a class='mark' href='/'>DRIVR</a><span>/</span><a href='/{page.lang}/'>{ui['guides']}</a></nav>"
    return f"""<!doctype html>
<html lang="{page.lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(page.title)}</title>
<meta name="description" content="{esc(page.desc)}">
<link rel="canonical" href="{page.url}">
{alternates(page, groups)}
<meta name="apple-itunes-app" content="app-id={config.APP_ID}">
<meta name="theme-color" content="#05070A">
<meta property="og:type" content="website"><meta property="og:site_name" content="Drivr">
<meta property="og:title" content="{esc(page.title)}"><meta property="og:description" content="{esc(page.desc)}"><meta property="og:url" content="{page.url}">
<link rel="stylesheet" href="/style.css">
{jsonld(page, groups)}
</head>
<body><main>
{crumbs}
<h1>{esc(page.h1)}</h1>
<p class="lead">{esc(page.lead)}</p>
{notes}{cta}
{body}
{faq}
<div class="card end"><p><strong>Drivr HUD</strong></p>{cta}</div>
{rel_html}
<hr>
{langs}
<p class="muted">{ui['signs']} {ui['osm']}</p>
<p class="muted"><a href="/support/">{ui['support']}</a> · <a href="/privacy/">{ui['privacy']}</a> · © 2026 Drivr</p>
</main></body></html>
"""


def sitemap(pages, groups):
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path in ("/", "/support/", "/privacy/"):
        out.append(f"<url><loc>{config.SITE}{path}</loc><lastmod>{config.CONTENT_DATE}</lastmod></url>")
    for p in pages:
        alts = ""
        group = groups[p.group]
        if len(group) > 1:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{q.hreflang}" href="{q.url}"/>' for q in group)
            d = next((q for q in group if q.lang == "en"), group[0])
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{d.url}"/>'
        out.append(f"<url><loc>{p.url}</loc><lastmod>{p.lastmod}</lastmod>{alts}</url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"


def check_text(path, text):
    for ch in FORBIDDEN:
        if ch in text:
            i = text.index(ch)
            raise SystemExit(f"{path}: forbidden dash {ch!r} near {text[max(0, i - 40):i + 40]!r}")


def build(out, offline):
    manifests = load_manifests(offline)
    regions, datum = regions_from(manifests)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for item in ROOT.iterdir():  # hand-made pages and assets
        if item.name in EXCLUDE or item.resolve() == out.resolve():
            continue
        (shutil.copytree if item.is_dir() else shutil.copy2)(item, out / item.name)

    cams, cam_links = camera_pages()
    pages = feature_pages() + limit_pages(regions, datum, cam_links) + cams
    pages = pages + hub_pages(pages, regions, datum)
    groups = {}
    for p in pages:
        groups.setdefault(p.group, []).append(p)
    for g in groups.values():
        g.sort(key=lambda p: config.LANGS.index(p.lang))

    seen = set()
    for p in pages:
        assert p.path not in seen, f"duplicate path {p.path}"
        seen.add(p.path)
        doc = render(p, pages, groups)
        check_text(p.path, doc)
        dest = out / p.path.strip("/") / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(doc)
    (out / "sitemap.xml").write_text(sitemap(pages, groups))
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {config.SITE}/sitemap.xml\n")
    print(f"built {len(pages)} pages in {out} (data {datum}, {len(regions)} regions)")
    for lang in config.LANGS:
        print(f"  {lang}: {sum(1 for p in pages if p.lang == lang)}")
    return pages


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "_site"))
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--update-cache", action="store_true")
    a = ap.parse_args()
    if a.update_cache:
        CACHE.write_text(json.dumps(load_manifests(False), separators=(",", ":")))
        print(f"cache updated: {CACHE}")
        return
    build(Path(a.out).resolve(), a.offline)


if __name__ == "__main__":
    main()
