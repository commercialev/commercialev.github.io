#!/usr/bin/env python3
"""Build the generated guide pages from _build/pages/*.py and _build/data/*.json,
and copy the shared header, footer, assets and guide cards into the hand-written
pages between their <!-- partial:NAME --> markers.

    python3 _build/build.py           write the pages
    python3 _build/build.py --check   fail if any committed page differs from a fresh build
"""
import difflib
import glob
import importlib
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_ROOT = os.path.dirname(ROOT)
sys.path.insert(0, ROOT)

import lib  # noqa: E402
import photos  # noqa: E402


PARTIAL_RE = re.compile(r'<!-- partial:([a-z-]+) -->\n(?:.*?\n)?([ ]*)<!-- /partial:\1 -->', re.S)


def cost_per_mile_chart(text):
    """Chart for /diesel-vs-electric-vans/#costs, drawn from that page's own cost table,
    so the monthly price update changes both."""
    table = re.search(r'<caption>Fuel and charging cost per mile.*?</tbody>', text, re.S).group(0)
    rows = []
    for name, per_mile in re.findall(r'<tr><td>([^<]+)</td><td>.*?</td><td>([^<]+)</td><td>[^<]+</td></tr>', table):
        nums = [int(n) for n in re.findall(r'\d+', per_mile)]
        label = per_mile.replace('p&ndash;', '&ndash;')
        rows.append((name, max(nums), label, name.startswith('Diesel')))
    rows.sort(key=lambda r: -r[1])
    return lib.bar_chart('chart-cost-per-mile', 'Cost per mile: diesel vs electric van',
                         'Ford Transit Custom diesel vs E-Transit Custom, pence per mile including VAT', [(None, rows)],
                         'Prices, dates and sources are in the table below.', legend=[('Electric', False), ('Diesel', True)])


def cost_calculator(text):
    """Running cost calculator for /diesel-vs-electric-vans/#calculator. Its starting figures come from that
    page's cost table and the note under it, so the monthly price update changes them too."""
    def price(row):
        return re.search(rf'<tr><td>{row}</td><td>([\d.]+)p a ', text).group(1)
    mpg = re.search(r'([\d.]+) mpg for the', text).group(1)
    efficiency = re.search(r'([\d.]+) miles per kWh for the', text).group(1)
    fields = [('miles', 'Miles a year', '10000', 1, 200000, 'numeric'),
              ('share', 'Charging done at home or depot, %', '100', 0, 100, 'numeric'),
              ('diesel', 'Diesel price, pence a litre', price('Diesel'), 1, 1000, 'decimal'),
              ('mpg', 'Diesel van, miles per gallon', mpg, 1, 200, 'decimal'),
              ('home', 'Home or depot electricity, pence a kWh', price('Electric, home, standard tariff'), 0, 500, 'decimal'),
              ('rapid', 'Public charging, pence a kWh', price('Electric, public rapid charger'), 0, 500, 'decimal'),
              ('efficiency', 'Electric van, miles per kWh', efficiency, 0.5, 10, 'decimal')]
    rows = '\n'.join(f'          <div class="field"><label for="cost-{n}">{label}</label>'
                     f'<input id="cost-{n}" name="{n}" type="text" inputmode="{mode}" autocomplete="off" value="{v}" data-min="{lo}" data-max="{hi}"></div>'
                     for n, label, v, lo, hi, mode in fields)
    return f'''    <section class="calculator" id="cost-calculator" aria-label="Running cost calculator" hidden>
      <form id="cost-form" novalidate>
        <div class="form-grid">
{rows}
        </div>
        <p class="calc-actions"><button type="reset" class="calc-reset">Reset to our figures</button></p>
      </form>
      <p id="cost-error" class="form-status is-error" role="alert" hidden>Check the boxes outlined in orange: each needs a number, and most must be above zero.</p>
      <div id="cost-result" class="calc-result" role="status">
        <p class="calc-verdict" id="cost-out-verdict"></p>
        <dl>
          <div><dt>Diesel, a year</dt><dd><strong id="cost-out-diesel"></strong> <span id="cost-out-diesel-mile"></span></dd></div>
          <div><dt>Electric, a year</dt><dd><strong id="cost-out-electric"></strong> <span id="cost-out-electric-mile"></span></dd></div>
        </dl>
      </div>
    </section>
    <script src="/js/cost-calculator.js?v=1" defer></script>'''


def partials(path, text=''):
    """Shared parts for a hand-written page; path is relative to the site root."""
    current = '/' + path[:-len('index.html')] if path.endswith('index.html') else '/' + path
    parts = {'theme': lib.THEME_COLOR, 'assets': lib.assets_html(), 'header': lib.header_html(current),
             'footer': lib.footer_html(), 'guides-grouped': lib.guides_html('grouped'), 'guides-flat': lib.guides_html('flat')}
    if '<!-- partial:chart-cost-per-mile -->' in text:
        parts['chart-cost-per-mile'] = cost_per_mile_chart(text)
    if '<!-- partial:cost-calculator -->' in text:
        parts['cost-calculator'] = cost_calculator(text)
    for key in re.findall(r'<!-- partial:photo-([a-z-]+) -->', text):
        parts['photo-' + key] = photos.figure(key)
    return parts


def sync_partials(text, parts):
    def rep(m):
        return f'<!-- partial:{m.group(1)} -->\n{parts[m.group(1)]}\n{m.group(2)}<!-- /partial:{m.group(1)} -->'
    return PARTIAL_RE.sub(rep, text)


def emit(check, path, label, html, stale):
    old = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
    if check:
        if old != html:
            stale.append(label)
            diff = difflib.unified_diff(old.splitlines(), html.splitlines(), f'{label} (committed)', f'{label} (built)', lineterm='', n=0)
            print('\n'.join(list(diff)[:20]))
    else:
        os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(('updated ' if old != html else 'unchanged ') + label)


def main():
    check = '--check' in sys.argv
    data = {'vans': lib.load('vans.json')['vans'], 'zones': lib.load('zones.json')}
    stale = []
    generated = set()
    for name in sorted(os.listdir(os.path.join(ROOT, 'pages'))):
        if not name.endswith('.py') or name.startswith('_'):
            continue
        mod = importlib.import_module('pages.' + name[:-3])
        slug, html = mod.build(data)
        generated.add(slug + '/index.html')
        emit(check, os.path.join(SITE_ROOT, slug, 'index.html'), slug, html, stale)
    os.chdir(SITE_ROOT)
    for path in ['index.html', '404.html'] + sorted(glob.glob('*/index.html')):
        if path in generated or path.startswith('_'):
            continue
        text = open(path, encoding='utf-8').read()
        if '<!-- partial:' in text:
            emit(check, path, path, sync_partials(text, partials(path, text)), stale)
    if check:
        if stale:
            print('Out of date: ' + ', '.join(stale) + '. Run python3 _build/build.py')
            sys.exit(1)
        print('All generated pages match a fresh build.')


if __name__ == '__main__':
    main()
