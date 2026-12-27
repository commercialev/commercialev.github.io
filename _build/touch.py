#!/usr/bin/env python3
"""Set a page's date everywhere it's kept: its "Updated" line, dateModified and sitemap.xml.

    python3 _build/touch.py 2026-12-27 diesel-vs-electric-vans about home
"""
import datetime
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_ROOT = os.path.dirname(ROOT)


def sub(path, *rules):
    text = open(path, encoding='utf-8').read()
    for pattern, new in rules:
        text = re.sub(pattern, lambda m: m.group(1) + new, text, count=1)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


day = datetime.date.fromisoformat(sys.argv[1])
iso, words = day.isoformat(), f'{day.day} {day:%B %Y}'
for slug in sys.argv[2:]:
    slug = '' if slug == 'home' else slug.strip('/') + '/'
    source = os.path.join(ROOT, 'pages', slug.strip('/').replace('-', '_') + '.py')
    page = source if slug and os.path.exists(source) else os.path.join(SITE_ROOT, slug, 'index.html')
    sub(page, (r'(Updated )\d{1,2} [A-Z][a-z]+ \d{4}', words), (r'("dateModified": ")[\d-]+', iso), (r"('modified': ')[\d-]+", iso))
    sub(os.path.join(SITE_ROOT, 'sitemap.xml'), (rf'(<loc>https://commercialevs\.co\.uk/{re.escape(slug)}</loc>\s*<lastmod>)[\d-]+', iso))
    print(f'{slug or "home"}: {iso}')
print('Now run build.py and check.py.')
