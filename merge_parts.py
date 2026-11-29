"""Merge i18n/parts/<code>.json page fragments into i18n/content/<code>.json.

The content files are the single source of truth the builders read; the parts
exist so a page can be written without rewriting a whole 25 KB dictionary. Each
part is a dict of pages that is deep-merged over the content file, then removed.

    python merge_parts.py
"""
import glob
import json
import os

D = os.path.dirname(os.path.abspath(__file__))
os.chdir(D)


def main():
    parts = sorted(glob.glob(os.path.join('i18n', 'parts', '*.json')))
    if not parts:
        print('no parts to merge')
        return 0
    for path in parts:
        code = os.path.basename(path)[:-5]
        target = os.path.join('i18n', 'content', code + '.json')
        with open(path, encoding='utf-8') as f:
            add = json.load(f)
        data = {}
        if os.path.exists(target):
            with open(target, encoding='utf-8') as f:
                data = json.load(f)
        for slug, page in add.items():
            data[slug] = page
        with open(target, 'w', encoding='utf-8', newline='') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write('\n')
        os.remove(path)
        print('%-24s pages=%d' % (code + '.json', len(data)))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
