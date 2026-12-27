#!/usr/bin/env python3
"""Site-wide checks for every page, generated or hand-written.

    python3 _build/check.py

Checks: JSON-LD parses; ids are unique; internal links, anchors and assets exist; citations
match the sources list and are numbered in order; tables are wrapped; every
photo shows its credit; every page uses the current stylesheet version and the same navigation; every
indexable page is in sitemap.xml; titles are 60 characters or fewer; generated
pages match a fresh build. SEO basics on every page: language, viewport, one h1
and no skipped heading levels, alt text; and on every indexable page: canonical,
robots, a unique description, social sharing tags, and an "Updated" line and
dateModified that agree with sitemap.xml.
"""
import datetime
import glob
import html
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_ROOT = os.path.dirname(ROOT)
sys.path.insert(0, ROOT)
import lib  # noqa: E402
import photos  # noqa: E402

os.chdir(SITE_ROOT)
pages = ['index.html', '404.html'] + sorted(p for p in glob.glob('*/index.html') if not p.startswith('_'))
ids = {p: set(re.findall(r'id="([^"]+)"', open(p, encoding='utf-8').read())) for p in pages}
sitemap = open('sitemap.xml', encoding='utf-8').read()
NOT_INDEXED = {'404.html', 'privacy/index.html'}
problems = []
descriptions = {}
SOCIAL = [('property', 'og:' + k) for k in ('type', 'title', 'description', 'url', 'image', 'image:width', 'image:height', 'image:alt')] + [('name', 'twitter:card')]


def meta(s, name, attr='name'):
    m = re.search(rf'<meta {attr}="{name}" content="([^"]*)"', s)
    return html.unescape(m.group(1)) if m else None


def target(url):
    url = url.split('#')[0].split('?')[0]
    if url.startswith(('/img/', '/css/', '/js/', '/fonts/', '/favicon')):
        return url[1:]
    return 'index.html' if url == '/' else url.strip('/') + '/index.html'


expected_nav = [(h, l.replace('&amp;', '&')) for h, l in lib.NAV]
for p in pages:
    s = open(p, encoding='utf-8').read()
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            json.loads(block)
        except ValueError as e:
            problems.append(f'{p}: JSON-LD does not parse ({e})')
    refs = re.findall(r'(?:href|src)="([^"]+)"', s)
    refs += [part.split()[0] for srcset in re.findall(r'srcset="([^"]+)"', s) for part in srcset.split(',')]
    refs += [u[len(lib.SITE):] for u in re.findall(r'<meta property="og:image" content="([^"]+)"', s)]
    for ref in refs:
        if ref.startswith('#'):
            if ref[1:] not in ids[p]:
                problems.append(f'{p}: missing anchor {ref}')
        elif ref.startswith('/') and not ref.startswith('//'):
            t = target(ref)
            if not os.path.exists(t):
                problems.append(f'{p}: broken link {ref}')
            elif '#' in ref and ref.split('#')[1] not in ids.get(t, set()):
                problems.append(f'{p}: missing anchor {ref}')
    all_ids = re.findall(r' id="([^"]+)"', s)
    if len(all_ids) != len(set(all_ids)):
        problems.append(f'{p}: duplicate ids {sorted({i for i in all_ids if all_ids.count(i) > 1})}')
    cited = set(re.findall(r'href="#s(\d+)"', s))
    listed = re.findall(r'<li id="s(\d+)"', s)
    if listed and cited != set(listed):
        problems.append(f'{p}: citations and sources differ {sorted(cited ^ set(listed))}')
    if listed and [int(x) for x in listed] != list(range(1, len(listed) + 1)):
        problems.append(f'{p}: sources not numbered 1..n')
    if s.count('<table') != s.count('<div class="table-wrap"><table'):
        problems.append(f'{p}: table without table-wrap')
    for fig in re.findall(r'<figure class="photo">.*?</figure>', s, re.S):
        pid = re.sub(r'-(?:lead|tall|card)-\d+$', '', re.search(r'/img/photos/([^."]+)\.webp', fig).group(1))
        if photos.credit(pid) not in fig:
            problems.append(f'{p}: photo {pid} has no credit')
    if s.count('/img/photos/') and len(re.findall(r'<img[^>]+/img/photos/', s)) != s.count('<figure class="photo">'):
        problems.append(f'{p}: photo outside a credited figure')
    if f'/css/site.css?v={lib.CSS_VERSION}"' not in s:
        problems.append(f'{p}: stylesheet version is not v={lib.CSS_VERSION}')
    nav = re.search(r'<nav class="site-nav".*?</nav>', s, re.S)
    if nav:
        found = [(h, html.unescape(l)) for h, l in re.findall(r'<a href="([^"]+)"[^>]*>([^<]+)</a>', nav.group(0))]
        if found != expected_nav:
            problems.append(f'{p}: navigation differs from lib.NAV')
    title = html.unescape(re.search(r'<title>(.*?)</title>', s).group(1))
    if len(title) > 60:
        problems.append(f'{p}: title is {len(title)} characters')
    if '<html lang="en-GB">' not in s or not meta(s, 'viewport'):
        problems.append(f'{p}: lang or viewport missing')
    levels = [int(n) for n in re.findall(r'<h([1-6])[ >]', s)]
    if levels.count(1) != 1 or any(b > a + 1 for a, b in zip(levels, levels[1:])):
        problems.append(f'{p}: needs exactly one h1 and no skipped heading levels {levels}')
    if any(' alt="' not in img for img in re.findall(r'<img[^>]*>', s)):
        problems.append(f'{p}: image without alt')
    if p not in NOT_INDEXED:
        url = lib.SITE + '/' + ('' if p == 'index.html' else p[:-len('index.html')])
        entry = re.search(rf'<loc>{re.escape(url)}</loc>\s*<lastmod>([^<]+)</lastmod>', sitemap)
        if not entry:
            problems.append(f'{p}: not in sitemap.xml')
        if f'<link rel="canonical" href="{url}">' not in s:
            problems.append(f'{p}: canonical is not {url}')
        if not (meta(s, 'robots') or '').startswith('index, follow'):
            problems.append(f'{p}: robots is not index, follow')
        desc = meta(s, 'description') or ''
        if not 70 <= len(desc) <= 160:
            problems.append(f'{p}: description is {len(desc)} characters')
        if desc in descriptions:
            problems.append(f'{p}: same description as {descriptions[desc]}')
        descriptions[desc] = p
        missing = [name for attr, name in SOCIAL if not meta(s, name, attr)]
        if missing:
            problems.append(f'{p}: missing {", ".join(missing)}')
        dates = {'sitemap lastmod': entry and entry.group(1)}
        modified = re.search(r'"dateModified": "([^"]+)"', s)
        updated = re.search(r'Updated (\d{1,2} [A-Z][a-z]+ \d{4})', s)
        if modified:
            dates['dateModified'] = modified.group(1)
        if updated:
            dates['Updated line'] = datetime.datetime.strptime(updated.group(1), '%d %B %Y').date().isoformat()
        if len(set(dates.values())) > 1:
            problems.append(f'{p}: dates disagree {dates}')

for p in ('index.html', 'cheapest-electric-vans-uk/index.html', 'electric-vans-uk/index.html', 'small-electric-vans-compared/index.html'):
    main = re.search(r'<main.*?</main>', open(p, encoding='utf-8').read(), re.S).group(0)
    if lib.LOWEST_PRICE not in re.sub(r'<nav.*?</nav>|<table.*?</table>|<figure.*?</figure>', '', main, flags=re.S):
        problems.append(f'{p}: text does not give the lowest van price in vans.json, {lib.LOWEST_PRICE}')

build = subprocess.run([sys.executable, os.path.join(ROOT, 'build.py'), '--check'], capture_output=True, text=True)
if build.returncode:
    problems.append('generated pages are out of date:\n' + build.stdout)

if problems:
    print('\n'.join(problems))
    sys.exit(1)
print(f'{len(pages)} pages checked, no problems.')
