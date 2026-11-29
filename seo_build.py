"""LetterLoom post-processor.

Run AFTER build_pages.py (which regenerates the word-list pages and now emits
this same head block itself, then calls this script). Build order: BUILD.md.

    python seo_build.py           # patch every .html file
    python seo_build.py --audit   # report only, change nothing

It is idempotent: the block it inserts is wrapped in markers and replaced on
every run, so re-running never duplicates tags.

What it does to every .html file
  1. Consent Mode defaults (denied for the EEA/UK/CH region list, then a
     global granted default) BEFORE any Google script.
  2. <meta name="google-adsense-account"> plus the AdSense loader, exactly once.
  3. A tiny synchronous language bootstrap that reads ?lang= before paint.
  4. Open Graph + Twitter card tags derived from the page's own title,
     description and canonical (skipped when the page already has them).
  5. A consistent footer nav (About, Contact, Privacy, Cookie Policy, Terms).
  6. <script src="lang.js" defer>.
  7. Removal of the retired custom consent banner (consent.js).
"""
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

# Pages that carry a real translation of their visible content (see lang.js).
TRANSLATED = {'home'}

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


def head_block(page_id):
    regions = ','.join('"%s"' % r for r in REGIONS)
    gate = '1' if page_id in TRANSLATED else '0'
    return f"""{START}
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',region:[{regions}]}});
gtag('consent','default',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}});
</script>
<meta name="google-adsense-account" content="{PUB}">
<script async src="{ADSENSE_SRC}" crossorigin="anonymous"></script>
<script>
(function(){{try{{
var d=document.documentElement,LANGS=['en','nl','es'],q=new URLSearchParams(location.search).get('lang');
var l=(q||'').toLowerCase().slice(0,2);
if(LANGS.indexOf(l)<0&&((q||'').toLowerCase().slice(0,2)!=='en'))l='en';
d.lang=l;d.setAttribute('data-lang',l);d.setAttribute('data-page','{page_id}');
if(l!=='en'&&'{gate}'==='1')d.setAttribute('data-gate','1');
window.__llLang=l;
setTimeout(function(){{document.documentElement.removeAttribute('data-gate');if(document.body)document.body.classList.add('ll-ready');}},2500);
}}catch(e){{}}}})();
</script>{END}"""


CHARSET_RE = re.compile(r'<meta[^>]+charset[^>]*>', re.I)
HEAD_RE = re.compile(r'<head[^>]*>', re.I)
TITLE_RE = re.compile(r'<title>(.*?)</title>', re.I | re.S)
DESC_RE = re.compile(r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']', re.I | re.S)
CANON_RE = re.compile(r'<link\s+rel=["\']canonical["\']\s+href=["\'](.*?)["\']', re.I)
FOOTNAV_RE = re.compile(r'<nav\s+aria-label=["\']Footer["\']\s*>.*?</nav>', re.I | re.S)


def page_id_for(path):
    name = os.path.basename(path)
    if name in ('index.html',):
        return 'home'
    return name[:-5]


def strip_head_block(t):
    t = re.sub(re.escape(START) + r'.*?' + re.escape(END), '', t, flags=re.S)
    # older single-line injections
    t = re.sub(r'<meta name="google-adsense-account"[^>]*>\s*', '', t)
    t = re.sub(r'<script async src="https://pagead2\.googlesyndication\.com[^"]*"[^>]*>\s*</script>\s*', '', t)
    return t


def add_og(t, title, desc, canon):
    if re.search(r'property=["\']og:title["\']', t, re.I):
        return t
    kind = 'article' if not canon.endswith('/') else 'website'
    block = (
        f'<meta property="og:type" content="{kind}">'
        f'<meta property="og:site_name" content="{SITE}">'
        f'<meta property="og:title" content="{escape(title, quote=True)}">'
        f'<meta property="og:description" content="{escape(desc, quote=True)}">'
        f'<meta property="og:url" content="{escape(canon, quote=True)}">'
        f'<meta property="og:image" content="{OG_IMAGE}">'
        f'<meta property="og:image:width" content="1200">'
        f'<meta property="og:image:height" content="630">'
        f'<meta name="twitter:card" content="summary_large_image">'
        f'<meta name="twitter:title" content="{escape(title, quote=True)}">'
        f'<meta name="twitter:description" content="{escape(desc, quote=True)}">'
        f'<meta name="twitter:image" content="{OG_IMAGE}">'
    )
    return t.replace('</head>', block + '</head>', 1)


def canonical_footer():
    links = ''.join(f'<a href="{h}">{n}</a>' for h, n in FOOTER_LINKS)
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
    block = head_block(pid)
    m = CHARSET_RE.search(t)
    if m:
        pos = m.end()
    else:
        m = HEAD_RE.search(t)
        if not m:
            return orig, 'no <head>'
        pos = m.end()
    t = t[:pos] + '\n' + block + '\n' + re.sub(r'\A\s*', '', t[pos:])

    # Open Graph / Twitter
    tm, dm, cm = TITLE_RE.search(t), DESC_RE.search(t), CANON_RE.search(t)
    if tm and dm and cm:
        t = add_og(t, re.sub(r'<[^>]+>', '', tm.group(1)).strip(),
                   re.sub(r'<[^>]+>', '', dm.group(1)).strip(), cm.group(1).strip())

    # footer nav
    if FOOTNAV_RE.search(t):
        t = FOOTNAV_RE.sub(canonical_footer(), t, count=1)

    # language module
    if 'lang.js' not in t:
        t = t.replace('</body>', '<script src="lang.js" defer></script></body>', 1)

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
            ads=t.count('google-adsense-account'),
            script=t.count('pagead2.googlesyndication.com'),
            consent=t.count("gtag('consent'"),
            canon=bool(CANON_RE.search(t)),
            og=t.count('og:title'),
            lang='lang.js' in t,
            foot='aria-label="Footer"' in t and 'cookies.html' in t,
        ))
    return rows


def main():
    if '--audit' in sys.argv:
        rows = audit()
        bad = collections_bad(rows)
        for r in bad:
            print(r)
        print(f'\n{len(rows)} pages; {len(bad)} with issues')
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
