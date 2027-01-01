#!/usr/bin/env python3
"""Static site generator for PhotonDispatch (photondispatch.com).

Run:  python3 build.py        (needs Pillow; cairosvg only for the site icons)
Content: content/articles.json   Source images: src-img/   Output: docs/ (GitHub Pages)
See README.md for the daily routine (adding articles, images, 'why it's trending' posts).
"""
import sys, json, os, html, datetime, shutil, re
import topic_hubs

# ---------------------------------------------------------------- config
SITE_URL = "https://photondispatch.com"  # <-- ONLY place to change the domain
NAME = "PhotonDispatch"; LLC = "Joshua Israel Ventures LLC"; EMAIL = ""  # set a real address here when available; while empty the site shows the GitHub issues link instead
FORM_TO = "4497ee41a1200e746e967998473d21da"  # FormSubmit random alias (activated 23 Oct 2026); used ONLY on contact.html
ISSUES = "https://github.com/joshuaofisrael/photondispatch/issues"; BUILD_DATE = "2026-10-29"
CF_BEACON_TOKEN = os.environ.get("CF_BEACON_TOKEN", "eac63f2b5dbc4539a2d95249baab6472")  # Cloudflare Web Analytics token; "" = disabled
GA_ID = "G-RSKRTQEZNW"  # GA4, consent-gated (Consent Mode default denied; assets/consent.js loads gtag after Accept)
# Conservative default: no gtag/ads/beacon fetch until Accept. Cloudflare beacon token kept but gated in consent.js.
LEGAL_HOLD_FLAGS = {}
try:
    with open("_legal_hold/legal_hold_flags.json", encoding="utf-8") as _fh:
        LEGAL_HOLD_FLAGS = json.load(_fh)
except Exception:
    LEGAL_HOLD_FLAGS = {}
LEGAL_HOLD_REPLACE_LIVE = str(os.environ.get("LEGAL_HOLD_REPLACE_LIVE", LEGAL_HOLD_FLAGS.get("LEGAL_HOLD_REPLACE_LIVE", True))).lower() not in ("0", "false", "no")
GA_HEAD = (
    "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
    "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500});"
    f"window.GA_ID='{GA_ID}';window.CF_BEACON_TOKEN='{CF_BEACON_TOKEN}';</script>\n"
    "<script defer src=\"/assets/consent.js?v=3\"></script>\n"
)
INDEXNOW_KEY = "8cb05bd1e79a50594f6726934d66a801"
# ads.txt publisher line only. Do not inject an AdSense script from this prep.
ADS_TXT = ""  # AdSense detached 21 Nov 2026 until the account is approved (see seo-central/site-seo-rules.md). Do not re-add.
DESC = "Independent, answer-first quantum computing and quantum technology news: hardware, algorithms, industry and funding, research and policy."
OUT = "docs"; ASSET_VER = "7"
CLAIM_STATUS_LABEL = {"announced": "Announced", "reported": "Reported", "confirmed": "Confirmed"}
# ----------------------------------------------------------------

TODO_IMAGES = []
CATS = [("hardware","Hardware"),("algorithms","Algorithms"),("industry","Industry & Funding"),("research","Research"),("policy","Policy")]
CATN = dict(CATS)

def now_utc():
    """Clock for publish_at. PHOTON_NOW=ISO-8601 overrides it (tests and dry runs)."""
    raw = os.environ.get("PHOTON_NOW")
    if raw:
        dt = datetime.datetime.fromisoformat(raw.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=datetime.timezone.utc)
        return dt
    return datetime.datetime.now(datetime.timezone.utc)

def is_due(a, now):
    """Articles without publish_at go out immediately. Future publish_at stays off the site."""
    raw = a.get("publish_at")
    if not raw:
        return True
    dt = datetime.datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=datetime.timezone.utc)
    return dt <= now

A = json.load(open("content/articles.json", encoding="utf-8"))
# Legal-hold gate: held articles are never rendered as full stories (approved exact versions pass).
# When LEGAL_HOLD_REPLACE_LIVE is true, already-indexed URLs get a 200 hold page instead of full text.
sys.path.insert(0, "review"); import check_content as _cc
_ok = _cc.approvals(); _keep = []; _hold_pages = []
_already_live = {os.path.splitext(fn)[0] for fn in os.listdir(OUT + "/news") if fn.endswith(".html")} if os.path.isdir(OUT + "/news") else set()
for _a in A:
    _b, _f, _why = _cc.blocked(_a, _ok)
    if _b:
        _cc.queue(_a, _f, "content/articles.json")
        if LEGAL_HOLD_REPLACE_LIVE or _a.get("slug") not in _already_live:
            print(f"  [HOLD_REVIEW {_why}] {_a.get('slug')} hold page only: rules {sorted({x[0] for x in _f})}")
            _hold_pages.append((_a, _f, _why))
        else:
            # Legacy keep-full-text path (opt out via LEGAL_HOLD_REPLACE_LIVE=false). Not an approval.
            print(f"  [HOLD_REVIEW {_why} already live] {_a.get('slug')} kept full text: rules {sorted({x[0] for x in _f})}")
            _keep.append(_a)
    else:
        _keep.append(_a)
_now = now_utc()
A = []
for _a in _keep:
    if is_due(_a, _now):
        A.append(_a)
    else:
        print(f"  [scheduled] {_a.get('slug')} not built until {_a.get('publish_at')}")
def article_sort_key(a):
    raw = (a.get("publish_at") or "").strip() or a.get("date") or ""
    raw = str(raw).replace("Z", "+00:00")
    if "T" not in raw:
        raw = f"{raw}T00:00:00+00:00"
    dt = datetime.datetime.fromisoformat(raw)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=datetime.timezone.utc)
    return dt
A.sort(key=article_sort_key, reverse=True)
PUB = {"@type": "Organization", "name": "PhotonDispatch", "url": SITE_URL + "/", "parentOrganization": {"@type": "Organization", "name": "Joshua Israel Ventures LLC"}, "logo": {"@type": "ImageObject", "url": SITE_URL + "/logo.png", "width": 512, "height": 512}}

def esc(s): return html.escape(s, quote=True)
def fd(d): return datetime.date.fromisoformat(d).strftime("%-d %B %Y")

MARK = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#0a0e14"/><rect x="1.5" y="1.5" width="61" height="61" rx="12.5" fill="none" stroke="#22d3ee" stroke-opacity=".35"/><path d="M20 22a6 6 0 0 1 6-6h12a6 6 0 0 1 6 6v14a6 6 0 0 1-6 6H26a6 6 0 0 1-6-6z" fill="none" stroke="#22d3ee" stroke-width="3"/><rect x="24" y="25" width="16" height="6" rx="3" fill="#a3e635"/><path d="M32 16v-5M26 42v6h12v-6M14 30h6M44 30h6" stroke="#22d3ee" stroke-width="3" stroke-linecap="round"/><circle cx="32" cy="10" r="2.5" fill="#22d3ee"/></svg>'

HERO_SVG = '''<svg class="hero-fx" viewBox="0 0 1200 520" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
<g fill="none" stroke="#22d3ee" stroke-opacity=".55" stroke-width="2" class="flow"><path d="M560 60h180l40 40h160"/><path d="M1200 140h-160l-40 40h-90"/><path d="M620 470h160l50-50h140"/><path d="M1200 400h-120l-40-40h-80"/></g>
<g fill="#22d3ee"><circle class="pulse" cx="740" cy="60" r="5"/><circle class="pulse" cx="1000" cy="180" r="5" style="animation-delay:.6s"/><circle class="pulse" cx="780" cy="470" r="5" style="animation-delay:1.2s"/><circle class="pulse" cx="1040" cy="360" r="5" style="animation-delay:1.8s"/></g></svg>'''

# ---------------------------------------------------------------- images
IMG_DIRS_READY = False
def make_images(name, spec):
    """Create docs/img/<name>.jpg (1200x630, og), <name>-1200.webp, <name>-600.webp from a photo spec or generated art."""
    from PIL import Image
    os.makedirs(OUT + "/img", exist_ok=True)
    if True:
        im = Image.open(spec["src"]).convert("RGB"); W, H = im.size
        l, t, w = spec.get("crop", [0, 0, 1.0])
        cw = int(W * w); ch = int(cw * 630 / 1200); x = int(W * l); y = int(H * t)
        im = im.crop((x, y, x + cw, min(y + ch, H))).resize((1200, 630), Image.LANCZOS)
    im.save(f"{OUT}/img/{name}.jpg", "JPEG", quality=82, optimize=True, progressive=True)
    im.save(f"{OUT}/img/{name}-1200.webp", "WEBP", quality=76, method=6)
    im.resize((600, 315), Image.LANCZOS).save(f"{OUT}/img/{name}-600.webp", "WEBP", quality=74, method=6)

def img_tag(name, alt, eager=False, sizes="(max-width:760px) 100vw, 520px", r=""):
    ld = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{r}img/{name}-1200.webp" srcset="{r}img/{name}-600.webp 600w, {r}img/{name}-1200.webp 1200w" sizes="{sizes}" '
            f'width="1200" height="630" alt="{esc(alt)}" {ld} decoding="async">')


# ---------------------------------------------------------------- inline images
ASSETS_DIR = "/workspace/photon-assets"
def make_inline(slug, n, spec):
    """Convert one inline_images entry. Returns dict(w,h,name) or None when the source file has not been supplied yet."""
    import shutil
    from PIL import Image
    f = spec["file"]
    p = f if os.path.isabs(f) else os.path.join(ASSETS_DIR, f)
    keep = os.path.join("src-img", "inline", os.path.basename(f))
    if os.path.exists(p):
        os.makedirs("src-img/inline", exist_ok=True)
        if os.path.abspath(p) != os.path.abspath(keep): shutil.copyfile(p, keep)
    elif os.path.exists(keep): p = keep
    else:
        print(f"  [inline pending] {slug}-{n}: {f} not found"); return None
    im = Image.open(p).convert("RGB"); W, H = im.size
    name = f"{slug}-{n}"; w = 1200; h = round(H * w / W)
    os.makedirs(OUT + "/img", exist_ok=True)
    im.resize((w, h), Image.LANCZOS).save(f"{OUT}/img/{name}-1200.webp", "WEBP", quality=76, method=6)
    im.resize((600, round(H * 600 / W)), Image.LANCZOS).save(f"{OUT}/img/{name}-600.webp", "WEBP", quality=74, method=6)
    return {"name": name, "w": w, "h": h, "w6": 600, "h6": round(H * 600 / W), "src": p, "srcw": W}

def ai_caption():
    """Visible in-context AI illustration label, linking to the image policy.

    Keep the exact phrase 'AI-generated image' (house rule). Live Cloudflare
    Pages sometimes showed only 'Source' — that label is inadequate.
    """
    return f'<a href="{SITE_URL}/image-policy/">AI-generated image</a>'

def inline_fig(m, spec):
    cap = (esc(spec["caption"]).rstrip(". ") + ". " if spec.get("caption") else "") + ai_caption()
    return (f'<figure class="inl"><img src="../img/{m["name"]}-1200.webp" srcset="../img/{m["name"]}-600.webp 600w, ../img/{m["name"]}-1200.webp 1200w" '
            f'sizes="(max-width:760px) 100vw, 720px" width="{m["w"]}" height="{m["h"]}" alt="{esc(spec["alt"])}" loading="lazy" decoding="async">'
            f'<figcaption>{cap}</figcaption></figure>')

def is_ai(im): return bool(im.get("ai"))
AI_LICENCE = "generated; rights held by the site owner (see terms.html)"
def credit_html(im):
    if is_ai(im): return ai_caption()
    s = f'Photo: {esc(im["credit"])}'
    if im.get("source_url"): s += f' · <a href="{esc(im["source_url"])}" rel="noopener">Source</a>'
    return s + f' · {esc(im["license"])}'

# ---------------------------------------------------------------- page shell
def page(path, title, desc, content, depth=0, ld=None, typ="website", image=None, base=None, extra_head=""):
    r = base if base is not None else "../" * depth
    url = SITE_URL + "/" + path.replace("index.html", "")
    catnav = "".join(f'<a href="{r}category/{c}.html">{t}</a>' for c, t in CATS)
    og = image or {"url": f"{SITE_URL}/img/og-default.jpg", "alt": NAME + ": quantum technology news"}
    extra_ld = ld if isinstance(ld, list) else ([ld] if ld else [])
    lds = [{"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE_URL + "/", "publisher": PUB}] + extra_ld
    # Cloudflare Web Analytics beacon is gated in consent.js (token exposed as window.CF_BEACON_TOKEN).
    robots = "noindex" if path == "404.html" else "index,follow,max-image-preview:large,max-snippet:-1"
    h = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}">
<meta name="robots" content="{robots}"><meta name="theme-color" content="#0a0e14"><meta name="msvalidate.01" content="942EB99DB458637348E2ADBDEBDAA7AE"><meta name="google-site-verification" content="P4U5DMDtTcNZixlIU4W8QNH3SIojQ78iZvTFJBX7cx0">
<meta property="og:type" content="{typ}"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{og['url']}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(og['alt'])}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{og['url']}"><meta name="twitter:image:alt" content="{esc(og['alt'])}">
{extra_head}<link rel="icon" href="{r}favicon.svg" type="image/svg+xml"><link rel="icon" href="{r}favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="{NAME}" href="{r}feed.xml"><link rel="stylesheet" href="{r}assets/style.css?v={ASSET_VER}">
""" + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds) + GA_HEAD + f"""</head><body>
<a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"></div>
<header class="site-h"><div class="w"><a class="logo" href="{r}index.html" aria-label="{NAME} home">{MARK}<span>Photon<b>Dispatch</b></span></a><nav aria-label="Main"><a href="{r}index.html">News</a>{catnav}<a href="{r}about.html">About</a><a href="{r}contact.html">Contact</a><a href="{r}feed.xml">RSS</a></nav></div></header>
<main id="main">{content}</main>
<footer class="site-f"><div class="w"><p><a href="{r}about.html">About</a> · <a href="{r}topics/">Topics</a> · <a href="{r}standards.html">Editorial standards</a> · <a href="{r}corrections.html">Corrections</a> · <a href="{r}contact.html">Contact</a> · <a href="{r}terms.html">Terms</a> · <a href="{r}privacy.html">Privacy</a> · <a href="{r}disclaimer.html">Disclaimer</a> · <a href="{r}image-policy/">Image policy</a> · <a href="{r}copyright.html">Copyright</a> · <a href="{r}disclosure.html">Ad &amp; affiliate disclosure</a> · <a href="{r}feed.xml">RSS</a> · <a href="#" data-consent-open>Cookie settings</a></p>
</div></footer>
<script defer src="{r}assets/app.js?v={ASSET_VER}"></script></body></html>"""
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p) or OUT, exist_ok=True); open(p, "w", encoding="utf-8").write(h)

# ---------------------------------------------------------------- build
shutil.rmtree(OUT + "/img", ignore_errors=True); os.makedirs(OUT + "/news", exist_ok=True); os.makedirs(OUT + "/assets", exist_ok=True)
for f in ("style.css", "app.js", "consent.js"): shutil.copy("assets/" + f, f"{OUT}/assets/{f}")

# site-level images
open(OUT + "/favicon.svg", "w").write(MARK.replace(' aria-hidden="true"', ""))
try:
    import cairosvg
    cairosvg.svg2png(bytestring=MARK.encode(), write_to=OUT + "/favicon-32.png", output_width=32, output_height=32)
    cairosvg.svg2png(bytestring=MARK.encode(), write_to=OUT + "/apple-touch-icon.png", output_width=180, output_height=180)
    cairosvg.svg2png(bytestring=MARK.encode(), write_to=OUT + "/logo.png", output_width=512, output_height=512)
except ImportError:
    print("WARN: cairosvg missing; kept existing icon PNGs")
HERO_SPEC = {"src": "src-img/photon-hero.jpg", "crop": [0, 0.05, 1.0], "ai": True, "alt": "Gold-plated cryogenic quantum computer chandelier in a dim violet-lit lab"}
make_images("og-default", HERO_SPEC)
from PIL import Image as _I
_h = _I.open(HERO_SPEC["src"]).convert("RGB")
_h.resize((1920, 1080), _I.LANCZOS).save(OUT + "/img/hero-1920.webp", "WEBP", quality=70, method=6)
_h.resize((1200, 675), _I.LANCZOS).save(OUT + "/img/hero-1200.webp", "WEBP", quality=74, method=6)
_h.save(OUT + "/img/hero.jpg", "JPEG", quality=76, optimize=True, progressive=True)
if os.path.exists(OUT + "/og.svg"): os.remove(OUT + "/og.svg")

def has_img(a): return bool(a.get("image"))
for a in A:
    if has_img(a): make_images(a["slug"], a["image"])
    a["_og"] = {"url": f"{SITE_URL}/img/{a['slug']}.jpg", "alt": a["image"]["alt"]} if has_img(a) else None

def card(a, feat=False, eager=False):
    im = ""
    if has_img(a):
        sizes = "(max-width:760px) 100vw, 620px" if feat else "(max-width:760px) 100vw, 520px"
        im = (f'<figure class="shot"><div class="im">{img_tag(a["slug"], a["image"]["alt"], eager, sizes)}</div>'
              f'<figcaption>{ai_caption()}</figcaption></figure>')
    tag = '<span class="tag trend">Trending</span> ' if a.get("kind") == "trending" else ""
    return (f'<article class="card reveal{" feat" if feat else ""}">{im}<div class="tx">{tag}<a class="tag" href="category/{a["cat"]}.html">{esc(CATN[a["cat"]])}</a>'
            f'<h3><a href="news/{a["slug"]}.html">{esc(a["title"])}</a></h3><p class="meta"><time datetime="{a["date"]}">{fd(a["date"])}</time></p><p>{esc(a["summary"])}</p></div></article>')

trend = [a for a in A if a.get("kind") == "trending"][:4]
rest = [a for a in A if a not in trend]
sections = ""
sections += '<section class="sec" id="latest"><div class="w"><h2 class="sh">Latest news</h2><div class="grid">' + "".join(card(a, feat=(i == 0), eager=(i == 0)) for i, a in enumerate(rest)) + '</div></div></section>'
if trend: sections += '<section class="sec"><div class="w"><h2 class="sh">Why it\'s trending</h2><div class="grid">' + "".join(card(a) for a in trend) + '</div></div></section>'
cos = ["IBM", "Google Quantum AI", "Quantinuum", "IonQ", "Rigetti", "D-Wave", "PsiQuantum", "Pasqal", "IQM", "Microsoft", "NVIDIA CUDA-Q", "Post-quantum cryptography"]
sections += '<section class="sec"><div class="w"><h2 class="sh">What we cover</h2><ul class="chips">' + "".join(f"<li>{c}</li>" for c in cos) + "</ul></div></section>"
hero = (f'<section class="hero hero-photo"><picture><source type="image/webp" srcset="img/hero-1200.webp 1200w, img/hero-1920.webp 1920w" sizes="100vw">'
        f'<img class="hero-bg" src="img/hero.jpg" width="1920" height="1080" alt="Gold-plated cryogenic quantum computer chandelier in a dim violet-lit lab (AI-generated image)" fetchpriority="high" decoding="async"></picture>'
        f'<div class="hero-shade"></div>{HERO_SVG}<div class="w"><div class="hero-tx"><span class="kicker">Quantum technology · daily</span><h1>Quantum news, <em>answered first.</em></h1><p>{esc(DESC)}</p><p class="byline">By <a rel="author" href="about.html">PhotonDispatch Staff</a></p><a class="btn" href="#latest">Read the latest</a><a class="btn ghost" href="feed.xml">RSS feed</a><p class="cap">{ai_caption()}</p></div></div></section>')
page("index.html", f"{NAME}: Quantum Computing & Quantum Tech News", DESC, hero + sections, 0, extra_head='<link rel="preload" as="image" type="image/webp" href="img/hero-1200.webp" imagesrcset="img/hero-1200.webp 1200w, img/hero-1920.webp 1920w" imagesizes="100vw" fetchpriority="high">')

def crumbs_html(items):
    """items: list of (href or None, label). The last item is the current page."""
    parts = []
    for i, (href, label) in enumerate(items):
        if i:
            parts.append('<span aria-hidden="true">/</span>')
        if href and i != len(items) - 1:
            parts.append(f'<a href="{href}">{esc(label)}</a>')
        else:
            parts.append(f'<span aria-current="page">{esc(label)}</span>')
    return f'<nav class="crumbs" aria-label="Breadcrumb">{"".join(parts)}</nav>'

def crumb_ld(items):
    """items: list of (absolute url, name)."""
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": name, "item": url} for i, (url, name) in enumerate(items)]}

def nextreads_html(picks, heading, link_prefix, img_prefix):
    if len(picks) < 3:
        return ""
    cards = []
    for b in picks[:4]:
        img = img_tag(b["slug"], b["image"]["alt"], False, "(max-width:760px) 100vw, 360px", img_prefix) if has_img(b) else ""
        cards.append(
            f'<article class="ncard"><a class="nmain" href="{link_prefix}{b["slug"]}.html">{img}<span>{esc(b["title"])}</span></a>'
            f'<p class="cap">{ai_caption()}</p></article>')
    return f'<aside class="nextreads"><h2>{esc(heading)}</h2><div class="nextgrid">{"".join(cards)}</div></aside>'

def related_picks(a):
    mine = {s for s, _ in topic_hubs.topics_for(a)}
    scored = []
    for b in A:
        if b["slug"] == a["slug"]:
            continue
        score = 3 * len(mine & {s for s, _ in topic_hubs.topics_for(b)})
        if b["cat"] == a["cat"]:
            score += 2
        if score:
            scored.append((score, article_sort_key(b), b))
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    picks = [b for _, _, b in scored]
    if len(picks) < 4:
        for b in A:
            if b["slug"] != a["slug"] and b["cat"] == a["cat"] and all(p["slug"] != b["slug"] for p in picks):
                picks.append(b)
            if len(picks) >= 4:
                break
    # Explainers in a thin category still point at the sibling explainers named in the compare box.
    if len(picks) < 4 and a["slug"] in COMPARE:
        by = {b["slug"]: b for b in A}
        for href, _label in COMPARE[a["slug"]]:
            slug = href.rsplit("/", 1)[-1].replace(".html", "")
            if slug in by and all(p["slug"] != slug for p in picks):
                picks.append(by[slug])
    # Last resort for a story with almost no category peers: overlap on specific words, not the word "quantum".
    if len(picks) < 3:
        skip = {"quantum", "computing", "computer", "qubits", "qubit", "company", "million", "billion", "research", "technology"}
        words = set(re.findall(r"[a-z0-9]{5,}", (a["title"] + " " + a.get("summary", "")).lower())) - skip
        have = {p["slug"] for p in picks} | {a["slug"]}
        extra = []
        for b in A:
            if b["slug"] in have:
                continue
            overlap = words & set(re.findall(r"[a-z0-9]{5,}", (b["title"] + " " + b["summary"]).lower()))
            if overlap:
                extra.append((len(overlap), article_sort_key(b), b))
        extra.sort(key=lambda x: (x[0], x[1]), reverse=True)
        for _, _, b in extra:
            picks.append(b)
            if len(picks) >= 3:
                break
    return picks[:8]

def split_reads(picks):
    if len(picks) >= 7:
        return picks[:4], picks[4:8]
    return picks[:4], picks[:4]

def compare_html(pairs):
    lis = "".join(f'<li><a href="{href}">{esc(text)}</a></li>' for href, text in pairs)
    return f'<aside class="compare"><h2>Check another</h2><ul>{lis}</ul></aside>'

# Lookup and explainer pages. News stories do not get this box.
COMPARE = {
 "what-is-a-logical-qubit": [
  ("quantum-error-correction-basics.html", "Quantum error correction: syndromes, thresholds and overhead"),
  ("../topics/google-quantum-ai.html", "What Google has published about Willow"),
  ("quantinuum-helios-99-9995-logical-fidelity-color-code.html", "Quantinuum's Helios logical-fidelity claim"),
 ],
 "quantum-error-correction-basics": [
  ("what-is-a-logical-qubit.html", "What a logical qubit is"),
  ("../topics/google-quantum-ai.html", "Willow, the chip in Google's below-threshold post"),
  ("google-magic-state-cultivation-willow-science.html", "Google's magic-state cultivation report"),
 ],
 "ml-kem-ml-dsa-slh-dsa-what-they-do": [
  ("nist-ir-8547-public-key-2030-2035.html", "NIST's 2030 and 2035 transition dates"),
  ("what-is-hqc-nist-backup-kem.html", "HQC, NIST's backup key-encapsulation method"),
  ("what-is-fn-dsa-fips-206.html", "FN-DSA and the status of FIPS 206"),
 ],
 "nist-ir-8547-public-key-2030-2035": [
  ("ml-kem-ml-dsa-slh-dsa-what-they-do.html", "What ML-KEM, ML-DSA and SLH-DSA each do"),
  ("what-is-hqc-nist-backup-kem.html", "What HQC is"),
  ("what-is-fn-dsa-fips-206.html", "Where FN-DSA stands"),
  ("harvest-now-decrypt-later-explained.html", "Harvest now, decrypt later"),
 ],
 "what-is-hqc-nist-backup-kem": [
  ("ml-kem-ml-dsa-slh-dsa-what-they-do.html", "ML-KEM, the primary key-encapsulation standard"),
  ("nist-ir-8547-public-key-2030-2035.html", "The 2030 and 2035 transition dates"),
  ("what-is-fn-dsa-fips-206.html", "FN-DSA, the other unfinished standard"),
 ],
 "what-is-fn-dsa-fips-206": [
  ("ml-kem-ml-dsa-slh-dsa-what-they-do.html", "The three standards NIST already finished"),
  ("what-is-hqc-nist-backup-kem.html", "HQC, the backup key-encapsulation method"),
  ("nist-ir-8547-public-key-2030-2035.html", "When the old public-key algorithms are disallowed"),
 ],
 "harvest-now-decrypt-later-explained": [
  ("nist-ir-8547-public-key-2030-2035.html", "NIST's 2030 and 2035 dates"),
  ("why-pqc-matters-for-tls.html", "Why this shows up in TLS"),
  ("ml-kem-ml-dsa-slh-dsa-what-they-do.html", "The standards meant to replace the vulnerable ones"),
 ],
 "why-pqc-matters-for-tls": [
  ("harvest-now-decrypt-later-explained.html", "Harvest now, decrypt later"),
  ("nist-ir-8547-public-key-2030-2035.html", "The federal transition dates"),
  ("ml-kem-ml-dsa-slh-dsa-what-they-do.html", "Which standard does which job"),
 ],
 "what-is-shors-algorithm": [
  ("nist-ir-8547-public-key-2030-2035.html", "How NIST timed the move off public-key encryption"),
  ("harvest-now-decrypt-later-explained.html", "Why encrypted data is already being kept"),
  ("ml-kem-ml-dsa-slh-dsa-what-they-do.html", "The post-quantum standards"),
 ],
}

# Background explainers. Patterns are applied to the title and summary only, so a passing
# mention inside a long story does not pull in an unrelated guide.
_BG = [
 ("what-is-a-logical-qubit", "What a logical qubit is", [r"logical qubit", r"surface code", r"fault.toleran", r"magic state", r"color code"]),
 ("quantum-error-correction-basics", "Quantum error correction: syndromes, thresholds and overhead", [r"error.correct", r"decoder", r"syndrome", r"fault.toleran", r"logical qubit", r"surface code"]),
 ("ml-kem-ml-dsa-slh-dsa-what-they-do", "What ML-KEM, ML-DSA and SLH-DSA each do", [r"ml-kem", r"ml-dsa", r"slh-dsa", r"fips 203", r"fips 204", r"fips 205", r"post-quantum", r"\bpqc\b"]),
 ("nist-ir-8547-public-key-2030-2035", "NIST's 2030 and 2035 transition dates", [r"post-quantum", r"\bpqc\b", r"ml-kem", r"public-key", r"\b2035\b"]),
 ("harvest-now-decrypt-later-explained", "Harvest now, decrypt later", [r"harvest", r"decrypt later", r"post-quantum", r"\bpqc\b"]),
 ("what-is-shors-algorithm", "What Shor's algorithm does, and what it does not", [r"\bshor", r"\brsa\b", r"\bfactor(?:ing|ization)\b"]),
 ("what-is-hqc-nist-backup-kem", "What HQC is, the backup to ML-KEM", [r"\bhqc\b", r"ml-kem", r"key.encaps"]),
 ("what-is-fn-dsa-fips-206", "Where FN-DSA and FIPS 206 stand", [r"fn-dsa", r"fips 206", r"falcon"]),
 ("why-pqc-matters-for-tls", "Why post-quantum key establishment shows up in TLS", [r"\btls\b", r"ml-kem", r"hybrid key"]),
]
_BG_RX = [(slug, label, [re.compile(p) for p in pats]) for slug, label, pats in _BG]
_NAME_TOKENS = ("ionq", "quantinuum", "iqm", "rigetti", "psiquantum", "infleqtion", "pasqal", "d-wave", "alice & bob", "ibm", "google", "xanadu", "atom computing", "q-ctrl")

def _lead(a):
    return (a["title"] + " " + a.get("summary", "")).lower()

def bg_matches(a, lead_only=False):
    """Title and summary count double. A single passing mention in the body does not.
    lead_only is for 'what happened next': the later story's headline has to be about the subject."""
    lead = _lead(a)
    body = "" if lead_only else re.sub(r"<[^>]+>", " ", " ".join(a.get("body", []))).lower()
    scored = []
    for slug, label, rxs in _BG_RX:
        if slug == a["slug"]:
            continue
        n = 0
        for rx in rxs:
            if rx.search(lead):
                n += 2
            elif body and rx.search(body):
                n += 1
        if n >= 2:
            scored.append((n, slug, label))
    scored.sort(key=lambda x: (-x[0], x[1]))
    return scored

def _tokens(a):
    blob = _lead(a)
    return {tok for tok in _NAME_TOKENS if tok in blob}

def follow_block(a):
    """News follow-up and background. Every story gets both, with links that share a subject."""
    key = article_sort_key(a)
    # trapped-ions and photonic hubs also match whole companies, so they are too wide to mean "this story continued".
    wide_topics = {"trapped-ions", "photonic"}
    mine_topics = topic_hubs.topics_for(a)
    mine_topic_ids = {s for s, _ in mine_topics}
    mine_bg = {slug for _, slug, _ in bg_matches(a)}
    mine_tok = _tokens(a)
    newer = []
    for b in A:
        if b["slug"] == a["slug"] or article_sort_key(b) <= key:
            continue
        share = (mine_topic_ids & {s for s, _ in topic_hubs.topics_for(b)}) - wide_topics
        # The later story has to be about the subject in its headline, not a passing mention.
        share = share or (mine_bg & {slug for _, slug, _ in bg_matches(b, lead_only=True)})
        share = share or (mine_tok & _tokens(b))
        if share:
            newer.append(b)
        if len(newer) >= 3:
            break
    used = set()
    def take(href):
        if not href or href in used:
            return False
        used.add(href)
        return True
    next_lis = []
    for b in newer:
        href = f"{b['slug']}.html"
        if take(href):
            next_lis.append(f'<li><a href="{href}">{esc(b["title"])}</a></li>')
    if next_lis:
        nxt = f"<ul>{''.join(next_lis)}</ul>"
    elif mine_topics:
        slug, name = mine_topics[0]
        href = f"../topics/{slug}.html"
        take(href)
        nxt = f'<p>No later story on this subject is filed yet. New {esc(name)} stories are collected on <a href="{href}">{esc(name)}</a>.</p>'
    else:
        href = f"../category/{a['cat']}.html"
        take(href)
        nxt = f'<p>No later story on this subject is filed yet. New {esc(CATN[a["cat"]])} stories are on the <a href="{href}">{esc(CATN[a["cat"]])}</a> desk.</p>'
    bg = []
    for slug, name in mine_topics:
        href = f"../topics/{slug}.html"
        if take(href):
            bg.append(f'<li><a href="{href}">{esc(name)}</a></li>')
    for _, slug, label in bg_matches(a)[:3]:
        href = f"{slug}.html"
        if take(href):
            bg.append(f'<li><a href="{href}">{esc(label)}</a></li>')
    if len(bg) < 2:
        skip = {"quantum", "computing", "computer", "qubits", "qubit", "company", "million", "billion", "research", "technology", "system", "systems", "announced", "according"}
        words = set(re.findall(r"[a-z0-9]{5,}", _lead(a))) - skip
        best = None
        for b in A:
            if b["slug"] == a["slug"] or b["cat"] != a["cat"] or article_sort_key(b) >= key:
                continue
            href = f"{b['slug']}.html"
            if href in used:
                continue
            ov = words & (set(re.findall(r"[a-z0-9]{5,}", _lead(b))) - skip)
            if len(ov) >= 2 and (best is None or len(ov) > best[0]):
                best = (len(ov), b)
        if best:
            b = best[1]
            href = f"{b['slug']}.html"
            if take(href):
                bg.append(f'<li><a href="{href}">{esc(b["title"])}</a></li>')
    if not bg:
        href = "../topics/"
        if take(href):
            bg.append('<li><a href="../topics/">Quantum topics</a></li>')
    return f'<aside class="followup"><h2>What happened next</h2>{nxt}<h2>Background</h2><ul>{"".join(bg)}</ul></aside>'

def wrap_block(i, p, extra):
    if p.startswith("<h2>") or p.startswith("<ul") or p.startswith("<ol") or p.startswith("<aside"):
        return p + extra
    cls = " class=lede" if i == 0 else ""
    return f"<p{cls}>{p}</p>" + extra

for a in A:
    u = f"{SITE_URL}/news/{a['slug']}.html"
    upd = a.get("updated", a["date"])
    ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": a["title"], "description": a["summary"], "datePublished": a["date"], "dateModified": upd,
          "mainEntityOfPage": u, "isAccessibleForFree": True, "inLanguage": "en", "author": {"@type": "Organization", "name": NAME + " Staff", "url": SITE_URL + "/about.html"}, "publisher": PUB, "isBasedOn": [s["url"] for s in a["sources"]]}
    ld["image"] = [{"@type": "ImageObject", "url": a["_og"]["url"], "width": 1200, "height": 630}] if a["_og"] else [SITE_URL + "/img/og-default.jpg"]
    crumbs = crumbs_html([("../index.html", "Home"), (f"../category/{a['cat']}.html", CATN[a["cat"]]), (None, a["title"])])
    bld = crumb_ld([(SITE_URL + "/", "Home"), (f"{SITE_URL}/category/{a['cat']}.html", CATN[a["cat"]]), (u, a["title"])])
    fig = ""
    if has_img(a):
        fig = f'<div class="a-hero"><figure>{img_tag(a["slug"], a["image"]["alt"], True, "(max-width:980px) 100vw, 980px", "../")}<figcaption>{credit_html(a["image"])}</figcaption></figure></div>'
    ins = {}
    a["_inl"] = []
    for n, sp in enumerate(a.get("inline_images", []), 1):
        m = make_inline(a["slug"], n, sp)
        if m: ins.setdefault(int(sp["insert_after_paragraph"]), []).append(inline_fig(m, sp)); a["_inl"].append((m, sp))
    if isinstance(ld.get("image"), list):
        ld["image"] += [{"@type": "ImageObject", "url": f"{SITE_URL}/img/{m['name']}-1200.webp", "width": m["w"], "height": m["h"], "caption": sp.get("caption") or sp["alt"]} for m, sp in a["_inl"]]
    chunks = [wrap_block(i, p, "".join(ins.get(i + 1, []))) for i, p in enumerate(a["body"])]
    if a["slug"] in COMPARE and chunks:
        chunks[0] += compare_html(COMPARE[a["slug"]])
    mid, end = split_reads(related_picks(a))
    mid_html = nextreads_html(mid, "Related reading", "", "../")
    end_html = nextreads_html(end, "Read next", "", "../")
    if chunks and mid_html:
        at = 0 if len(chunks) < 3 else min(len(chunks) - 1, max(1, len(chunks) // 2))
        chunks[at] += mid_html
    body = "".join(chunks)
    ana = "".join(f'<aside class="note analysis"><h2>Analysis</h2><p>{p}</p></aside>' for p in a.get("analysis", []))
    dis = f'<aside class="note"><strong>Note:</strong> {a["disclaimer"]}</aside>' if a.get("disclaimer") else ""
    why = ""
    if a.get("kind") == "trending" and a.get("why"):
        why = '<aside class="why"><h2>Why it\'s trending</h2><ul>' + "".join(f"<li>{w}</li>" for w in a["why"]) + "</ul></aside>"
    src = "".join(f'<li><a href="{esc(s["url"])}" rel="noopener">{esc(s["title"])}</a></li>' for s in a["sources"])
    tag = '<span class="tag trend">Trending</span> ' if a.get("kind") == "trending" else ""
    st = CLAIM_STATUS_LABEL.get(str(a.get("claim_status", "")).lower())
    st_html = (
        f'<p class="meta claim-status" style="font-size:.9rem"><strong>Status:</strong> {st} '
        f'(as labelled from cited sources; not an independent laboratory confirmation unless sources show that). '
        f'See <a href="../standards.html">editorial standards</a>.</p>'
        if st else ""
    )
    c = f'{crumbs}{fig}<article class="prose art"><p style="margin:24px 0 0">{tag}<a class="tag" href="../category/{a["cat"]}.html">{esc(CATN[a["cat"]])}</a></p><h1>{esc(a["title"])}</h1><p class="byline">By <a rel="author" href="../about.html">{NAME} Staff</a></p><p class="meta" style="font-size:.9rem">Published <time datetime="{a["date"]}">{fd(a["date"])}</time> · Last updated <time datetime="{upd}">{fd(upd)}</time></p>{st_html}{body}{ana}{why}{dis}{follow_block(a)}{end_html}<div class="src"><h2>Sources</h2><p class="meta">Every factual claim above comes from these sources. See our <a href="../standards.html">editorial standards</a> and <a href="../corrections.html">corrections policy</a>.</p><ul>{src}</ul></div><p><a href="../index.html">← All news</a></p></article>'
    desc = a["summary"] if len(a["summary"]) <= 155 else a["summary"][:152].rsplit(" ", 1)[0] + "..."
    page(f"news/{a['slug']}.html", f"{a['title']} | {NAME}", desc, c, 1, [ld, bld], "article", a["_og"])

# Hold pages: keep indexed URLs alive with withheld content (not 404).
for _a, _f, _why in _hold_pages:
    slug = _a["slug"]
    rules = sorted({x[0] for x in _f})
    hold_body = f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{esc(_a["title"])}</span></nav>
<div class="prose page"><h1>{esc(_a["title"])}</h1>
<p class="meta"><strong>Legal hold.</strong> Full article text is temporarily withheld pending review ({esc(_why)}; rules {esc(", ".join(map(str, rules)))}).</p>
<p>A reversible copy of the prior article JSON is kept under <code>_legal_hold/</code> in the site repository. This URL remains available so indexed links do not 404.</p>
<p>Primary sources previously cited:</p>
<ul>{"".join(f'<li><a href="{esc(s.get("url",""))}" rel="noopener">{esc(s.get("title") or s.get("url",""))}</a></li>' for s in _a.get("sources", [])) or "<li>None recorded.</li>"}</ul>
<p><a href="../index.html">← All news</a> · <a href="../contact.html">Contact</a> · <a href="../corrections.html">Corrections</a></p>
</div>'''
    page(f"news/{slug}.html", f"{_a['title']} | {NAME}", "Article temporarily withheld pending legal review.", hold_body, 1, None, "article", None)
    print(f"  [hold page] news/{slug}.html")

for c, t in CATS:
    items = [a for a in A if a["cat"] == c]
    g = "".join(card(a).replace('href="news/', 'href="../news/').replace('href="category/', 'href="../category/').replace('src="img/', 'src="../img/').replace('img/', '../img/').replace('../../img/', '../img/') for a in items) or "<p>No stories in this section yet.</p>"
    cat_url = f"{SITE_URL}/category/{c}.html"
    cat_ld = crumb_ld([(SITE_URL + "/", "Home"), (cat_url, t)])
    cat_top = crumbs_html([("../index.html", "Home"), (None, t)]) + f'<p class="byline">By <a rel="author" href="../about.html">{NAME} Staff</a></p>'
    page(f"category/{c}.html", f"{t} | Quantum News | {NAME}", f"Latest quantum {t.lower()} news from {NAME}.", f'<section class="sec"><div class="w">{cat_top}<h1 class="sh">{t}</h1><div class="grid">{g}</div></div></section>', 1, cat_ld)
import topic_hubs
TOPIC_PAGES = topic_hubs.build(A, page, card, esc, SITE_URL, {"crumbs": crumbs_html, "crumb_ld": crumb_ld, "nextreads": nextreads_html, "compare": compare_html})
L = f"<strong>{LLC}</strong>"
CORRECTIONS = [
    ("2027-01-01", "fca-quantum-experimentation-group-financial-crime", "Changed registration language from \"closes 31 December 2026\" to past tense after that deadline; full article text placed on legal hold pending HIGH review."),
    ("2027-01-01", "ibm-quantum-job-sharing-patent", "Patent story placed on legal hold: secondary The Quantum Insider / Patentlyze sourcing without a USPTO or PatentsView primary link."),
]
CLOG = "<p>No corrections yet.</p>" if not CORRECTIONS else "<ul>" + "".join(f'<li><time datetime="{d}">{fd(d)}</time> · <a href="news/{sl}.html">{sl.replace("-", " ")}</a>: {esc(t)}</li>' for d, sl, t in CORRECTIONS) + "</ul>"
CONTACT = (f'<p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>' if EMAIL else '') + f'<p>Open an issue on our public tracker: <a href="{ISSUES}" rel="noopener">{ISSUES}</a></p>'
analytics = (
    "With your consent, we may use Cloudflare Web Analytics (token kept in site config) to measure page views; that script is not loaded until you Accept cookies. "
    if CF_BEACON_TOKEN else ""
)
FORM = f'''<h2>Send us a message</h2><div id="thanks" class="note" role="status" tabindex="-1" hidden><h2>Thank you</h2><p>Your message has been sent. We will reply if a response is needed.</p></div><form id="cf" class="cf" method="POST" action="https://formsubmit.co/{FORM_TO}" data-ajax="https://formsubmit.co/ajax/{FORM_TO}"><p><label for="cf-name">Name</label><input id="cf-name" name="name" type="text" autocomplete="name" required maxlength="120"></p><p><label for="cf-email">Email</label><input id="cf-email" name="email" type="email" autocomplete="email" required maxlength="200"></p><p><label for="cf-msg">Message</label><textarea id="cf-msg" name="message" rows="6" required maxlength="4000"></textarea></p><input type="text" name="_honeypot" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0"><input type="hidden" name="_subject" value="PhotonDispatch contact"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="_template" value="table"><input type="hidden" name="_next" value="{SITE_URL}/contact.html?sent=1#thanks"><p><button type="submit" class="btn">Send message</button></p><p id="cf-err" role="alert" hidden>Sorry, the message could not be sent. Please try again, or use the GitHub link below.</p><p class="fine">Messages are emailed to the site owner only so we can respond. They are not shared or sold. See our <a href="privacy.html">privacy policy</a>.</p></form>'''
legal = {
"about.html": ("About", f"<h1>About {NAME}</h1><p>{NAME} is an independent publication covering quantum computing and quantum technology: hardware, algorithms, industry and funding, research and policy. Our brand line: <strong>quantum news, answered first.</strong> Every story is written originally, leads with the answer, and links to the sources its facts come from. We do not invent facts or quotes. See our <a href=\"standards.html\">editorial standards</a>, <a href=\"corrections.html\">corrections policy</a> and <a href=\"contact.html\">contact page</a>.</p><h2>Who writes this</h2><p>Stories carry the byline {NAME} Staff. That is this site's editorial desk, not a named outside expert and not a personal biography. We do not publish staff credentials.</p><h2>Images</h2><p>All images on {NAME} are AI-generated, photorealistic scenes created for illustration. Each one is labelled <a href=\"image-policy/\">AI-generated image</a>, and that label links to our image policy. They are generic and do not depict real people or real news events.</p>"),
"contact.html": ("Contact", f"<h1>Contact</h1>{FORM}<h2>Alternative: public issue tracker</h2>{CONTACT}<p>For corrections, please include the article link, the sentence in question, and a source that supports the fix. Please do not post private personal information in a public issue. See our <a href=\"corrections.html\">corrections policy</a>.</p>"),
"corrections.html": ("Corrections Policy", f"<h1>Corrections Policy</h1><p>We aim to be accurate. If we get something wrong, we fix it and say so.</p><h2>How we correct</h2><ul><li>Factual errors are corrected in the article as soon as they are verified, and the article's <strong>Last updated</strong> date changes.</li><li>Significant corrections are logged below with the date and what changed.</li><li>If a claim cannot be verified against a cited source, we soften it or remove it.</li><li>We will review and, where justified, remove or amend content about a named person or company on request, once the concern is identified and the sources checked.</li></ul><h2>How to report an error</h2>{CONTACT}<h2>Corrections log</h2>{CLOG}"),
"standards.html": ("Editorial Standards", f"<h1>Editorial Standards: Sources and Ethics</h1><h2>Sourcing</h2><ul><li>Every factual claim must trace to a named, linkable source (company announcement, regulator or government release, filing, or reputable news outlet) listed at the bottom of the article.</li><li>We prefer primary sources and say when a claim is only a company's own statement (\"according to the company\").</li><li>We do not publish unsourced numbers, dates, or quotes. If we cannot verify something, we leave it out.</li><li>Patent facts must cite a USPTO, PatentsView or other primary patent-record URL we accessed; secondary aggregator write-ups alone are not enough.</li></ul><h2>Original writing</h2><ul><li>Articles are written in our own words. We use only brief, attributed quotations.</li></ul><h2>Fairness</h2><ul><li>We do not state or imply wrongdoing by any person or company unless an authoritative source reports it, and then we attribute it.</li><li>We do not speculate about individuals.</li></ul><h2>Opinion and analysis</h2><ul><li>Analysis and opinion are clearly labelled as such and kept separate from reported facts.</li></ul><h2>Announced, reported and confirmed</h2><ul><li><strong>Announced</strong> means a primary actor (company, lab, regulator or agency) said it in a source we cite, with a timestamped link.</li><li><strong>Reported</strong> means a secondary outlet described it and we have not verified a primary record for every material claim.</li><li><strong>Confirmed</strong> is reserved for independent corroboration we cite (for example a second primary source or peer-reviewed confirmation). We do not use \"confirmed\" for a single company claim.</li><li>Articles show a Status line with one of these labels. Labels are editorial, not a guarantee of truth.</li></ul><h2>Company announcements vs. verified claims</h2><ul><li>Statements, figures and timelines that come from a company's own announcement are attributed to that company, and we say when they have not been independently verified.</li><li>We describe something as confirmed only where an independent source we cite supports it.</li><li>Targets, forecasts and roadmaps stated by companies are reported as their targets, not as outcomes. We do not promise or imply any result for readers, customers or investors.</li></ul><h2>Images</h2><ul><li>Images are AI-generated photorealistic scenes. Each is labelled <a href=\"image-policy/\">AI-generated image</a>, and that label links to the image policy. They do not depict real identifiable people or real news events. Do not replace that label with a generic \"Source\" credit.</li></ul><h2>Not advice</h2><ul><li>Nothing on the site is investment, legal, medical or other professional advice. Articles about funding or listed companies are reports of announcements, not recommendations.</li></ul><h2>Updates</h2><ul><li>Each article shows its published and last-updated dates. See the <a href=\"corrections.html\">corrections policy</a>.</li></ul><p>Independence: {NAME} is not affiliated with the companies it covers unless stated. Ownership details are in our <a href=\"terms.html\">Terms of Use</a>.</p><p><em>Last updated: 1 January 2027.</em></p>"),
"terms.html": ("Terms of Use", f"<h1>Terms of Use</h1><p>These Terms govern your use of {NAME}, owned and operated by {L} (\"we\"). By using the site you agree to them.</p><h2>Content</h2><p>All original content is © 2026 {LLC}. You may share links and brief quotations with attribution. Third-party trademarks belong to their owners and are used for identification only.</p><h2>No warranty</h2><p>The site is provided \"as is\" without warranties of any kind. To the fullest extent permitted by law, {LLC} is not liable for any damages arising from your use of the site.</p><h2>Governing law</h2><p>These Terms are governed by the laws of the State of Florida, USA, and any dispute shall be resolved in the state or federal courts located in Florida.</p><h2>Changes</h2><p>We may update these Terms; continued use means acceptance.</p>"),
"privacy.html": ("Privacy Policy", f"<h1>Privacy Policy</h1><p><em>Last updated: 1 January 2027</em></p><p>This policy explains how {L}, operator of {NAME}, handles information.</p><h2>What we collect</h2><p>{analytics}Our hosting provider (GitHub Pages) may log standard technical data (such as IP address and browser type) for security and operations. If you contact us through the contact form, your name, email address and message are sent by email to the site owner via the FormSubmit.co form service, and we keep them only to respond.</p><h2>Cookies and analytics</h2><p>With your consent, we use <strong>Google Analytics 4</strong> (a service of Google LLC) to understand how readers use the site. It collects information such as pages viewed, time on page, referring site, approximate location (country/city, derived from IP address), device, browser and operating system. Google Analytics 4 does not log or store full IP addresses. It sets first-party cookies named <code>_ga</code> and <code>_ga_&lt;container-id&gt;</code>, which last up to 2 years, to distinguish visitors and sessions. When Analytics runs, we configure <code>page_location</code> to the page path only (no query string or fragment), so personal fields in URLs are not sent as the page location.</p><p><strong>Consent and opt-out:</strong> Nonessential analytics scripts (Google tag / gtag and the Cloudflare Web Analytics beacon, when configured) are not fetched and set no analytics cookies unless you click &ldquo;Accept&rdquo; in our cookie banner. Consent Mode defaults keep <code>ad_storage</code>, <code>ad_user_data</code>, <code>ad_personalization</code> and <code>analytics_storage</code> denied until Accept. Accept and Reject controls are equally available. Your choice is stored in your browser&rsquo;s local storage. You can change it at any time via the &ldquo;Cookie settings&rdquo; link in the site footer; Reject or withdraw removes Google Analytics cookies set by this site. If your browser sends Global Privacy Control (<code>navigator.globalPrivacyControl</code>), we treat that as Reject. Serving of the HTTP <code>Sec-GPC</code> request header cannot be read by this static site alone; edge enforcement of that header remains unresolved. You can also install the <a href=\"https://tools.google.com/dlpage/gaoptout\" rel=\"noopener\">Google Analytics opt-out browser add-on</a>. For how Google uses this data, see <a href=\"https://policies.google.com/privacy\" rel=\"noopener\">Google&rsquo;s Privacy Policy</a> and <a href=\"https://policies.google.com/technologies/partner-sites\" rel=\"noopener\">How Google uses information from sites that use its services</a>.</p><h2>Advertising</h2><p>We do not currently load Google AdSense or other advertising tags on {NAME} (<code>ads.txt</code> is empty). If advertising is enabled later, this policy and the <a href=\"disclosure.html\">ad disclosure</a> will be updated first. Personalized ads in the EEA/UK/Switzerland would require a Google-certified CMP; none is configured today.</p><h2>Sharing</h2><p>We do not sell personal information.</p><h2>Your rights</h2><p>You may request access to or deletion of information you sent us through our <a href=\"contact.html\">contact page</a>.</p><h2>Governing law</h2><p>This policy is governed by the laws of the State of Florida, USA.</p>"),
"image-policy.html": ("Image Policy", f"<h1>Image Policy</h1><p>Images on {NAME} are AI-generated, photorealistic illustrations unless credited otherwise. They are not photographs and do not show real people, products or the actual events described.</p><p>Each AI-generated illustration is labelled in context with the visible words <a href=\"image-policy/\">AI-generated image</a> (not a generic \"Source\" link alone), and that label links to this page. Where we use a licensed or Creative Commons photograph instead, it is credited under the image with the photographer, the licence and a link to the original.</p><p><em>Last updated: 1 January 2027.</em></p>"),
"disclaimer.html": ("Disclaimer", f"<h1>Disclaimer</h1><p>Content on {NAME} is for general information only and is not investment, legal or professional advice. We work to verify facts against cited sources but cannot guarantee completeness, accuracy or timeliness, and we accept no liability for any loss or damage arising from reliance on the content, to the fullest extent permitted by law. Reports of funding, earnings or company plans are summaries of announcements, not recommendations to buy, sell or hold any security. Images are AI-generated illustrations and not photographs of real events. {NAME} is not affiliated with any company it covers unless stated. Company names, product names and logos are trademarks of their owners. {NAME} is owned and operated by {L}, and this disclaimer is governed by the laws of the State of Florida, USA.</p>"),
"copyright.html": ("Copyright and DMCA Policy", f"<h1>Copyright and DMCA Policy</h1><p>All original articles, text and AI-generated images on {NAME} are owned by {L} unless otherwise noted. You may link to our articles and quote brief excerpts with attribution and a link back. Republishing full articles or images requires written permission.</p><h2>Reporting infringement (DMCA)</h2><p>If you believe material on {NAME} infringes your copyright, send a notice through our <a href=\"contact.html\">contact form</a> that includes: (1) your physical or electronic signature; (2) identification of the copyrighted work; (3) the URL of the material you claim is infringing; (4) your contact information; (5) a statement that you have a good-faith belief the use is not authorized by the copyright owner, its agent or the law; and (6) a statement, under penalty of perjury, that the information is accurate and that you are the owner or authorized to act on the owner's behalf. We will review valid notices promptly and remove or disable access to infringing material where appropriate.</p><h2>Counter-notice</h2><p>If your material was removed and you believe this was a mistake, you may send a counter-notice through the same form with the details required by 17 U.S.C. § 512(g).</p><h2>Trademarks</h2><p>Company and product names mentioned on the site are trademarks of their respective owners and are used for identification only.</p><h2>Governing law</h2><p>This policy is governed by the laws of the State of Florida, USA.</p>"),
"disclosure.html": ("Advertising and Affiliate Disclosure", f"<h1>Advertising and Affiliate Disclosure</h1><p>{NAME} is owned and operated by {L}. We currently do not display advertising and do not participate in affiliate programs. No company pays us to cover it, and coverage is never for sale.</p><p>If we add advertising, sponsored content or affiliate links in future, they will be clearly labelled, this page will be updated, and our editorial decisions will remain independent of any commercial relationship. Where we receive compensation, such as a commission when you buy through a link, we will say so near the link, in line with the U.S. Federal Trade Commission's Endorsement Guides.</p><h2>Governing law</h2><p>This disclosure is governed by the laws of the State of Florida, USA.</p>"),
}
CR = "<p>© 2026 Joshua Israel Ventures LLC. All rights reserved. PhotonDispatch is a trade name of Joshua Israel Ventures LLC, a Florida limited liability company.</p>"
LEGAL = ("terms.html", "privacy.html", "disclaimer.html", "copyright.html", "disclosure.html")
for f in LEGAL: legal[f] = (legal[f][0], legal[f][1] + CR)
for f, (t, c) in legal.items(): page(f, f"{t} | {NAME}", (f"{t} for {NAME}, operated by {LLC}." if f in LEGAL else f"{t} for {NAME}."), f'<div class="prose page">{c}</div>', 0)
page("404.html", f"Page not found | {NAME}", "Page not found.", f'<div class="prose page"><h1>Page not found</h1><p>That page does not exist. <a href="{SITE_URL}/index.html">Go to the latest news</a>.</p></div>', 0, base=SITE_URL + "/")

# sitemap (with image extension), robots, llms, feed, indexnow key

# Image policy (Joshua 9 Nov 2026): /image-policy/ with Source captions
_img_pol = """<h1>Image policy</h1><p>Most images on PhotonDispatch are AI-generated illustrations. They do not show real events, real photographs or real people as they actually appeared, and they are not photos of the events we report. Each one is labelled in context with the visible words <a href="/image-policy/">AI-generated image</a> (not a generic \"Source\" credit alone), and that label links to this page.</p><p>Some articles use Creative Commons photographs. These are credited under the image with the photographer, the licence and a link to the original.</p><p><em>Last updated: 1 January 2027.</em></p>"""
page("image-policy/index.html", f"Image policy | {NAME}", f"Image policy for {NAME}: how AI-generated and Creative Commons images are labelled.", f'<div class="prose page">{_img_pol}</div>', 1)

urls = [("", max(a.get("updated", a["date"]) for a in A), None)] + [(f"news/{a['slug']}.html", a.get("updated", a["date"]), a["_og"]) for a in A] + [(f"category/{c}.html", BUILD_DATE, None) for c, _ in CATS] + [(f, BUILD_DATE, None) for f in legal] + [("image-policy/", BUILD_DATE, None)] + [(p, d, None) for p, d, _, _ in TOPIC_PAGES]
def sm(u, d, im):
    x = f"<url><loc>{SITE_URL}/{u}</loc><lastmod>{d}</lastmod>"
    if im: x += f"<image:image><image:loc>{im['url']}</image:loc></image:image>"
    return x + "</url>"
open(OUT + "/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">' + "".join(sm(*x) for x in urls) + "</urlset>\n")
bots = ["Googlebot", "Mediapartners-Google", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-Web", "anthropic-ai", "PerplexityBot", "CCBot", "Google-Extended", "Applebot", "Applebot-Extended", "Bytespider", "Amazonbot", "Meta-ExternalAgent"]
open(OUT + "/robots.txt", "w").write("".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
open(OUT + "/ads.txt", "w").write(ADS_TXT)
open(OUT + f"/{INDEXNOW_KEY}.txt", "w").write(INDEXNOW_KEY)
open(OUT + "/llms.txt", "w").write(f"# {NAME}\n\n> {DESC}\n\n## Articles\n" + "".join(f"- [{a['title']}]({SITE_URL}/news/{a['slug']}.html): {a['summary']}\n" for a in A) + "\n## Topics\n" + "".join(f"- [{n}]({SITE_URL}/{p})\n" for p, _, n, _ in TOPIC_PAGES) + f"\n## About\n- [About]({SITE_URL}/about.html)\n- [Editorial standards]({SITE_URL}/standards.html)\n- [Corrections]({SITE_URL}/corrections.html)\n- [Contact]({SITE_URL}/contact.html)\n- [Image policy]({SITE_URL}/image-policy/)\n- [RSS]({SITE_URL}/feed.xml)\n")
def rfc(d): return datetime.datetime.fromisoformat(d + "T12:00:00+00:00").strftime("%a, %d %b %Y %H:%M:%S +0000")
open(OUT + "/feed.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:media="http://search.yahoo.com/mrss/"><channel><title>{NAME}</title><link>{SITE_URL}/</link><description>{esc(DESC)}</description><language>en</language><atom:link href="{SITE_URL}/feed.xml" rel="self" type="application/rss+xml"/>' + "".join(f"<item><title>{esc(a['title'])}</title><link>{SITE_URL}/news/{a['slug']}.html</link><guid>{SITE_URL}/news/{a['slug']}.html</guid><pubDate>{rfc(a['date'])}</pubDate><description>{esc(a['summary'])}</description>" + (f'<media:content url="{a["_og"]["url"]}" type="image/jpeg" medium="image" width="1200" height="630"/>' if a["_og"] else "") + "</item>" for a in A) + "</channel></rss>\n")
open(OUT + "/.nojekyll", "w").write("")
if os.path.exists("docs/CNAME") is False and SITE_URL.startswith("https://") and "github.io" not in SITE_URL:
    open("docs/CNAME", "w").write(SITE_URL.split("//")[1] + "\n")

# images.md: source + licence per image
L2 = ["# Image credits and licences", "", "Generated by `build.py` from `content/articles.json`. Do not edit by hand; add a `note` in the article's `image` object instead.", "",
      "House rule: imagery is AI-generated hyper-realistic photography (supplied as files via /workspace) with the caption 'AI-generated image'.", "",
      "| Image | Used in | Type | Credit | Licence | Source | Note |", "|---|---|---|---|---|---|---|",
      f"| hero.jpg, hero-1200/1920.webp, og-default.jpg | Homepage hero + default og:image | AI-generated photo | AI-generated image | {AI_LICENCE} | src-img/photon-hero.jpg | 1024x576 source; 1920 variant is upscaled |",
      f"| favicon, logo, icons | Site-wide | Generated | PhotonDispatch original artwork | {AI_LICENCE} | n/a | |"]
for a in A:
    if not has_img(a): continue
    im = a["image"]
    if is_ai(im): L2.append(f"| {a['slug']}.jpg | {a['slug']} | {'AI-generated photo' if 'src' in im else 'Generated illustration'} | AI-generated image | {AI_LICENCE} | {im.get('src','n/a')} | {im.get('note','')} |")
    else: L2.append(f"| {a['slug']}.jpg | {a['slug']} | {im.get('kind','photo')} | {im['credit']} | {im['license']} | {im.get('source_url','')} | {im.get('note','')} |")
for a in A:
    for m, sp in a["_inl"]:
        L2.append(f"| {m['name']}-600/1200.webp | {a['slug']} (inline, after paragraph {sp['insert_after_paragraph']}) | AI-generated photo | AI-generated image | {AI_LICENCE} | {os.path.basename(sp['file'])} | {m['srcw']}px-wide source; {sp.get('note','')} |")
pending = [f"Generate `{sp['file']}` in /workspace/photon-assets/ for `{a['slug']}` (inline image {n}, after paragraph {sp['insert_after_paragraph']}): {sp.get('brief', sp['alt'])}"
           for a in A for n, sp in enumerate(a.get("inline_images", []), 1) if sp not in [x[1] for x in a["_inl"]]]
L2 += ["", "## TODO (images)", ""] + [f"- [ ] {t}" for t in pending + TODO_IMAGES]
open("images.md", "w").write("\n".join(L2) + "\n")
print("built", len(A), "articles")
