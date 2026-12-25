"""Render the localized copies of the informational pages.

Source of truth for the prose is i18n/content/<code>.json; the footer labels,
the switcher label and the trademark disclaimer come from the same dictionaries
build_i18n.py uses, so a language is never half-labelled.

For every translated page this writes <code>/<slug>.html with:

  - <html lang="xx"> and dir="rtl" where the language needs it
  - a translated title, description, Open Graph and Twitter block
  - a self-referencing canonical and a full hreflang cluster
  - JSON-LD (WebPage + BreadcrumbList) in the page's language
  - the translated copy, links rewritten to the localized equivalents where
    they exist and to the English page (with ?lang=) where they do not
  - the language dropdown pointing at the same page in each language

It also writes i18n/localized.json, the manifest build_pages.py and seo_build.py
read: {slug: [codes]}. Run before build_pages.py so the sitemap includes these
URLs:

    python build_i18n_pages.py
"""
import html
import json
import os
import re
import subprocess
import sys

import seo_build

BASE = 'https://letterloom.work/'
LANGS = [('en', 'English'), ('es', 'Español'), ('fr', 'Français'),
         ('de', 'Deutsch'), ('pt', 'Português'), ('it', 'Italiano'),
         ('nl', 'Nederlands'), ('zh', '中文（简体）'), ('ja', '日本語'),
         ('ko', '한국어'), ('hi', 'हिन्दी'), ('ar', 'العربية')]
RTL = {'ar'}
# Info pages render first, then whatever else the content files carry. A page
# only exists in a language when its dictionary has it, so adding a guide means
# adding its slug to each i18n/content/<code>.json.
INFO_SLUGS = ['privacy', 'cookies', 'terms', 'about', 'contact']
GUIDE_SLUGS = ['guides', 'two-letter-words-by-game', 'bingo-stems',
               'best-wordle-starting-words', 'scrabble-hooks',
               'wordle-letter-frequency', 'scrabble-tile-values-explained',
               'how-to-unscramble-letters', 'words-with-no-vowels',
               'scrabble-blank-tile-strategy', 'spelling-bee-pangrams',
               'scrabble-strategy-guide', 'word-cookies-guide',
               'boggle-strategy', 'word-ladder-guide',
               'scrabble-scoring-mistakes', 'tile-bag-probability']
HOME = {'es': 'Inicio', 'fr': 'Accueil', 'de': 'Startseite', 'pt': 'Início',
        'it': 'Home', 'nl': 'Home', 'zh': '首页', 'ja': 'ホーム',
        'ko': '홈', 'hi': 'होम', 'ar': 'الرئيسية', 'en': 'Home'}
ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox="
        "'0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%23f2b544'"
        "%3E%3Ctext x='32' y='46' font-size='38' font-weight='800' "
        "text-anchor='middle' font-family='Arial' fill='%232a1d00'%3EL%3C/text"
        "%3E%3C/svg%3E")
THEME = ("<script>try{var t=localStorage.t;if(t=='d'||(!t&&matchMedia("
         "'(prefers-color-scheme:dark)').matches))document.documentElement."
         "classList.add('dark')}catch(e){}</script>")
FOOT_ORDER = ['guides.html', 'about.html', 'contact.html', 'word-lists.html',
              'credits.html', 'privacy.html', 'cookies.html', 'terms.html']
# Each translated guide is a short summary of the longer English article. The
# box at the top points the reader at the full guide, in the reader's own
# language: (label, sentence, link text).
FULL_GUIDE = {
    'es': ('Resumen breve',
           'Esta página es un resumen en español. La guía completa está en inglés:',
           'Leer la guía completa en inglés'),
    'fr': ('Résumé court',
           'Cette page est un résumé en français. Le guide complet est en anglais :',
           'Lire le guide complet en anglais'),
    'de': ('Kurze Zusammenfassung',
           'Diese Seite ist eine Zusammenfassung auf Deutsch. Der vollständige Ratgeber ist auf Englisch:',
           'Den vollständigen Ratgeber auf Englisch lesen'),
    'pt': ('Resumo curto',
           'Esta página é um resumo em português. O guia completo está em inglês:',
           'Ler o guia completo em inglês'),
    'it': ('Riassunto breve',
           'Questa pagina è un riassunto in italiano. La guida completa è in inglese:',
           'Leggi la guida completa in inglese'),
    'nl': ('Korte samenvatting',
           'Deze pagina is een samenvatting in het Nederlands. De volledige gids is in het Engels:',
           'Lees de volledige gids in het Engels'),
    'zh': ('简短摘要',
           '本页是中文摘要。完整指南为英文：',
           '阅读完整的英文指南'),
    'ja': ('短い要約',
           'このページは日本語の要約です。完全なガイドは英語にあります：',
           '英語の完全なガイドを読む'),
    'ko': ('짧은 요약',
           '이 페이지는 한국어 요약입니다. 전체 가이드는 영어로 있습니다:',
           '영어로 된 전체 가이드 읽기'),
    'hi': ('संक्षिप्त सारांश',
           'यह पृष्ठ हिंदी में एक सारांश है। पूरा गाइड अंग्रेज़ी में है:',
           'पूरा गाइड अंग्रेज़ी में पढ़ें'),
    'ar': ('ملخص قصير',
           'هذه الصفحة ملخص بالعربية. الدليل الكامل متوفر بالإنجليزية:',
           'اقرأ الدليل الكامل بالإنجليزية'),
}
ADS = ('<meta name="google-adsense-account" content="%s">\n'
       '<script async src="%s" crossorigin="anonymous"></script>\n'
       % (seo_build.PUB, seo_build.ADSENSE_SRC))


def load_content():
    out = {}
    for code, _ in LANGS:
        if code == 'en':
            continue
        path = os.path.join('i18n', 'content', code + '.json')
        if os.path.exists(path):
            with open(path, encoding='utf-8') as f:
                out[code] = json.load(f)
    return out


def chrome():
    """Footer labels, switcher label and disclaimer, from lang.js itself."""
    try:
        raw = subprocess.run(['node', 'i18n/extract.js'], capture_output=True,
                             text=True, encoding='utf-8', check=True).stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        print('could not read translations:', exc)
        raise SystemExit(1)
    data = json.loads(raw)
    return data['C'], data['T']


def css(slug):
    source = 'privacy.html' if kind(slug) == 'info' else 'guides.html'
    with open(source, encoding='utf-8') as f:
        blocks = re.findall(r'<style>(.*?)</style>', f.read(), re.S)
    sheet = blocks[-1]
    assert len(sheet) > 500 and '.ft' in sheet, 'info page stylesheet not found'
    return sheet


def page_slugs(content):
    """Info pages first, then guides in reading order, then anything new.

    Keys starting with an underscore (``_tools``) carry runtime dictionaries
    for the interactive tool pages and are not pages themselves.
    """
    present = {s for pages in content.values() for s in pages
               if not s.startswith('_')}
    order = INFO_SLUGS + GUIDE_SLUGS
    return [s for s in order if s in present] + sorted(present - set(order))


def manifest(content):
    out = {}
    for slug in page_slugs(content):
        codes = sorted(c for c in content if slug in content[c])
        if codes:
            out[slug] = codes
    return out


def kind(slug):
    if slug in INFO_SLUGS:
        return 'info'
    if slug == 'guides':
        return 'hub'
    return 'guide'


def target(href, code, loc):
    """A content link, pointed at the same language where that page exists."""
    if href.startswith(('http://', 'https://', 'mailto:', 'tel:', '#')):
        return href
    if href == '/':
        return './'
    if not href.startswith('/'):
        return href
    name = href[1:]
    slug = name[:-5] if name.endswith('.html') else name
    if code in loc.get(slug, []):
        return name                    # same directory as this page
    return '../' + name + '?lang=' + code


def inline(text, code, loc):
    text = re.sub(r'\[code\](.*?)\[/code\]', r'<code>\1</code>', text, flags=re.S)

    def anchor(m):
        label, href = m.group(1), target(m.group(2), code, loc)
        rel = ' rel="noopener"' if href.startswith('http') else ''
        return '<a href="%s"%s>%s</a>' % (href, rel, label)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', anchor, text)


def relink(out, code, loc):
    """Raw HTML anchors in translated prose are written for the English root.

    A relative `x.html` in a /xx/ page points at /xx/x.html, which does not
    exist, so it is pointed at the same-language page when there is one and at
    the English page with ?lang= otherwise. Markdown links already go through
    inline(); this is the same rule for anchors pasted straight into the copy.
    """
    def fix(m):
        href = m.group(1)
        if href.startswith(('../', '#', '?', 'http://', 'https://',
                           'mailto:', 'tel:', 'javascript:', 'data:')):
            return m.group(0)
        # target() takes a root-absolute path, with or without the leading /
        return '<a href="%s"' % target(href if href.startswith('/')
                                        else '/' + href, code, loc)
    return re.sub(r'<a\s+href="([^"]+)"', fix, out)


def switcher(code, slug, loc, label):
    out = ['<details class="ll-lang">',
           '<summary><span class="ll-sr">%s</span>' % html.escape(label),
           '<span class="ll-cur" lang="%s">%s</span>' % (code, dict(LANGS)[code]),
           '<span class="ll-arrow" aria-hidden="true"></span></summary>',
           '<nav class="ll-lang-menu" aria-label="%s">' % html.escape(label)]
    for c, name in LANGS:
        if c == code:
            href, cur = slug + '.html', ' aria-current="true"'
        elif c == 'en':
            href, cur = '../' + slug + '.html?lang=en', ''
        elif c in loc.get(slug, []):
            href, cur = '../' + c + '/' + slug + '.html', ''
        else:
            href, cur = '../' + c + '/', ''
        out.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>'
                   % (href, c, c, cur, name))
    out.append('</nav></details>')
    return ''.join(out)


def alternates(slug, loc):
    out = ['<link rel="alternate" hreflang="en" href="%s%s.html">' % (BASE, slug)]
    for c in loc.get(slug, []):
        out.append('<link rel="alternate" hreflang="%s" href="%s%s/%s.html">'
                   % (c, BASE, c, slug))
    out.append('<link rel="alternate" hreflang="x-default" href="%s%s.html">'
               % (BASE, slug))
    return ''.join(out)


def schema(code, canon, d, slug):
    site = {'@type': 'WebSite', 'name': 'LetterLoom', 'url': BASE}
    author = {'@type': 'Person', 'name': 'Kent Williams',
              'url': BASE + 'about.html'}
    if kind(slug) == 'guide':
        primary = {'@type': 'Article', 'headline': d['h1'],
                   'description': d['desc'], 'url': canon, 'inLanguage': code,
                   'author': author, 'image': BASE + 'og-image.png',
                   'dateModified': d.get('date', ''),
                   'isPartOf': {'@type': 'WebSite', 'name': 'LetterLoom',
                                'url': BASE}}
        primary = {k: v for k, v in primary.items() if v != ''}
    elif kind(slug) == 'hub':
        primary = {'@type': 'CollectionPage', 'name': d['h1'],
                   'description': d['desc'], 'url': canon, 'inLanguage': code,
                   'isPartOf': site, 'publisher': author}
    else:
        primary = {'@type': 'WebPage', 'name': d['h1'],
                   'description': d['desc'], 'url': canon, 'inLanguage': code,
                   'isPartOf': site, 'publisher': author}
    crumbs = [{'@type': 'ListItem', 'position': 1, 'name': HOME[code],
               'item': BASE + code + '/'}]
    if d.get('parent'):
        crumbs.append({'@type': 'ListItem', 'position': 2,
                       'name': d['parent']['label'],
                       'item': BASE + code + '/' + d['parent']['slug'] + '.html'})
    crumbs.append({'@type': 'ListItem', 'position': len(crumbs) + 1,
                   'name': d['h1'], 'item': canon})
    graph = [primary, {'@type': 'BreadcrumbList', 'itemListElement': crumbs}]
    if d.get('faq'):
        graph.append({'@type': 'FAQPage', 'inLanguage': code, 'mainEntity': [
            {'@type': 'Question', 'name': q,
             'acceptedAnswer': {'@type': 'Answer', 'text': a}}
            for q, a in d['faq']]})
    return ('<script type="application/ld+json">' +
            json.dumps({'@context': 'https://schema.org', '@graph': graph},
                       ensure_ascii=False).replace('</', '<\\/') + '</script>')


def blocks(d, code, loc):
    out = []
    for b in d['blocks']:
        if 'h2' in b:
            out.append('<h2>%s</h2>' % inline(b['h2'], code, loc))
        elif 'h3' in b:
            out.append('<h3>%s</h3>' % inline(b['h3'], code, loc))
        elif 'p' in b:
            out.append('<p>%s</p>' % inline(b['p'], code, loc))
        elif 'ul' in b:
            out.append('<ul>' + ''.join('<li>%s</li>' % inline(i, code, loc)
                                        for i in b['ul']) + '</ul>')
        elif 'lead' in b:
            out.append('<p class="lead">%s</p>' % inline(b['lead'], code, loc))
        elif 'table' in b:
            tb = b['table']
            out.append('<table><thead><tr>'
                       + ''.join('<th>%s</th>' % inline(h, code, loc)
                                 for h in tb['head'])
                       + '</tr></thead><tbody>'
                       + ''.join('<tr>' + ''.join('<td>%s</td>' % inline(c, code, loc)
                                                  for c in row) + '</tr>'
                                 for row in tb['rows'])
                       + '</tbody></table>')
        elif 'cards' in b:
            out.append('<div class="cards">' + ''.join(
                '<a class="cd" href="%s"><b>%s</b><span>%s</span></a>'
                % (target(h, code, loc), inline(lab, code, loc),
                   inline(txt, code, loc))
                for lab, h, txt in b['cards']) + '</div>')
        else:
            raise SystemExit('unknown block in %s: %r' % (d['h1'], b))
    return ''.join(out)


def render(code, slug, d, C, T, loc, sheet):
    canon = BASE + code + '/' + slug + '.html'
    lang = code
    main_tag = '<main>' if kind(slug) == 'info' else '<main class="pg">'
    # The header carries the tools menu and the hub link in this page's
    # language, with the language switcher beside them.
    hub_label = C[code]['foot'][0]
    guides_href = ('guides.html' if code in loc.get('guides', [])
                   else '../guides.html?lang=' + code)
    header = (
        '<div class="w"><header><a class="logo" href="./"><span class="tile">L</span>'
        'LetterLoom</a><div class="ll-hdr-end">'
        + seo_build.nav_html(dict(C[code], all=hub_label), prefix='../',
                             lang=code, guides_href=guides_href)
        + switcher(code, slug, loc, T[code].get('switchLabel', 'Language'))
        + '</div></header>\n' + main_tag)
    crumb = '<a href="./">%s</a>' % HOME.get(code, 'Home')
    if d.get('parent'):
        pslug = d['parent']['slug']
        crumb += (' / <a href="%s">%s</a>'
                  % (pslug + '.html' if code in loc.get(pslug, [])
                     else '../' + pslug + '.html?lang=' + code,
                     html.escape(d['parent']['label'])))
    crumb += ' / ' + html.escape(d['h1'])
    legal = ''
    if d.get('legal'):
        legal = ('<p class="mut" style="margin-top:.8rem;padding:.7rem .9rem;'
                 'border:1px solid var(--line);border-radius:10px">%s</p>'
                 % html.escape(d['legal']))
    full = ''
    if kind(slug) == 'guide' and code in FULL_GUIDE:
        label, sentence, link = FULL_GUIDE[code]
        full = ('<p class="mut" style="margin-top:.8rem;padding:.7rem .9rem;'
                'border:1px solid var(--line);border-radius:10px">'
                '<b>%s.</b> %s <a href="../%s.html">%s</a></p>'
                % (html.escape(label), html.escape(sentence), slug,
                   html.escape(link)))
    # Each footer link goes to the translated copy of *that* page when it exists.
    foot = ' '.join('<a href="%s">%s</a>'
                    % (c + '.html' if code in loc.get(c, []) else
                       '../' + c + '.html?lang=' + code, C[code]['foot'][i])
                    for i, c in enumerate([f[:-5] for f in FOOT_ORDER]))
    author_meta = ('<meta name="author" content="Kent Williams">\n'
                   if kind(slug) == 'guide' else '')
    doc = (
        '<!DOCTYPE html>\n<html lang="%s"%s><head>\n'
        '<script src="/gfc-consent.js"></script><meta charset="utf-8">\n%s\n%s'
        "<script>window.__llLang='%s';try{localStorage.setItem('ll-lang','%s')}catch(e){}"
        "document.documentElement.setAttribute('data-page','%s');"
        "document.documentElement.setAttribute('data-lang','%s');</script>\n"
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        '<title>%s</title>\n'
        '<meta name="description" content="%s">\n%s'
        '<link rel="canonical" href="%s">\n%s'
        '<meta name="robots" content="index,follow">\n'
        '<link rel="manifest" href="../manifest.webmanifest">\n'
        '<link rel="apple-touch-icon" href="../apple-touch-icon.png">\n'
        '<link rel="icon" href="%s">\n%s\n'
        '<meta property="og:type" content="article">\n'
        '<meta property="og:site_name" content="LetterLoom">\n'
        '<meta property="og:title" content="%s">\n'
        '<meta property="og:description" content="%s">\n'
        '<meta property="og:url" content="%s">\n'
        '<meta property="og:image" content="%sog-image.png">\n'
        '<meta property="og:image:width" content="1200">\n'
        '<meta property="og:image:height" content="630">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<meta name="twitter:title" content="%s">\n'
        '<meta name="twitter:description" content="%s">\n'
        '<meta name="twitter:image" content="%sog-image.png">\n'
        '%s\n%s\n<style>%s</style></head>\n'
        '<body>%s\n'
        '<p class="mut" style="margin-top:1.2rem">%s</p>'
        '<h1>%s</h1>\n%s%s%s%s\n</main>\n'
        '<footer class="ft"><nav aria-label="%s">%s</nav>'
        '%s<p style="margin-top:.6rem">&copy; 2026 LetterLoom. %s</p></footer></div>\n'
        '</body></html>\n'
        % (lang, ' dir="%s"' % ('rtl' if code in RTL else 'ltr'), seo_build.GTM,
           ADS, code, code, slug, code,
           html.escape(d['title']), html.escape(d['desc'], quote=True),
           author_meta, canon,
           alternates(slug, loc), ICON, THEME,
           html.escape(d['title'], quote=True), html.escape(d['desc'], quote=True),
           canon, BASE, html.escape(d['title'], quote=True),
           html.escape(d['desc'], quote=True), BASE,
           schema(code, canon, d, slug),
           seo_build.LANG_CSS + seo_build.DROPDOWN_JS, sheet,
           header, crumb, d['h1'],
           ('<p class="mut">%s</p>' % html.escape(d['updated'])) if d.get('updated') else '',
           legal, full, relink(blocks(d, code, loc), code, loc),
           html.escape(C[code]['nav']), foot,
           seo_build.social_row(canon, d['title'], C[code].get('share', 'Share')),
           T[code].get('foot', ''))
    )
    # pageview counter, once, just before the closing </head>
    doc = doc.replace('</head>', '\n' + seo_build.GOATCOUNTER + '\n</head>', 1)
    return doc


TOOL_PAGES = ['word-checker', 'wordle-solver', 'bingo-finder',
              'quordle-solver', 'spelling-bee-solver', 'daily-rack',
              'boggle-solver', 'word-ladder', 'scrabble-score-calculator',
              'tile-bag', 'letter-counter']


def inject_tools(content):
    """Write each tool page's runtime dictionary into the page itself.

    The tool pages are interactive apps whose scripts assume the site root, so
    they are not duplicated per language. Instead every language's copy of
    their prose travels with the page as window.__llPT and lang.js applies it.
    The block is fenced by markers so a rebuild replaces it instead of adding
    a second copy.
    """
    per = {}
    for code, pages in content.items():
        for slug, d in (pages.get('_tools') or {}).items():
            per.setdefault(slug, {})[code] = d
    done = []
    for slug in TOOL_PAGES:
        by = per.get(slug)
        path = slug + '.html'
        if not by or not os.path.exists(path):
            continue
        blob = json.dumps(by, ensure_ascii=False).replace('</', '<\\/')
        block = ('<!-- ll:tool:start --><script>window.__llPT=%s;</script>'
                 '<!-- ll:tool:end -->' % blob)
        with open(path, encoding='utf-8') as f:
            src = f.read()
        # A function replacement, not a string: re.sub would treat the
        # backslashes inside the JSON ("\\d" and friends) as escape syntax
        # and quietly collapse them, breaking every regex in the dictionary.
        src = re.sub(r'<!-- ll:tool:start -->.*?<!-- ll:tool:end -->',
                     lambda _m: block, src, flags=re.S)
        if 'll:tool:start' not in src:
            assert '</body>' in src, 'no body close in ' + path
            src = src.replace('</body>', block + '\n</body>')
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(src)
        done.append(slug)
    if done:
        print('tool dictionaries: %s' % ', '.join(done))
    return done


def main():
    content = load_content()
    loc = manifest(content)
    C, T = chrome()
    slugs = page_slugs(content)
    sheets = {k: css(s) for k in ('info', 'hub', 'guide') for s in slugs
              if kind(s) == k}
    os.makedirs('i18n', exist_ok=True)
    with open(os.path.join('i18n', 'localized.json'), 'w', encoding='utf-8') as f:
        json.dump(loc, f, ensure_ascii=False, indent=1, sort_keys=True)
    written = 0
    for code, pages in content.items():
        if code not in C or code not in T:
            print('no chrome dictionary for', code)
            return 1
        os.makedirs(code, exist_ok=True)
        for slug in slugs:
            if slug not in pages:
                continue
            d = pages[slug]
            page = render(code, slug, d, C, T, loc, sheets[kind(slug)])
            path = os.path.join(code, slug + '.html')
            with open(path, 'w', encoding='utf-8', newline='') as f:
                f.write(page)
            written += 1
            checks = [
                ('lang', '<html lang="%s"' % code in page),
                ('dir', ('dir="rtl"' in page) == (code in RTL)),
                ('canonical', '<link rel="canonical" href="%s%s/%s.html">'
                              % (BASE, code, slug) in page),
                ('hreflang', page.count('rel="alternate" hreflang=') ==
                             len(loc.get(slug, [])) + 2),
                ('switcher', page.count('class="ll-lang"') == 1
                             and 'aria-current="true"' in page),
                ('no notice', 'only available in English' not in page),
                ('json-ld', 'application/ld+json' in page),
                ('ads', page.count('pagead2.googlesyndication.com') == 1),
            ]
            bad = [n for n, ok in checks if not ok]
            print('%-30s %s' % (code + '/' + slug + '.html',
                                'ok' if not bad else 'ISSUES ' + ','.join(bad)))
    inject_tools(content)
    print('%d localized pages written; languages: %s'
          % (written, ', '.join(content)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
