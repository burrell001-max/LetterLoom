"""Verify internal links, image alt text, sitemap entries and robots.txt.

Walks the whole site, including the localized home pages in /es/, /fr/ ... so a
link like ../guides.html from a subdirectory is resolved correctly.
"""
import os
import posixpath
import re
from urllib.parse import urlparse, unquote

files = set()
pages = []
for dirpath, dirnames, filenames in os.walk('.'):
    dirnames[:] = [d for d in dirnames if not d.startswith('.')]
    for fn in filenames:
        rel = posixpath.normpath(posixpath.join(dirpath, fn)).replace('\\', '/')
        while rel.startswith('./'):
            rel = rel[2:]
        files.add(rel)
        if fn.endswith('.html'):
            pages.append(rel)
pages.sort()

bad_links = []
no_alt = []
imgs = 0
seen_links = 0
SKIP = re.compile(r'^(https?:|mailto:|tel:|#|javascript:|data:|//)')

for p in pages:
    with open(p, encoding='utf-8') as f:
        t = f.read()
    basedir = posixpath.dirname(p)
    base = re.search(r'<base href="([^"]+)"', t)
    if base:
        basedir = posixpath.normpath(posixpath.join(basedir, base.group(1)))
        if basedir == '.':
            basedir = ''
    scan = re.sub(r'<base[^>]*>', '', t)
    for href in re.findall(r'href="([^"]+)"', scan):
        if SKIP.match(href):
            continue
        seen_links += 1
        path = unquote(href.split('?')[0].split('#')[0])
        if not path:
            continue
        target = posixpath.normpath(posixpath.join(basedir, path))
        if path.endswith('/') or target == '.':
            target = posixpath.normpath(posixpath.join(target, 'index.html'))
        if target not in files:
            bad_links.append(f'{p} -> {href}')
    for tag in re.findall(r'<img[^>]*>', t):
        imgs += 1
        if 'alt=' not in tag:
            no_alt.append(f'{p}: {tag[:80]}')

sm = open('sitemap.xml', encoding='utf-8').read()
locs = re.findall(r'<loc>(.*?)</loc>', sm)


def loc_path(u):
    path = urlparse(u).path
    if path.startswith('/LetterLoom/'):
        path = path[len('/LetterLoom/'):]
    path = path.lstrip('/')
    if path == '' or path.endswith('/'):
        path += 'index.html'
    return path


missing = [u for u in locs if loc_path(u) not in files and loc_path(u) != 'index.html']

indexable = [p for p in pages if 'name="robots" content="noindex' not in open(p, encoding='utf-8').read()
             and not os.path.basename(p).startswith('google')]
locset = {loc_path(u) for u in locs}
not_listed = [p for p in indexable if p != '404.html' and p not in locset]
missing_lastmod = [u for u in locs] if '<lastmod>' not in sm else []

print(f'pages={len(pages)} internal_links={seen_links} images={imgs}')
print(f'broken_internal_links={len(bad_links)}')
for b in bad_links[:15]:
    print('  ', b)
print(f'images_without_alt={len(no_alt)}')
for b in no_alt[:10]:
    print('  ', b)
print(f'sitemap_urls={len(locs)} sitemap_missing_files={len(missing)}')
for m in missing[:10]:
    print('  ', m)
print(f'indexable_pages_not_in_sitemap={len(not_listed)}')
for m in not_listed[:15]:
    print('  ', m)
print('robots.txt:'); print(open('robots.txt').read().strip())
