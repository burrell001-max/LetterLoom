"""Verify internal links, image alt text, sitemap entries and robots.txt."""
import os
import re
import glob
from urllib.parse import urlparse, unquote

files = {f for f in os.listdir('.')}
pages = sorted(glob.glob('*.html'))
bad_links = []
no_alt = []
imgs = 0
seen_links = 0

for p in pages:
    with open(p, encoding='utf-8') as f:
        t = f.read()
    for href in re.findall(r'href="([^"]+)"', t):
        if re.match(r'^(https?:|mailto:|tel:|#|javascript:|data:)', href):
            continue
        seen_links += 1
        path = unquote(href.split('?')[0].split('#')[0])
        if not path or path in ('./', '/'):
            continue
        if path.endswith('/'):
            target = path.strip('/') + '/index.html'
        else:
            target = path
        if target not in files and path not in files:
            bad_links.append(f'{p} -> {href}')
    for tag in re.findall(r'<img[^>]*>', t):
        imgs += 1
        if 'alt=' not in tag:
            no_alt.append(f'{p}: {tag[:80]}')

sm = open('sitemap.xml', encoding='utf-8').read()
locs = re.findall(r'<loc>(.*?)</loc>', sm)
missing = []
for u in locs:
    path = urlparse(u).path.replace('/LetterLoom/', '')
    if path in ('', 'LetterLoom/'):
        continue
    if path.endswith('/'):
        path += 'index.html'
    if path not in files:
        missing.append(u)

indexable = [p for p in pages if 'name="robots" content="noindex' not in open(p, encoding='utf-8').read()
             and not p.startswith('google')]
not_listed = [p for p in indexable if p != '404.html'
              and p not in ' '.join(locs)]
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
