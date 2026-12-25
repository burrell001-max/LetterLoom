"""LetterLoom post-processor.

Run AFTER build_pages.py (which regenerates the word-list pages):

    python seo_build.py           # patch every .html file
    python seo_build.py --audit   # report only, change nothing

It is idempotent: the block it inserts is wrapped in markers and replaced on
every run, so re-running never duplicates tags.

What it does to every .html file
  1. Consent Mode defaults live in gfc-consent.js, which every page loads
     before any Google script; the audit checks that it is present once.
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
from html import escape, unescape
from urllib.parse import quote

# The single source of truth for the tool list (see tools.py).
from tools import TOOLS as TOOL_DATA

PUB = 'ca-pub-5783852883880667'
ADSENSE_SRC = ('https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
               '?client=' + PUB)
SITE = 'LetterLoom'
OG_IMAGE = 'https://letterloom.work/og-image.png'
REGIONS = ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE',
           'IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS',
           'LI','NO','GB','CH']

START = '<!-- ll:head:start -->'
END = '<!-- ll:head:end -->'

# The Google tag, first in the head of every page, added once.
GTM = ('<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-NHP7NT33"></script>\n'
       '<script>\n'
       '  window.dataLayer = window.dataLayer || [];\n'
       '  function gtag(){dataLayer.push(arguments);}\n'
       "  gtag('js', new Date());\n"
       '</script>')

# GoatCounter pageview counter: added once, just before </head>, on every page.
GOATCOUNTER = ('<script data-goatcounter="https://letterloom.goatcounter.com/count"\n'
               '        async src="//gc.zgo.at/count.js"></script>')
GOATCOUNTER_RE = re.compile(
    r'<script\b[^>]*\bdata-goatcounter="https://letterloom\.goatcounter\.com/count"[^>]*>',
    re.S)


def goatcounter_problem(t):
    """None when the page has exactly one counter script before </head>.

    The audit uses this so a template change cannot drop the counter, add a
    second one, or move it into the body without failing the build check.
    """
    n = t.count('letterloom.goatcounter.com')
    m = GOATCOUNTER_RE.search(t)
    if n != 1 or not m:
        return f'goatcounter={n}'
    head = t.find('</head>')
    if head < 0:
        return 'no </head>'
    if m.start() > head:
        return 'goatcounter after </head>'
    if t.count('data-goatcounter') != 1:
        return f"data-goatcounter={t.count('data-goatcounter')}"
    return None


# Claims the pageview counter now makes wrong unless the same sentence names
# GoatCounter: that nothing is sent, that the site does no tracking, or that it
# has no analytics. The audit fails on these so they cannot come back.
CLAIM_RE = re.compile(
    r'nothing is (?:ever )?(?:sent|stored|logged|recorded|tracked|uploaded)|'
    r'nothing (?:ever )?(?:leaves|goes) (?:your|to a server|to the server)|'
    r'\bno (?:analytics|tracking|statistics)\b|'
    r"(?:does not|do not|doesn't|don't|never) (?:track|log|record)\b|"
    r'nichts (?:wird )?(?:an einen Server|gesendet|hochgeladen|gespeichert)|'
    r'keine[nr]? (?:Tracking|Analyse|Analytik|Statistik)|'
    r'wir (?:verfolgen|tracken) (?:Sie )?nicht|'
    r'nada (?:se )?(?:env\u00eda|sale|sube|guarda|registra)|'
    r'\bsin (?:anal\u00edtica|an\u00e1lisis|rastreo|seguimiento|estad\u00edsticas)|'
    r'no (?:te )?(?:rastreamos|seguimos|analizamos)|'
    r"rien n['\u2019]est (?:envoy\u00e9|stock\u00e9|enregistr\u00e9|transmis)|"
    r'rien ne quitte|'
    r'aucun(?:e)? (?:suivi|tra\u00e7age|pistage|mesure d)|'
    r'pas de (?:suivi|tra\u00e7age|pistage)|'
    r'(?:nulla|niente) (?:viene )?(?:inviato|caricato|salvato|esce)|'
    r'nessun(?:a)? (?:tracciamento|tracciatura|monitoraggio|analisi|statistica)|'
    r'non (?:tracciamo|monitoriamo|analizziamo)|'
    r'nada (?:\u00e9|e) (?:enviad[ao]|guardad[ao]|registad[ao])|'
    r'nada sai|'
    r'nenhum(?:a)? (?:rastreamento|seguimento|monitoriza\u00e7\u00e3o|an\u00e1lise|estat\u00edstica)|'
    r'sem (?:rastreamento|rastreio|an\u00e1lise|estat\u00edsticas)|'
    r'niets (?:wordt )?(?:verstuurd|verzonden|opgeslagen|verlaat)|'
    r'geen (?:tracking|analyse|analytics|statistieken)|'
    r'we (?:tracken|volgen) (?:je )?niet|'
    r'niet (?:getrackt|gevolgd)|'
    r'\u4f55\u3082(?:\u9001\u4fe1|\u4fdd\u5b58|\u8a18\u9332|\u53ce\u96c6)\u3055\u308c|'
    r'\u30b5\u30fc\u30d0\u30fc(?:\u306b\u306f|\u306b)\u4f55\u3082|'
    r'\u8ffd\u8de1(?:\u306f)?(?:\u3057\u307e\u305b\u3093|\u3055\u308c\u307e\u305b\u3093|\u3057\u3066\u3044\u307e\u305b\u3093)|'
    r'(?:\u30a2\u30af\u30bb\u30b9)?\u89e3\u6790(?:\u306f)?(?:\u3057\u307e\u305b\u3093|\u884c\u3044\u307e\u305b\u3093)|'
    r'\u30c8\u30e9\u30c3\u30ad\u30f3\u30b0(?:\u306f)?(?:\u3057\u307e\u305b\u3093|\u884c\u3044\u307e\u305b\u3093)|'
    r'\uc544\ubb34\uac83\ub3c4 (?:\uc804\uc1a1|\uc800\uc7a5|\uae30\ub85d|\uc218\uc9d1)\ub418\uc9c0|'
    r'\ucd94\uc801(?:\ud558\uc9c0|\uc740 \ud558\uc9c0|\ub3c4 \ud558\uc9c0|\uc744 \ud558\uc9c0) \uc54a|'
    r'\ubd84\uc11d(?:\ud558\uc9c0|\uc740 \ud558\uc9c0|\ub3c4 \ud558\uc9c0) \uc54a|'
    r'\u4e0d(?:\u4f1a)?(?:\u5411\u670d\u52a1\u5668)?(?:\u53d1\u9001|\u5b58\u50a8|\u8bb0\u5f55)\u4efb\u4f55|'
    r'\u4e0d(?:\u8fdb\u884c|\u505a|\u4f1a)(?:\u8ddf\u8e2a|\u8ffd\u8e2a|\u7edf\u8ba1|\u5206\u6790)|'
    r'\u65e0(?:\u8ddf\u8e2a|\u8ffd\u8e2a|\u7edf\u8ba1|\u5206\u6790)|'
    r'\u4e0d\u6536\u96c6\u4efb\u4f55(?:\u6570\u636e|\u8d44\u6599|\u4fe1\u606f)|'
    r'\u0915\u0941\u091b \u092d\u0940 (?:\u0938\u0930\u094d\u0935\u0930 \u092a\u0930 )?\u0928\u0939\u0940\u0902 '
    r'(?:\u092d\u0947\u091c\u093e|\u0938\u0939\u0947\u091c\u093e|\u092d\u0947\u091c\u0947|\u0930\u0916\u093e)|'
    r'(?:\u0915\u094b\u0908 )?(?:\u091f\u094d\u0930\u0948\u0915\u093f\u0902\u0917|\u0935\u093f\u0936\u094d\u0932\u0947\u0937\u0923) \u0928\u0939\u0940\u0902|'
    r'\u091f\u094d\u0930\u0948\u0915 \u0928\u0939\u0940\u0902|'
    r'\u0644\u0627 (?:\u064a\u064f\u0631\u0633\u0644|\u064a\u062a\u0645 \u0625\u0631\u0633\u0627\u0644|\u0646\u0631\u0633\u0644|\u064a\u064f\u0631\u064e\u0633\u064e\u0644) '
    r'(?:\u0634\u064a\u0621|\u0623\u064a \u0628\u064a\u0627\u0646\u0627\u062a|\u0623\u064a \u0645\u0639\u0644\u0648\u0645\u0627\u062a)|'
    r'\u0644\u0627 (?:\u0646\u062a\u062a\u0628\u0639|\u0646\u062a\u062a\u0628\u0651\u0639|\u064a\u062a\u062a\u0628\u0639|\u062a\u062a\u0628\u0639)|'
    r'\u0644\u0627 (?:\u0646\u0633\u062a\u062e\u062f\u0645|\u064a\u0633\u062a\u062e\u062f\u0645) (?:\u0623\u062f\u0648\u0627\u062a )?\u062a\u062d\u0644\u064a\u0644',
    re.I)
# Cookie wording is answered on its own pages and stays true, so skip it here.
COOKIE_RE = re.compile(
    r'cookie|\u0915\u0941\u0915\u0940|\ucfe0\ud0a4|\u0645\u0644\u0641\u0627\u062a \u062a\u0639\u0631\u064a\u0641',
    re.I)
SENTENCE_RE = re.compile(r'[^.!?\u3002\uff01\uff1f\u0964]+[.!?\u3002\uff01\uff1f\u0964]?')
# A bare "No." answer to a question about a server is the same claim.
BARE_NO_RE = re.compile(
    r'^\s*(?:no|nein|non|nee|n\u00e3o|nessuna|niente|\u3044\u3044\u3048|\uc544\ub2c8\uc694|'
    r'\u4e0d\u4f1a|\u0928\u0939\u0940\u0902|\u0644\u0627)[.!\u3002?]?\s*$', re.I)
SERVER_RE = re.compile(
    r'server|servidor|serveur|Server|\u30b5\u30fc\u30d0\u30fc|\uc11c\ubc84|\u670d\u52a1\u5668|'
    r'\u0938\u0930\u094d\u0935\u0930|\u062e\u0627\u062f\u0645', re.I)


def page_text(t):
    """Visible text plus JSON-LD strings, with tags removed."""
    t = re.sub(r'(?is)<style[^>]*>.*?</style>', ' ', t)
    t = re.sub(r'(?is)<script(?![^>]*application/ld\+json)[^>]*>.*?</script>',
               ' ', t)
    t = re.sub(r'(?s)<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', unescape(t))


def claim_problem(t):
    """None unless a sentence claims no sending, no tracking or no analytics
    without naming GoatCounter in the same sentence."""
    prev = ''
    for m in SENTENCE_RE.finditer(page_text(t)):
        s = m.group(0).strip()
        if 'GoatCounter' not in s and not COOKIE_RE.search(s):
            if CLAIM_RE.search(s):
                return 'claim: ' + (s[:70] + '...' if len(s) > 70 else s)
            if (BARE_NO_RE.match(s) and '?' in prev and SERVER_RE.search(prev)):
                return 'claim: bare "' + s + '" answer about a server'
        prev = s
    return None

BASE = 'https://letterloom.work/'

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
.ll-hdr-end{display:flex;align-items:center;gap:.35rem;margin-inline-start:auto;min-width:0}
.ll-nav{display:flex;align-items:center;gap:.3rem;min-width:0}
.hdr-guides{display:inline-flex;align-items:center;font-size:.8125rem;font-weight:700;line-height:1.2;padding:.32rem .55rem;border:1px solid transparent;border-radius:999px;color:var(--fg);text-decoration:none;white-space:nowrap}
.hdr-guides:hover,.hdr-guides:focus-visible{border-color:var(--line);background:var(--card);color:var(--fg)}
@media (max-width:480px){.hdr-guides,.ll-tools>summary,.ll-lang>summary{font-size:.78rem;padding:.28rem .5rem}}
@media (max-width:430px){header{flex-wrap:wrap;row-gap:.4rem}.ll-hdr-end{flex:1 0 100%;justify-content:flex-end}.ll-tools-menu,.ll-lang-menu{min-width:11.5rem}}
.ll-tools{position:relative;z-index:41}
.ll-lang{position:relative;z-index:40}
.ll-tools>summary,.ll-lang>summary{display:inline-flex;align-items:center;gap:.35rem;list-style:none;cursor:pointer;font-size:.8125rem;font-weight:700;line-height:1.2;padding:.32rem .6rem;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--fg);white-space:nowrap}
.ll-tools>summary::-webkit-details-marker,.ll-lang>summary::-webkit-details-marker{display:none}
.ll-tools>summary::marker,.ll-lang>summary::marker{content:""}
.ll-tools>summary:hover,.ll-tools[open]>summary,.ll-lang>summary:hover,.ll-lang[open]>summary{border-color:var(--acc)}
.ll-tools>summary:focus-visible,.ll-lang>summary:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.ll-arrow{width:.4rem;height:.4rem;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg) translate(-1px,-1px);transition:transform .15s}
.ll-tools[open] .ll-arrow,.ll-lang[open] .ll-arrow{transform:rotate(-135deg) translate(-1px,-1px)}
.ll-tools-menu,.ll-lang-menu{position:absolute;top:calc(100% + .35rem);inset-inline-end:0;min-width:13rem;max-width:calc(100vw - 2rem);max-height:70vh;overflow:auto;padding:.3rem;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 14px 34px rgba(0,0,0,.22)}
.ll-lang-menu a{display:block;padding:.45rem .6rem;border-radius:8px;font-size:.875rem;line-height:1.25;color:var(--fg);text-decoration:none;white-space:nowrap}
.ll-tools-menu a{display:block;padding:.45rem .6rem;border-radius:8px;font-size:.875rem;line-height:1.3;color:var(--fg);text-decoration:none}
.ll-tools-menu a:hover,.ll-tools-menu a:focus-visible{background:var(--bg)}
.ll-lang-menu a:hover,.ll-lang-menu a:focus-visible{background:var(--bg)}
.ll-lang-menu a[aria-current="true"]{background:var(--acc);color:#fff;font-weight:700}
@media (max-width:560px){.ll-tools-menu,.ll-lang-menu{position:fixed;top:auto;inset-inline:.7rem;min-width:0;max-width:none;max-height:min(70vh,30rem)}}
@media(max-width:380px){.ll-brand{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}}
.ft-social{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem .5rem;margin-top:.75rem;font-size:.8rem}
.ft-social-label{color:var(--mut);font-weight:700}
.ft-social a{display:inline-flex;align-items:center;border:1px solid var(--line);border-radius:999px;padding:.12rem .55rem;color:var(--fg);text-decoration:none;line-height:1.6;margin:0}
.ft-social a:hover,.ft-social a:focus-visible{border-color:var(--acc);color:var(--acc)}
.ft-social a:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
</style>"""

# Header dropdown behaviour, shared by every page type: only one menu is open
# at a time, a click outside or Escape closes it, and on a device with a fine
# pointer the tools menu also opens on hover. <details> already opens, closes
# and navigates without any of this, so the script only adds convenience.
DROPDOWN_JS = """<script>
(function(){
function menus(){return document.querySelectorAll('details.ll-tools[open],details.ll-lang[open]');}
function closeAll(keep){var o=menus();for(var i=0;i<o.length;i++){if(o[i]!==keep)o[i].open=false}}
document.addEventListener('click',function(e){var o=menus();for(var i=0;i<o.length;i++){if(!o[i].contains(e.target))o[i].open=false}});
document.addEventListener('keydown',function(e){if(e.key!=='Escape')return;var o=menus();for(var i=0;i<o.length;i++){var s=o[i].querySelector('summary');if(s&&o[i].contains(document.activeElement))s.focus();o[i].open=false}});
var fine=false;try{fine=matchMedia('(hover:hover) and (pointer:fine)').matches}catch(e){}
if(!fine)return;
var boxes=document.querySelectorAll('.ll-tools');
function bind(box){
  var timer,sum;
  box.addEventListener('pointerenter',function(){clearTimeout(timer);closeAll(box);box.open=true;box.setAttribute('data-hover','1')});
  box.addEventListener('pointerleave',function(){box.removeAttribute('data-hover');timer=setTimeout(function(){if(!box.contains(document.activeElement))box.open=false},180)});
  box.addEventListener('focusout',function(){setTimeout(function(){if(!box.contains(document.activeElement)&&!box.matches(':hover')){box.open=false;box.removeAttribute('data-hover')}},20)});
  sum=box.querySelector('summary');
  if(sum)sum.addEventListener('click',function(e){if(e.detail>0&&box.getAttribute('data-hover')==='1'){e.preventDefault();box.open=true}});
}
for(var i=0;i<boxes.length;i++)bind(boxes[i]);
})();
</script>"""

# The footer share row. Every URL here is a working share endpoint or the
# site's own repository, so no profile is invented and no link can rot.
SOCIAL = [
    ('GitHub', 'https://github.com/burrell001-max/LetterLoom'),
    ('X', 'https://x.com/intent/post?text={t}&url={u}'),
    ('Facebook', 'https://www.facebook.com/sharer/sharer.php?u={u}'),
    ('LinkedIn', 'https://www.linkedin.com/sharing/share-offsite/?url={u}'),
    ('Reddit', 'https://www.reddit.com/submit?url={u}&title={t}'),
    ('Email', 'mailto:?subject={t}&body={u}'),
]
SOCIAL_RE = re.compile(r'<!-- ll:social:start -->.*?<!-- ll:social:end -->', re.S)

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
</script>
<meta name="google-adsense-account" content="{PUB}">
<script async src="{ADSENSE_SRC}" crossorigin="anonymous"></script>
"""
    # The bootstrap runs before the AdSense loader on purpose: when it redirects
    # to a translated page, the loader is never requested, so the abandoned
    # document cannot leave a half-initialised ad script behind.
    return f"""{START}
{GTM}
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
{google}{LANG_CSS}{DROPDOWN_JS}{END}"""


CHARSET_RE = re.compile(r'<meta[^>]+charset[^>]*>', re.I)
HEAD_RE = re.compile(r'<head[^>]*>', re.I)
TITLE_RE = re.compile(r'<title>(.*?)</title>', re.I | re.S)
DESC_RE = re.compile(r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']', re.I | re.S)
CANON_RE = re.compile(r'<link\s+rel=["\']canonical["\']\s+href=["\'](.*?)["\']', re.I)
ROBOTS_RE = re.compile(r'<meta[^>]+name=["\']robots["\'][^>]*content=["\']([^"\']*)', re.I)
FOOTNAV_RE = re.compile(r'<nav\s+aria-label=["\']Footer["\']\s*>.*?</nav>', re.I | re.S)
HEADER_RE = re.compile(r'<header[^>]*>', re.I)
# The tool list comes from tools.py: the header menu below and the home
# page cards (home_cards) are both generated from it, so a new tool is one
# edit there plus its translations (lang.js label, lang-new.js card copy).
TOOLS = [(t['href'], t['menu']) for t in TOOL_DATA]
GUIDES_RE = re.compile(r'<a[^>]*class="hdr-guides"[^>]*>.*?</a>', re.I | re.S)
NAV_RE = re.compile(r'<nav class="ll-nav"[^>]*>[\s\S]*?</nav>', re.I)
WRAP_START = '<div class="ll-hdr-end">'
WRAP_END = '</div><!-- ll:nav:end -->'
WRAP_END_RE = re.compile(r'</div>\s*<!-- ll:nav:end -->\s*\Z')


CARD_A = ('<a href="%s" style="display:block;background:var(--card);'
          'border:1px solid var(--line);border-radius:12px;padding:.8rem 1rem;'
          'margin-top:.5rem;color:var(--fg)"><b>%s</b><br>'
          '<span style="color:var(--mut)">%s</span></a>')
# The home page's tool cards run from the "More free word tools" heading to the
# guides heading. They are rebuilt from tools.py on every run, so the cards and
# the header menu cannot list different tools.
HOME_TOOLS_RE = re.compile(
    r'(<section id="ll-tools"[^>]*>\s*<h2[^>]*>More free word tools</h2>)'
    r'.*?(<h2[^>]*>Guides and word lists</h2>)', re.S)


def home_cards():
    """The home page tool cards, from the header menu's list."""
    return ''.join(CARD_A % (escape(t['href'], quote=True),
                             escape(t['card'][0]), escape(t['card'][1]))
                   for t in TOOL_DATA if t['card'])


def nav_html(labels=None, prefix='', lang=None, guides_href=None):
    """The header tools dropdown and the Guides link beside it.

    A <details> disclosure of real links, like the language switcher, so it
    opens, closes and navigates without JavaScript and every tool stays
    crawlable. `labels` is a C[code] entry when the labels should be baked in
    (static pages); without it the markup is English and lang.js relabels it.
    """
    labels = labels or {}
    tools = labels.get('tools') or 'Tools'
    guides = labels.get('guides') or 'Guides'
    all_label = labels.get('all') or 'Tools & Guides'
    names = labels.get('toolNames') or {}
    q = '?lang=' + lang if lang and lang != 'en' else ''
    out = ['<nav class="ll-nav" aria-label="%s">' % escape(all_label, quote=True),
           '<details class="ll-tools">'
           '<summary><span class="ll-lbl">%s</span>'
           '<span class="ll-arrow" aria-hidden="true"></span></summary>'
           '<div class="ll-tools-menu" role="group" aria-label="%s">'
           % (escape(tools), escape(tools, quote=True))]
    for href, name in TOOLS:
        out.append('<a href="%s%s%s" data-nolang="1" data-tool="%s">%s</a>'
                   % (prefix, href, q, escape(href, quote=True),
                      escape(names.get(href) or name)))
    gh = guides_href if guides_href is not None else prefix + 'guides.html'
    out.append('</div></details>')
    out.append('<a class="hdr-guides" href="%s" data-nolang="1" '
               'aria-label="%s">%s</a>'
               % (gh, escape(all_label, quote=True), escape(guides)))
    out.append('</nav>')
    return ''.join(out)


def header_bounds(t):
    m = HEADER_RE.search(t)
    if not m:
        return None
    end = t.find('</header>', m.end())
    if end < 0:
        return None
    return m, end


def unwrap_header(t):
    """Undo an earlier run before rebuilding the header.

    The right-hand block always runs from the end of the brand link to
    </header>, so it is removed positionally: a nested regex would stop at the
    first inner </div> and split the menu open.
    """
    b = header_bounds(t)
    if not b:
        return t
    m, end = b
    head = t[m.start():end]
    i = head.find('</a>')
    if i >= 0:
        rest = head[i + 4:].lstrip()
        if rest.startswith(WRAP_START):
            rest = WRAP_END_RE.sub('', rest[len(WRAP_START):])
            head = head[:i + 4] + rest
    head = NAV_RE.sub('', head)
    head = GUIDES_RE.sub('', head)
    return t[:m.start()] + head + t[end:]


def wrap_header(t):
    """Group the controls so the tools menu, the language switcher and the
    theme button stay together and never strand one of them on its own row."""
    b = header_bounds(t)
    if not b:
        return t
    m, end = b
    head = t[m.start():end]
    i = head.find('</a>')
    if i < 0:
        return t
    head = head[:i + 4] + WRAP_START + head[i + 4:] + WRAP_END
    return t[:m.start()] + head + t[end:]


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


def add_goatcounter(t):
    """The GoatCounter loader, exactly once, just before </head>.

    Idempotent: a page that already carries the loader is left alone, so a
    re-run or a second generator pass cannot add it twice.
    """
    if 'letterloom.goatcounter.com' in t or '</head>' not in t:
        return t
    return t.replace('</head>', '\n' + GOATCOUNTER + '\n</head>', 1)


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
    t = unwrap_header(t)
    # drop a switcher left by an earlier run (the old pill bar too)
    t = re.sub(r'<nav class="ll-tabs"[\s\S]*?</nav>', '', t)
    t = re.sub(r'<details class="ll-lang">[\s\S]*?</details>', '', t)
    m = HEADER_RE.search(t)
    if not m:
        return t
    end = t.find('</header>', m.end())
    if end < 0:
        return t
    # The tools menu sits directly beside the language switcher, both of them
    # just before the theme toggle: brand, tools, guides, language, theme.
    th = re.search(r'<button[^>]*id="th"', t[m.end():end])
    pos = m.end() + th.start() if th else end
    return wrap_header(t[:pos] + nav_html() + lang_html(path) + t[pos:])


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


def social_row(canon, title, label='Share'):
    """A share row for the page, under the footer nav.

    The labels are English in the markup and relabelled per language by
    lang.js (chrome().share), exactly like the footer links. The row is fenced
    by markers so a re-run replaces it instead of stacking copies.
    """
    u, t = quote(canon, safe=''), quote(title, safe='')
    out = []
    for net, tpl in SOCIAL:
        href = tpl.replace('{u}', u).replace('{t}', t)
        ext = '' if href.startswith('mailto:') else ' target="_blank"'
        out.append('<a href="%s" data-net="%s" rel="noopener"%s>%s</a>'
                   % (escape(href, quote=True), escape(net, quote=True), ext, net))
    return ('<!-- ll:social:start --><nav class="ft-social" aria-label="%s">'
            '<span class="ft-social-label">%s</span>%s</nav>'
            '<!-- ll:social:end -->'
            % (escape(label, quote=True), escape(label), ''.join(out)))


def process(path):
    with open(path, encoding='utf-8', newline='') as f:
        t = f.read()
    orig = t
    pid = page_id_for(path)
    t = strip_head_block(t)

    # Google-certified consent loader: first script in the head, before any
    # Google tag. Added once, so a template that omits it is still safe.
    if 'src="/gfc-consent.js"' not in t:
        cm = CHARSET_RE.search(t)
        if cm:
            t = (t[:cm.start()] + '<script src="/gfc-consent.js"></script>'
                 + t[cm.start():])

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

    # footer nav, then the share row (always rebuilt, never accumulated)
    t = SOCIAL_RE.sub('', t)
    if FOOTNAV_RE.search(t):
        cm2, tm2 = CANON_RE.search(t), TITLE_RE.search(t)
        page_canon = cm2.group(1).strip() if cm2 else BASE
        page_title = (re.sub(r'<[^>]+>', '', tm2.group(1)).strip() if tm2 else SITE)
        page_title = page_title.replace(' | LetterLoom', '').strip() or SITE
        t = FOOTNAV_RE.sub(canonical_footer() + social_row(page_canon, page_title),
                           t, count=1)

    # home page tool cards, from the same list as the header menu
    if pid == 'home':
        t = HOME_TOOLS_RE.sub(
            lambda m: m.group(1) + home_cards() + m.group(2), t, count=1)

    # language tab bar (real links, no JS needed) and hreflang for translated pages
    t = add_alternates(t, path)
    t = add_lang(t, path)

    # pageview counter, last in the head, once per page
    t = add_goatcounter(t)

    # language module (the home-page bundle must load first so lang.js can merge it)
    if 'lang.js' not in t:
        t = t.replace('</body>', '<script src="lang.js" defer></script></body>', 1)
    if pid == 'home' and 'lang-home.js' not in t:
        t = t.replace('<script src="lang.js" defer></script>',
                      '<script src="lang-home.js" defer></script>'
                      '<script src="lang.js" defer></script>', 1)
    # card copy added after the dictionaries were written
    if pid == 'home' and 'lang-new.js' not in t:
        t = t.replace('<script src="lang-home.js" defer></script>',
                      '<script src="lang-home.js" defer></script>'
                      '<script src="lang-new.js" defer></script>', 1)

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
            consent=t.count('src="/gfc-consent.js"'),
            canon=bool(CANON_RE.search(t)),
            og=t.count('og:title'),
            schemas=t.count('application/ld+json'),
            ogurl=bool(re.search(r'property=["\']og:url["\']', t)),
            lang='lang.js' in t,
            foot='aria-label="Footer"' in t and 'cookies.html' in t,
            gc=goatcounter_problem(t),
            claim=claim_problem(t),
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
            gc = goatcounter_problem(t)
            if gc:
                probs.append(gc)
            claim = claim_problem(t)
            if claim:
                probs.append(claim)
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
        gfc = open('gfc-consent.js', encoding='utf-8').read() if os.path.exists('gfc-consent.js') else ''
        if gfc.count("gtag('consent', 'default'") != 2:
            bad.append('gfc-consent.js: expected two consent defaults')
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
            if r['ads'] or r['script']:
                probs.append('google tag on noindex page')
        elif r['file'] != '404.html':
            if r['ads'] != 1:
                probs.append(f"adsense={r['ads']}")
            if r['script'] != 1:
                probs.append(f"adsScript={r['script']}")
            if r['consent'] != 1:
                probs.append(f"gfcConsent={r['consent']}")
        if r['file'] != '404.html' and not r['canon']:
            probs.append('no canonical')
        if r['file'] != '404.html' and r['og'] != 1:
            probs.append(f"og={r['og']}")
        if r['file'] != '404.html' and not r['ogurl']:
            probs.append('no og:url')
        if r['file'] != '404.html' and not r['schemas']:
            probs.append('no json-ld')
        if r['gc']:
            probs.append(r['gc'])
        if r['claim']:
            probs.append(r['claim'])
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
