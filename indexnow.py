"""Submit LetterLoom URLs to IndexNow.

Bing, Yahoo (via Bing), Yandex, Seznam, Naver and other participating engines
accept a single POST here instead of waiting for a recrawl.

Setup (already done in the repo): a key file named <key>.txt sits next to the
site's pages, holding the key itself. Browsers and crawlers can read it at
https://burrell001-max.github.io/LetterLoom/<key>.txt

Usage
    python indexnow.py                   # every URL in sitemap.xml
    python indexnow.py about.html ...    # only the pages you changed

GitHub Pages serves project sites from a sub-path, so the key is not at the
host root (burrell001-max.github.io/<key>.txt). The keyLocation field below
tells the engines where it actually is. If a particular engine rejects the
sub-path, verify the host in Bing Webmaster Tools and use its URL submission
API instead; the sitemap reference in robots.txt covers discovery either way.
"""
import glob
import json
import os
import re
import sys
import urllib.error
import urllib.request

BASE = 'https://burrell001-max.github.io/LetterLoom/'
HOST = 'burrell001-max.github.io'
ENDPOINT = 'https://api.indexnow.org/indexnow'


def key_path():
    keys = [p for p in glob.glob('*.txt') if re.fullmatch(r'[0-9a-f]{32}', p[:-4])]
    if not keys:
        raise SystemExit('No IndexNow key file (<32 hex chars>.txt) in this folder.')
    return keys[0]


def sitemap_urls():
    with open('sitemap.xml', encoding='utf-8') as f:
        return re.findall(r'<loc>(.*?)</loc>', f.read())


def main():
    keyfile = key_path()
    key = keyfile[:-4]
    args = [a for a in sys.argv[1:] if not a.startswith('-')]
    if args:
        urls = [a if a.startswith('http') else BASE + a.lstrip('/') for a in args]
    else:
        urls = sitemap_urls()
    payload = {
        'host': HOST,
        'key': key,
        'keyLocation': BASE + keyfile,
        'urlList': urls,
    }
    body = json.dumps(payload).encode()
    req = urllib.request.Request(
        ENDPOINT, data=body,
        headers={'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f'IndexNow: HTTP {resp.status} for {len(urls)} URLs')
            return 0
    except urllib.error.HTTPError as e:
        print(f'IndexNow: HTTP {e.code} {e.reason}')
        print(e.read().decode(errors='replace')[:500])
        return 1
    except OSError as e:
        print(f'IndexNow: could not reach {ENDPOINT}: {e}')
        return 1


if __name__ == '__main__':
    sys.exit(main())
