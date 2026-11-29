"""LetterLoom post-processor.

Run AFTER build_pages.py (which regenerates the word-list pages):

    python seo_build.py           # patch every .html file
    python seo_build.py --audit   # report only, change nothing

It is idempotent: the block it inserts is wrapped in markers and replaced on
every run, so re-running never duplicates tags.

What it does to every .html file
  1. Consent Mode defaults (denied for the EEA/UK/CH region list, then a
     global granted default) BEFORE any Google script.
  2. On pages meant to be indexed, <meta name="google-adsense-account"> plus
     the AdSense loader, exactly once. Pages marked noindex get no Google tag
     at all: they are not worth a place in search, so they are not worth an ad.
  3. A tiny synchronous language bootstrap that reads ?lang= before paint.
  4. Open Graph + Twitter card tags derived from the page's own title,
     description and canonical (skipped when the page already has them).
  5. The header language dropdown (real links, no JS needed) and a consistent
     footer nav (About, Contact, Privacy, Cookie Policy, Terms).
  6. <script src="lang.js" defer>.
  7. Removal of the retired custom consent banner (consent.js).
"""
import json
import os
import re
import sys
import glob
from html import escape

PUB = 'ca-pub-5783852883880667'
ADSENSE_SRC = ('https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
               '?client=' + PUB)
SITE = 'LetterLoom'
OG_IMAGE = 'https://burrell001-max.github.io/LetterLoom/og-image.png'
REGIONS = ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE',
           'IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS',
           'LI','NO','GB','CH']

START = '<!-- ll:head:start -->'
END = '<!-- ll:head:end -->'

BASE = 'https://burrell001-max.github.io/LetterLoom/'

# Languages in the header dropdown, in menu order. Every entry except English
# has a static translated home page at /<code>/; inner pages stay English with
# localized chrome and a notice, and are canonicalised to English (see
# BUILD.md), so they are crawlable but not duplicate-indexed.
TABS = [('en', 'English'), ('es', 'Español'), ('fr', 'Français'),
        ('de', 'Deutsch'), ('pt', 'Português'), ('it', 'Italiano'),
        ('nl', 'Nederlands'), ('zh', '中文（简体）'), ('ja', '日本語'),
        ('ko', '한국어'), ('hi', 'हिन्दी'), ('ar', 'العربية')]
CONTENT_LANGS = ('en', 'es', 'fr', 'de', 'pt', 'it', 'nl', 'zh', 'ja', 'ko',
                 'hi', 'ar')

LANG_CSS = """<style>
html.ll-pending body{visibility:hidden}
.ll-sr{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap;border:0}
header{display:flex;align-items:center;gap:.5rem}
.hdr-guides{display:inline-flex;align-items:center;font-size:.8125rem;font-weight:700;line-height:1.2;padding:.32rem .55rem;border:1px solid transparent;border-radius:999px;color:var(--fg);text-decoration:none;white-space:nowrap;margin-inline-start:.15rem}
.hdr-guides:hover,.hdr-guides:focus-visible{border-color:var(--line);background:var(--card);color:var(--fg)}
@media (max-width:480px){header{flex-wrap:wrap;row-gap:.4rem}.hdr-guides{order:9;flex-basis:100%;margin-inline-start:0;font-size:.78rem;padding:.2rem 0}}
@media (min-width:481px){.hdr-guides{order:0}}
.ll-lang{position:relative;margin-left:auto;z-index:40}
.ll-lang>summary{display:inline-flex;align-items:center;gap:.35rem;list-style:none;cursor:pointer;font-size:.8125rem;font-weight:700;line-height:1.2;padding:.32rem .6rem;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--fg);white-space:nowrap}
.ll-lang>summary::-webkit-details-marker{display:none}
.ll-lang>summary::marker{content:""}
.ll-lang>summary:hover,.ll-lang[open]>summary{border-color:var(--acc)}
.ll-lang>summary:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.ll-arrow{width:.4rem;height:.4rem;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg) translate(-1px,-1px);transition:transform .15s}
.ll-lang[open] .ll-arrow{transform:rotate(-135deg) translate(-1px,-1px)}
.ll-lang-menu{position:absolute;top:calc(100% + .35rem);right:0;min-width:11.5rem;max-width:calc(100vw - 2rem);max-height:70vh;overflow:auto;padding:.3rem;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 14px 34px rgba(0,0,0,.22)}
.ll-lang-menu a{display:block;padding:.45rem .6rem;border-radius:8px;font-size:.875rem;line-height:1.25;color:var(--fg);text-decoration:none;white-space:nowrap}
.ll-lang-menu a:hover,.ll-lang-menu a:focus-visible{background:var(--bg)}
.ll-lang-menu a[aria-current="true"]{background:var(--acc);color:#fff;font-weight:700}
@media(max-width:380px){.ll-brand{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}}
</style>"""

FOOTER_LINKS = [
    ('guides.html', 'Tools &amp; Guides'),
    ('about.html', 'About'),
    ('contact.html', 'Contact'),
    ('word-lists.html', 'Word Lists'),
    ('credits.html', 'Credits'),
    ('privacy.html', 'Privacy Policy'),
    ('cookies.html', 'Cookie Policy'),
    ('terms.html', 'Terms of Use'),
]


_LOC = None


def localized():
    """Which informational pages exist as static translations.

    Written by build_i18n_pages.py as {slug: [codes]}. Read here so the head of
    every English page can redirect to the translated copy before paint, the
    language dropdown can point at it, and the hreflang cluster can name it.
    """
    global _LOC
    if _LOC is None:
        _LOC = {}
        p = os.path.join('i18n', 'localized.json')
        if os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                _LOC = json.load(f)
    return _LOC


def head_block(page_id, ads=True):
    regions = ','.join('"%s"' % r for r in REGIONS)
    # ?lang=xx on the home page is a legacy form; send it to the static page.
    redirect = ("\nif(q&&A.indexOf(q)>=0&&q!=='en'){location.replace('./'+q+'/');}"
                if page_id == 'home' else '')
    # A page that has a static translation must never render in English for a
    # visitor who chose that language: send them to /xx/<page> before paint.
    fname = 'index.html' if page_id == 'home' else page_id + '.html'
    pages = json.dumps({k + '.html': v for k, v in localized().items()},
                       separators=(',', ':'))
    translated = ("\nif(l!=='en'&&M[F]&&M[F].indexOf(l)>=0){location.replace(l+'/'+F);}")
    mapjs = 'var M=%s,F=%s;' % (pages, json.dumps(fname))
    google = ''
    if ads:
        google = f"""<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',region:[{regions}]}});
gtag('consent','default',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}});
</script>
<meta name="google-adsense-account" content="{PUB}">
<script async src="{ADSENSE_SRC}" crossorigin="anonymous"></script>
"""
    # The bootstrap runs before the AdSense loader on purpose: when it redirects
    # to a translated page, the loader is never requested, so the abandoned
    # document cannot leave a half-initialised ad script behind.
    return f"""{START}
<script>
(function(){{try{{
{mapjs}
var d=document.documentElement,A=['en','es','fr','de','pt','it','nl','zh','ja','ko','hi','ar'],LS='ll-lang';
var q=(new URLSearchParams(location.search).get('lang')||'').toLowerCase().split('-')[0];
var s=null;try{{s=localStorage.getItem(LS)}}catch(e){{}}
var n=((navigator.languages&&navigator.languages[0])||navigator.language||'en').toLowerCase().split('-')[0];
var l=(q&&A.indexOf(q)>=0)?q:((s&&A.indexOf(s)>=0)?s:(A.indexOf(n)>=0?n:'en'));
if(q&&A.indexOf(q)>=0){{try{{localStorage.setItem(LS,q)}}catch(e){{}}}}{redirect}{translated}
d.lang=l;d.dir=(l==='ar')?'rtl':'ltr';d.setAttribute('data-lang',l);d.setAttribute('data-page','{page_id}');
if(l!=='en'){{d.classList.add('ll-pending');setTimeout(function(){{d.classList.remove('ll-pending')}},2500)}}
window.__llLang=l;
}}catch(e){{}}}})();
</script>
{google}{LANG_CSS}<script>
document.addEventListener('click',function(e){{var o=document.querySelectorAll('details.ll-lang[open]');for(var i=0;i<o.length;i++){{if(!o[i].contains(e.target))o[i].open=false}}}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape'){{var d=document.querySelector('details.ll-lang[open]');if(d){{d.open=false;var s=d.querySelector('summary');if(s)s.focus()}}}}}});
</script>{END}"""


CHARSET_RE = re.compile(r'<meta[^>]+charset[^>]*>', re.I)
HEAD_RE = re.compile(r'<head[^>]*>', re.I)
TITLE_RE = re.compile(r'<title>(.*?)</title>', re.I | re.S)
DESC_RE = re.compile(r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']', re.I | re.S)
CANON_RE = re.compile(r'<link\s+rel=["\']canonical["\']\s+href=["\'](.*?)["\']', re.I)
ROBOTS_RE = re.compile(r'<meta[^>]+name=["\']robots["\'][^>]*content=["\']([^"\']*)', re.I)
FOOTNAV_RE = re.compile(r'<nav\s+aria-label=["\']Footer["\']\s*>.*?</nav>', re.I | re.S)
HEADER_RE = re.compile(r'<header[^>]*>', re.I)
GUIDES_LINK = ('<a class="hdr-guides" href="guides.html" data-nolang="1" '
               'aria-label="Tools &amp; Guides">Tools &amp; Guides</a>')
GUIDES_RE = re.compile(r'<a[^>]*class="hdr-guides"[^>]*>.*?</a>', re.I | re.S)


def add_guides(t):
    """Put the Tools & Guides link in the header, after the brand.

    The label is English in the markup and relabelled per language by lang.js;
    the link itself is relative, so a page inside /xx/ stays in that language
    and a root page gets the query string the language bootstrap understands.
    """
    if GUIDES_RE.search(t):
        # normalise a link written by an earlier run (it may lack data-nolang)
        return GUIDES_RE.sub(GUIDES_LINK, t, count=1)
    m = HEADER_RE.search(t)
    if not m:
        return t
    end = t.find('</header>', m.end())
    if end < 0:
        return t
    close = t.find('</a>', m.end(), end)
    if close < 0:
        return t
    return t[:close + 4] + GUIDES_LINK + t[close + 4:]


def page_id_for(path):
    name = os.path.basename(path)
    if name in ('index.html',):
        return 'home'
    return name[:-5]


def serves_ads(t, pid):
    """Ads belong on indexed pages only.

    A page we deliberately keep out of the index is a page we have judged not
    worth a search result; serving a unit on it puts an ad in front of a reviewer
    on the weakest content on the site. Keeping the two decisions in one place
    means the robots tag and the ad tag cannot drift apart.
    """
    if pid == '404':
        return False
    m = ROBOTS_RE.search(t)
    return not (m and 'noindex' in m.group(1).lower())


def strip_head_block(t):
    t = re.sub(re.escape(START) + r'.*?' + re.escape(END), '', t, flags=re.S)
    # older single-line injections
    t = re.sub(r'<meta name="google-adsense-account"[^>]*>\s*', '', t)
    t = re.sub(r'<script async src="https://pagead2\.googlesyndication\.com[^"]*"[^>]*>\s*</script>\s*', '', t)
    return t


def add_og(t, title, desc, canon):
    """Complete the social block, adding only what a page is missing.

    Hand-built pages carry their own partial Open Graph set, so each tag is
    checked individually: a missing og:url, og:image or Twitter card is added
    without duplicating the ones already there.
    """
    def has(prop):
        return re.search(r'property=["\']og:%s["\']' % prop, t, re.I)

    kind = 'article' if not canon.endswith('/') else 'website'
    add = []
    if not has('title'):
        add += [f'<meta property="og:type" content="{kind}">',
                f'<meta property="og:site_name" content="{SITE}">',
                f'<meta property="og:title" content="{escape(title, quote=True)}">',
                f'<meta property="og:description" content="{escape(desc, quote=True)}">']
    if not has('url'):
        add.append(f'<meta property="og:url" content="{escape(canon, quote=True)}">')
    if not has('image'):
        add += [f'<meta property="og:image" content="{OG_IMAGE}">',
                '<meta property="og:image:width" content="1200">',
                '<meta property="og:image:height" content="630">']
    if 'name="twitter:card"' not in t:
        add += ['<meta name="twitter:card" content="summary_large_image">',
                f'<meta name="twitter:title" content="{escape(title, quote=True)}">',
                f'<meta name="twitter:description" content="{escape(desc, quote=True)}">',
                f'<meta name="twitter:image" content="{OG_IMAGE}">']
    if not add:
        return t
    return t.replace('</head>', ''.join(add) + '</head>', 1)


COLLECTION_RE = re.compile(r'^(word-lists|words-|unscramble-|[2-6]-letter-words)')


def add_schema(t, title, desc, canon, pid):
    """Structured data for pages that do not carry their own JSON-LD.

    The hand-written guides and the home page publish richer graphs (Article,
    WebApplication, FAQPage). Everything else gets a WebPage node, or a
    CollectionPage node for the generated word-list hubs, so every indexable
    URL declares what it is and which site it belongs to.
    """
    if 'application/ld+json' in t:
        return t
    kind = 'CollectionPage' if COLLECTION_RE.match(pid) else 'WebPage'
    lm = re.search(r'<html[^>]*\blang=["\']([A-Za-z-]+)["\']', t)
    lang = lm.group(1).lower() if lm else 'en'
    data = {
        '@context': 'https://schema.org',
        '@type': kind,
        'name': title,
        'description': desc,
        'url': canon,
        'inLanguage': lang,
        'isPartOf': {'@type': 'WebSite', 'name': SITE, 'url': BASE},
        'publisher': {'@type': 'Person', 'name': 'Kent Williams',
                      'url': BASE + 'about.html'},
    }
    blob = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    tag = f'<script type="application/ld+json">{blob}</script>'
    return t.replace('</head>', tag + '</head>', 1)


def lang_html(path):
    """The header language menu: a <details> disclosure of real <a> links, so it
    opens, closes and navigates without JavaScript, and every language stays
    crawlable. A page with a static translation links to that translation rather
    than to the language's home page."""
    base = os.path.basename(path)
    base = '' if base == 'index.html' else base
    slug = base[:-5] if base.endswith('.html') else ''
    pages = localized()
    out = ['<details class="ll-lang">',
           '<summary><span class="ll-sr">Language</span>'
           '<span class="ll-cur" lang="en">English</span>'
           '<span class="ll-arrow" aria-hidden="true"></span></summary>',
           '<nav class="ll-lang-menu" aria-label="Language">']
    for code, name in TABS:
        if code == 'en':
            href, cur = (base or './'), ' aria-current="true"'
        else:
            href, cur = code + '/', ''
            if slug and code in pages.get(slug, []):
                href = code + '/' + base
        out.append(f'<a href="{href}" hreflang="{code}" lang="{code}"{cur}>{name}</a>')
    out.append('</nav></details>')
    return ''.join(out)


def add_lang(t, path):
    t = add_guides(t)
    # drop a switcher left by an earlier run (the old pill bar too)
    t = re.sub(r'<nav class="ll-tabs"[\s\S]*?</nav>', '', t)
    t = re.sub(r'<details class="ll-lang">[\s\S]*?</details>', '', t)
    m = HEADER_RE.search(t)
    if not m:
        return t
    end = t.find('</header>', m.end())
    if end < 0:
        return t
    # sit just before the theme toggle when the page has one, so the header
    # reads brand, language, theme
    th = re.search(r'<button[^>]*id="th"', t[m.end():end])
    pos = m.end() + th.start() if th else end
    return t[:pos] + lang_html(path) + t[pos:]


def add_alternates(t, path):
    # Drop alternates from an earlier run, then repair the canonical tag so a
    # previously mangled insertion can never accumulate.
    t = re.sub(r'<link[^>]*data-ll-hreflang="1"[^>]*>', '', t)
    t = re.sub(r'<link\s+rel="canonical"\s+href="([^"]*)"[^>]*>',
               lambda m: f'<link rel="canonical" href="{m.group(1)}">', t, count=1)
    if os.path.basename(path) != 'index.html':
        pid = os.path.basename(path)[:-5]
        codes = localized().get(pid, [])
        if not codes:
            return t
        links = ''.join(
            f'<link rel="alternate" hreflang="{c}" href="{BASE}{"" if c == "en" else c + "/"}{pid}.html" data-ll-hreflang="1">'
            for c in ['en'] + codes)
        links += (f'<link rel="alternate" hreflang="x-default" href="{BASE}{pid}.html" '
                  'data-ll-hreflang="1">')
        m = CANON_RE.search(t)
        if not m:
            return t
        pos = t.find('>', m.end())
        if pos < 0:
            return t
        return t[:pos + 1] + links + t[pos + 1:]
    links = ''.join(
        f'<link rel="alternate" hreflang="{c}" href="{BASE}{"" if c == "en" else c + "/"}" data-ll-hreflang="1">'
        for c in CONTENT_LANGS)
    links += (f'<link rel="alternate" hreflang="x-default" href="{BASE}" '
              'data-ll-hreflang="1">')
    m = CANON_RE.search(t)
    if not m:
        return t
    pos = t.find('>', m.end())
    if pos < 0:
        return t
    return t[:pos + 1] + links + t[pos + 1:]


def canonical_footer():
    # the space between anchors is a line-break opportunity: without it the row
    # is one unbreakable run and scrolls the page sideways on narrow screens
    links = ' '.join(f'<a href="{h}">{n}</a>' for h, n in FOOTER_LINKS)
    return f'<nav aria-label="Footer">{links}</nav>'


def process(path):
    with open(path, encoding='utf-8', newline='') as f:
        t = f.read()
    orig = t
    pid = page_id_for(path)
    t = strip_head_block(t)

    # retired custom consent banner
    t = re.sub(r'<script\s+src=["\']consent\.js["\'][^>]*>\s*</script>\s*', '', t)
    t = re.sub(r'<button[^>]*id=["\']cc-reopen["\'][^>]*>.*?</button>', '', t, flags=re.S)
    t = re.sub(r'\s*If a cookie banner is shown, we remember your answer in local storage\.', '', t)

    # head injection after charset so charset stays in the first bytes.
    # Any whitespace between the insertion point and the next tag is dropped
    # first, so the block always lands at exactly one newline: re-running this
    # script (or running build_pages.py again) never accumulates blank lines.
    block = head_block(pid, serves_ads(t, pid))
    m = CHARSET_RE.search(t)
    if m:
        pos = m.end()
    else:
        m = HEAD_RE.search(t)
        if not m:
            return orig, 'no <head>'
        pos = m.end()
    t = t[:pos] + '\n' + block + '\n' + re.sub(r'\A\s*', '', t[pos:])

    # Open Graph / Twitter, then structured data for pages without their own
    tm, dm, cm = TITLE_RE.search(t), DESC_RE.search(t), CANON_RE.search(t)
    if tm and dm and cm:
        title = re.sub(r'<[^>]+>', '', tm.group(1)).strip()
        desc = re.sub(r'<[^>]+>', '', dm.group(1)).strip()
        canon = cm.group(1).strip()
        t = add_og(t, title, desc, canon)
        if pid != '404':
            t = add_schema(t, title, desc, canon, pid)

    # footer nav
    if FOOTNAV_RE.search(t):
        t = FOOTNAV_RE.sub(canonical_footer(), t, count=1)

    # language tab bar (real links, no JS needed) and hreflang for translated pages
    t = add_alternates(t, path)
    t = add_lang(t, path)

    # language module (the home-page bundle must load first so lang.js can merge it)
    if 'lang.js' not in t:
        t = t.replace('</body>', '<script src="lang.js" defer></script></body>', 1)
    if pid == 'home' and 'lang-home.js' not in t:
        t = t.replace('<script src="lang.js" defer></script>',
                      '<script src="lang-home.js" defer></script>'
                      '<script src="lang.js" defer></script>', 1)

    if t != orig:
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(t)
        return orig, 'patched'
    return orig, 'unchanged'


def audit():
    rows = []
    for path in sorted(glob.glob('*.html')):
        if os.path.basename(path).startswith('google'):
            continue
        with open(path, encoding='utf-8') as f:
            t = f.read()
        pid = page_id_for(path)
        title = TITLE_RE.search(t)
        desc = DESC_RE.search(t)
        rows.append(dict(
            file=path,
            title=title.group(1) if title else '',
            tlen=len(title.group(1)) if title else 0,
            dlen=len(desc.group(1)) if desc else 0,
            h1=len(re.findall(r'<h1[\s>]', t)),
            noindex=bool('noindex' in (ROBOTS_RE.search(t).group(1).lower()
                                       if ROBOTS_RE.search(t) else '')),
            ads=t.count('google-adsense-account'),
            script=t.count('pagead2.googlesyndication.com'),
            consent=t.count("gtag('consent'"),
            canon=bool(CANON_RE.search(t)),
            og=t.count('og:title'),
            schemas=t.count('application/ld+json'),
            ogurl=bool(re.search(r'property=["\']og:url["\']', t)),
            lang='lang.js' in t,
            foot='aria-label="Footer"' in t and 'cookies.html' in t,
        ))
    return rows


def audit_localized():
    """Checks the translated pages too, so a bad build cannot slip through."""
    out, seen = [], 0
    loc = localized()
    for slug in sorted(loc):
        codes = loc[slug]
        eng = ''
        if os.path.exists(slug + '.html'):
            with open(slug + '.html', encoding='utf-8') as f:
                eng = f.read()
        eng_main = re.search(r'<main[^>]*>.*?</main>', eng, re.S)
        eng_len = len(eng_main.group(0)) if eng_main else 0
        eng_text = re.sub(r'<[^>]+>|\s+', ' ', eng_main.group(0)).strip() if eng_main else ''
        for code in codes:
            rel = f'{code}/{slug}.html'
            if not os.path.exists(rel):
                out.append(f'{rel}: missing page')
                continue
            seen += 1
            with open(rel, encoding='utf-8') as f:
                t = f.read()
            probs = []
            title = TITLE_RE.search(t)
            desc = DESC_RE.search(t)
            main = re.search(r'<main[^>]*>.*?</main>', t, re.S)
            if f'<html lang="{code}"' not in t:
                probs.append('lang')
            if not re.search(r'<html[^>]*dir="(rtl|ltr)"', t):
                probs.append('no dir')
            if code == 'ar' and 'dir="rtl"' not in t:
                probs.append('not rtl')
            if not re.search(r'<link rel="canonical" href="[^"]*/%s/%s\.html">' % (code, slug), t):
                probs.append('canonical')
            want = len(codes) + 2
            got = t.count('rel="alternate" hreflang=')
            if got != want:
                probs.append(f'hreflang={got}/{want}')
            if 'll-notice' in t:
                probs.append('english-only notice')
            if len(re.findall(r'<h1[\s>]', t)) != 1:
                probs.append('h1 count')
            if not title or not title.group(1).strip():
                probs.append('no title')
            if not desc or not desc.group(1).strip():
                probs.append('no description')
            if 'og:title' not in t or 'og:url' not in t:
                probs.append('og')
            if not re.search(r'<html[^>]*lang="%s"' % code, t) or f'"inLanguage":"{code}"' not in t.replace(' ', ''):
                probs.append('json-ld inLanguage')
            for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
                try:
                    json.loads(blob)
                except ValueError:
                    probs.append('invalid json-ld')
                    break
            if t.count('pagead2.googlesyndication.com') != 1:
                probs.append('ads script')
            if '<footer class="ft"' not in t or 'privacy.html' not in t:
                probs.append('footer')
            if 'class="ll-lang"' not in t:
                probs.append('switcher')
            if re.search(r'\]\(|\[code\]|\[h2\]', t):
                probs.append('raw markup')
            body = re.sub(r'<[^>]+>|\s+', ' ', main.group(0)).strip() if main else ''
            if eng_text and body == eng_text:
                probs.append('untranslated body')
            if not main or len(main.group(0)) < max(600, eng_len * 0.25):
                probs.append('short/empty body')
            if probs:
                out.append(f'{rel}: ' + ', '.join(sorted(set(probs))))
    return seen, out


def main():
    if '--audit' in sys.argv:
        rows = audit()
        bad = collections_bad(rows)
        loc_n, loc_bad = audit_localized()
        for r in bad + loc_bad:
            print(r)
        print(f'\n{len(rows) + loc_n} pages ({loc_n} localized); '
              f'{len(bad) + len(loc_bad)} with issues')
        return
    counts = {}
    for path in sorted(glob.glob('*.html')):
        if os.path.basename(path).startswith('google'):
            continue
        _, status = process(path)
        counts[status] = counts.get(status, 0) + 1
    print(counts)


def collections_bad(rows):
    out = []
    seen_titles, seen_desc = {}, {}
    for r in rows:
        probs = []
        if r['noindex']:
            if r['ads'] or r['script'] or r['consent']:
                probs.append('google tag on noindex page')
        else:
            if r['ads'] != 1:
                probs.append(f"adsense={r['ads']}")
            if r['script'] != 1:
                probs.append(f"adsScript={r['script']}")
            if r['consent'] != 2:
                probs.append(f"consent={r['consent']}")
        if r['file'] != '404.html' and not r['canon']:
            probs.append('no canonical')
        if r['file'] != '404.html' and r['og'] != 1:
            probs.append(f"og={r['og']}")
        if r['file'] != '404.html' and not r['ogurl']:
            probs.append('no og:url')
        if r['file'] != '404.html' and not r['schemas']:
            probs.append('no json-ld')
        if not r['lang']:
            probs.append('no lang.js')
        if r['file'] != '404.html':
            if r['h1'] != 1:
                probs.append(f"h1={r['h1']}")
            if r['tlen'] > 60:
                probs.append(f"title {r['tlen']}ch")
            if not (110 <= r['dlen'] <= 155):
                probs.append(f"desc {r['dlen']}ch")
            if not r['foot']:
                probs.append('footer')
        if r['title'] in seen_titles:
            probs.append('duplicate title')
        seen_titles[r['title']] = 1
        if probs:
            out.append(f"{r['file']}: " + ', '.join(probs))
    return out


if __name__ == '__main__':
    main()
