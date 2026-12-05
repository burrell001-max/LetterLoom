"""Generate static localized home pages at /es/, /fr/, ... /ar/.

Each page is fully rendered HTML (copy, FAQ, cards, metadata and JSON-LD), with
a self-referencing canonical, hreflang for all twelve languages plus x-default,
and a language dropdown of directory links, so no JavaScript is needed to see or
change the language.

Translations come from the same dictionaries lang.js uses (via i18n/extract.js),
so there is one source of truth. Run after seo_build.py:

    python build_i18n.py
"""
import html
import json
import os
import re
import subprocess
import sys

import seo_build

BASE = 'https://burrell001-max.github.io/LetterLoom/'
LANGS = [('en', 'English'), ('es', 'Español'), ('fr', 'Français'),
         ('de', 'Deutsch'), ('pt', 'Português'), ('it', 'Italiano'),
         ('nl', 'Nederlands'), ('zh', '中文（简体）'), ('ja', '日本語'),
         ('ko', '한국어'), ('hi', 'हिन्दी'), ('ar', 'العربية')]
CODES = [c for c, _ in LANGS if c != 'en']
FOOT_ORDER = ['guides.html', 'about.html', 'contact.html', 'word-lists.html',
              'credits.html', 'privacy.html', 'cookies.html', 'terms.html']
RTL = {'ar'}




def cards(items):
    return ''.join(
        '<a href="%s" style="display:block;background:var(--card);border:1px solid var(--line);'
        'border-radius:12px;padding:.8rem 1rem;margin-top:.5rem;color:var(--fg)"><b>%s</b><br>'
        '<span style="color:var(--mut)">%s</span></a>' % (h, t, s) for h, t, s in items)


def lang_dd(code, d):
    """The header language dropdown, matching seo_build.lang_html() but with the
    page's own language on the button and marked as current."""
    label = dict(LANGS)[code]
    lab = html.escape(d['switchLabel'])
    out = ['<details class="ll-lang">',
           '<summary><span class="ll-sr">' + lab + '</span>'
           '<span class="ll-cur" lang="' + code + '">' + label + '</span>'
           '<span class="ll-arrow" aria-hidden="true"></span></summary>',
           '<nav class="ll-lang-menu" aria-label="' + lab + '">']
    for c, name in LANGS:
        href = './' if c == 'en' else f'{c}/'
        cur = ' aria-current="true"' if c == code else ''
        out.append(f'<a href="{href}" hreflang="{c}" lang="{c}"{cur}>{name}</a>')
    out.append('</nav></details>')
    return ''.join(out)


def alternates():
    out = []
    for c, _ in LANGS:
        out.append(f'<link rel="alternate" hreflang="{c}" href="{BASE if c == "en" else BASE + c + "/"}" data-ll-hreflang="1">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}" data-ll-hreflang="1">')
    return ''.join(out)


def schema(code, canon, d):
    g = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'WebSite', 'name': 'LetterLoom', 'url': BASE, 'inLanguage': code},
            {'@type': 'WebApplication', 'name': 'LetterLoom', 'url': canon,
             'applicationCategory': 'GameApplication', 'operatingSystem': 'Any',
             'browserRequirements': 'Requires JavaScript',
             'description': d['desc'], 'inLanguage': code,
             'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}},
            {'@type': 'FAQPage', 'inLanguage': code,
             'mainEntity': [{'@type': 'Question', 'name': q,
                             'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                            for q, a in d['faq']]},
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(g, ensure_ascii=False) + '</script>'


def section(t, sid, inner):
    pat = re.compile(r'<section id="' + sid + r'"([^>]*)>[\s\S]*?</section>')
    return pat.sub(lambda m: f'<section id="{sid}"{m.group(1)}>' + inner + '</section>', t, count=1)


def build(code, d, chrome, src, solver):
    canon = BASE + code + '/'
    t = src

    # 1. every relative URL (markup and the solver's fetch calls) resolves
    #    against the site root thanks to <base>
    t = t.replace('<meta charset="utf-8">', '<meta charset="utf-8"><base href="../">', 1)

    # 2. document language, direction and the JS hint
    t = t.replace('<html lang="en">',
                  f'<html lang="{code}"' + (' dir="rtl"' if code in RTL else '') +
                  ' data-static="1">', 1)

    # 3. replace the detection bootstrap with a fixed language for this page
    boot = re.compile(r'<script>\s*\(function\(\)\{try\{[\s\S]*?ll-lang[\s\S]*?\}\)\(\);\s*</script>')
    t = boot.sub("<script>window.__llLang='%s';document.documentElement.setAttribute('data-page','home');"
                 "try{localStorage.setItem('ll-lang','%s')}catch(e){}</script>" % (code, code), t, count=1)

    # 4. metadata
    t = re.sub(r'<title>.*?</title>', '<title>' + html.escape(d['title']) + '</title>', t, count=1)
    t = re.sub(r'(<meta name="description" content=")[^"]*(")',
               lambda m: m.group(1) + html.escape(d['desc'], quote=True) + m.group(2), t, count=1)
    t = re.sub(r'(<link rel="canonical" href=")[^"]*(")',
               lambda m: m.group(1) + canon + m.group(2), t, count=1)
    t = re.sub(r'<link[^>]*data-ll-hreflang="1"[^>]*>', '', t)
    t = re.sub(r'(<link rel="canonical" href="[^"]*">)', r'\1' + alternates(), t, count=1)
    t = re.sub(r'(<meta property="og:title" content=")[^"]*(")',
               lambda m: m.group(1) + html.escape(d['title'], quote=True) + m.group(2), t, count=1)
    t = re.sub(r'(<meta property="og:description" content=")[^"]*(")',
               lambda m: m.group(1) + html.escape(d['desc'], quote=True) + m.group(2), t, count=1)
    t = re.sub(r'(<meta property="og:url" content=")[^"]*(")',
               lambda m: m.group(1) + canon + m.group(2), t, count=1)
    t = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")',
               lambda m: m.group(1) + html.escape(d['title'], quote=True) + m.group(2), t, count=1)
    t = re.sub(r'(<meta name="twitter:description" content=")[^"]*(")',
               lambda m: m.group(1) + html.escape(d['desc'], quote=True) + m.group(2), t, count=1)

    # 5. structured data
    t = re.sub(r'<script type="application/ld\+json">[\s\S]*?</script>',
               schema(code, canon, d), t, count=1)

    # 6. language dropdown, and the tools menu that sits beside it
    t = re.sub(r'<details class="ll-lang">[\s\S]*?</details>', lang_dd(code, d), t, count=1)
    t = re.sub(r'<nav class="ll-nav"[^>]*>[\s\S]*?</nav>',
               lambda m: seo_build.nav_html(dict(chrome, all=chrome['foot'][0])),
               t, count=1)

    # 7. visible copy
    t = re.sub(r'(<h1 id="ll-h1"[^>]*>)[\s\S]*?(</h1>)',
               lambda m: m.group(1) + d['h1'] + m.group(2), t, count=1)
    t = re.sub(r'(<p id="ll-sub"[^>]*>)[\s\S]*?(</p>)',
               lambda m: m.group(1) + d['sub'] + m.group(2), t, count=1)
    t = section(t, 'll-prose', d['prose'])
    t = section(t, 'll-tools',
                '<h2 class="text-lg font-bold" style="color:var(--fg)">' + d['toolsTitle'] + '</h2>' +
                cards(d['tools']) +
                '<h2 class="text-lg font-bold" style="color:var(--fg);margin-top:1.5rem">' +
                d['guidesTitle'] + '</h2>' + cards(d['guides']))
    t = section(t, 'll-faq',
                '<h2 class="text-lg font-bold" style="color:var(--fg)">' + d['faqTitle'] + '</h2>' +
                ''.join('<details><summary>%s</summary><p style="color:var(--mut)">%s</p></details>' % (q, a)
                        for q, a in d['faq']))

    # 8. footer, controls and labels
    foot = ' '.join(f'<a href="{h}">{chrome["foot"][i]}</a>' for i, h in enumerate(FOOT_ORDER))
    t = re.sub(r'<footer class="ft">[\s\S]*?</footer>',
               '<footer class="ft"><nav aria-label="' + chrome['nav'] + '">' + foot + '</nav>' +
               seo_build.social_row(canon, d['title'], chrome.get('share', 'Share')) +
               '<p style="margin-top:.6rem">&copy; 2026 LetterLoom. ' + d['foot'] + '</p></footer>', t, count=1)
    t = t.replace('aria-label="Toggle dark mode">Theme</button>',
                  'aria-label="' + chrome['themeLabel'] + '">' + chrome['theme'] + '</button>', 1)
    ui = d['ui']
    t = t.replace('placeholder="LETTERS"', 'placeholder="' + ui['LETTERS'] + '"', 1)
    t = t.replace('aria-label="Your letters"', 'aria-label="' + ui['LETTERS'] + '"', 1)
    t = t.replace('sm:col-span-4">Word list<select', 'sm:col-span-4">' + ui['Word list'] + '<select', 1)
    for val in ('0', '1', '2'):
        t = re.sub(r'(<option value="' + val + r'">)[^<]*',
                   lambda m: m.group(1) + html.escape(
                       [ui['Full list (ENABLE, about 168,000 words)'],
                        ui['Everyday words (common words only, smaller list)'],
                        ui['UK spellings added (ENABLE plus British spellings)']][int(val)], quote=False), t, count=1)
    t = t.replace('">Starts with<input', '">' + ui['Starts with'] + '<input', 1)
    t = t.replace('">Ends with<input', '">' + ui['Ends with'] + '<input', 1)
    t = t.replace('">Contains<input', '">' + ui['Contains'] + '<input', 1)
    t = t.replace(' Use all letters</label>', ' ' + ui['Use all letters'] + '</label>', 1)

    # 9. the solver writes its own labels at runtime, so hand the script a
    #    dictionary of them (keys are the English source strings) and localise
    #    the few labels that are baked into the markup
    blob = json.dumps(solver, ensure_ascii=False).replace('</', '<\\/')
    t = re.sub(r'<script>(\s*)const \$=',
               lambda m: '<script>window.__llSolverT=' + blob + ';</script><script>' + m.group(1) + 'const $=',
               t, count=1)
    t = t.replace('>Loading dictionary…</p>',
                  '>' + solver['Loading dictionary…'] + '</p>', 1)
    t = t.replace('>Definition</p>', '>' + solver['Definition'] + '</p>', 1)
    t = t.replace('aria-label="Close">Close</button>',
                  'aria-label="' + solver['Close'] + '">' + solver['Close'] + '</button>', 1)
    t = t.replace('aria-label="Clear letters" title="Clear"',
                  'aria-label="' + solver['Clear letters'] + '" title="' + solver['Clear'] + '"', 1)
    for key in ('Sort', 'Game', 'Word length', 'Word details'):
        t = t.replace('aria-label="' + key + '"', 'aria-label="' + solver[key] + '"', 1)

    # 10. the page is already in its language, but lang.js still runs so
    #     every internal link keeps ?lang= and the dropdown stays in sync
    t = re.sub(r'<script src="lang-home\.js" defer></script>', '', t)

    return t


def main():
    try:
        raw = subprocess.run(['node', 'i18n/extract.js'], capture_output=True, text=True,
                             encoding='utf-8', check=True).stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        print('could not read translations:', exc)
        return 1
    data = json.loads(raw)
    T, C = data['T'], data['C']
    with open(os.path.join('i18n', 'solver.json'), encoding='utf-8') as f:
        SOLVER = json.load(f)
    with open('index.html', encoding='utf-8', newline='') as f:
        src = f.read()

    for code in CODES:
        if code not in T:
            print('missing dictionary for', code)
            return 1
        page = build(code, T[code], C[code], src, SOLVER[code])
        outdir = code
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, 'index.html'), 'w', encoding='utf-8', newline='') as f:
            f.write(page)
        canon = BASE + code + '/'
        checks = [
            ('lang', f'<html lang="{code}"' in page),
            ('canonical', f'<link rel="canonical" href="{canon}">' in page),
            ('hreflang', page.count('data-ll-hreflang="1"') == len(LANGS) + 1),
            ('switcher', page.count('class="ll-lang"') == 1
                         and f'hreflang="{code}" lang="{code}" aria-current="true"' in page
                         and 'hreflang="zh" lang="zh"' in page
                         and 'hreflang="hi" lang="hi"' in page),
            ('no ?lang in menu', '?lang=' not in page.split('</nav>')[0]),
            ('title', html.escape(T[code]['title']) in page),
            ('labels', C[code]['nav'] in page and C[code]['themeLabel'] in page
                       and SOLVER[code]['Definition'] in page),
            ('solver', page.count('window.__llSolverT=') == 1
                       and SOLVER[code]['Show more'] in page
                       and SOLVER[code]['{n} letters'] in page
                       and SOLVER[code]['Points'] in page),
        ]
        bad = [n for n, ok in checks if not ok]
        print(f'{code}: {"ok" if not bad else "ISSUES " + ",".join(bad)}')

    print(f'{len(CODES)} localized home pages written')
    return 0


if __name__ == '__main__':
    sys.exit(main())
