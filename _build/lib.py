"""Shared page builder for the generated guide pages.

Each page module in _build/pages/ supplies metadata and a body template.
Citations are written as [[source_key]] and numbered automatically in order
of first use; the sources list at the foot of the page is generated from
_build/data/sources.json, so a source is defined once for every page.
"""
import html
import json
import os
import re

import photos
from icons import GUIDE_ICONS, icon

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://commercialevs.co.uk'


def load(name):
    with open(os.path.join(ROOT, 'data', name), encoding='utf-8') as f:
        return json.load(f)


CSS_VERSION = 13  # bump when css/site.css changes; build.py writes it into every page

NAV = [('/electric-vans-uk/', 'Vans'), ('/cheapest-electric-vans-uk/', 'Cheapest'),
       ('/charging-an-electric-van/', 'Charging'), ('/diesel-vs-electric-vans/', 'Diesel vs electric'),
       ('/commercial-electric-vehicles-uk/', 'Grants &amp; rules'), ('/electric-trucks-uk/', 'Trucks'),
       ('/electric-van-batteries/', 'Batteries'), ('/electric-van-fleets-uk/', 'Fleets')]

LOWEST_PRICE = f"£{min(v['price_from'] for v in load('vans.json')['vans'] if 'price_from' in v):,}"

# Every guide, for the guide cards (homepage, domain for sale, 404) and the footer.
# (href, card title, card description, short footer label, group)
GUIDES = [
    ('/electric-vans-uk/', 'Electric vans compared', 'Range, payload and price for the main UK models', 'Electric vans compared', 'vans'),
    ('/small-electric-vans-compared/', 'Small electric vans head to head', 'E-Transit Courier vs Combo Electric vs Kangoo E-Tech vs Kia PV5', 'Small vans compared', 'vans'),
    ('/medium-electric-vans-compared/', 'Medium electric vans head to head', 'E-Transit Custom vs ID. Buzz Cargo vs Kia PV5 vs Vivaro Electric', 'Medium vans compared', 'vans'),
    ('/cheapest-electric-vans-uk/', 'Cheapest electric vans', f'New electric vans ranked by price after the grant, from {LOWEST_PRICE} plus VAT', 'Cheapest electric vans', 'vans'),
    ('/plug-in-hybrid-vans-uk/', 'Plug-in hybrid vans', 'Caddy eHybrid, Transit Connect, Transporter and Transit Custom PHEV: range, grants and tax', 'Plug-in hybrid vans', 'vans'),
    ('/cargo-bikes-for-business/', 'Cargo bikes for business', 'E-cargo bike rules, costs and funding, and cargo bikes vs vans for last-mile delivery', 'Cargo bikes for business', 'vans'),
    ('/charging-an-electric-van/', 'Charging an electric van', 'How long it takes, what it costs, and chargers for home and depot', 'Charging an electric van', 'costs'),
    ('/diesel-vs-electric-vans/', 'Diesel vs electric vans', 'Running cost calculator, cost per mile, tax, ULEZ and when new diesel vans end', 'Diesel vs electric vans', 'costs'),
    ('/clean-air-zones-vans/', 'Clean air zones and ULEZ for vans', 'Daily charges, hours and yearly costs in every UK zone, and what electric vans pay', 'Clean air zones and ULEZ', 'costs'),
    ('/commercial-electric-vehicles-uk/', 'Grants, tax and rules', 'The plug-in van grant, the ZEV mandate and driving a heavier electric van on a car licence', 'Grants, tax and rules', 'costs'),
    ('/electric-trucks-uk/', 'Electric trucks and HGVs', 'The 2026 truck grant, models and range, and when new diesel lorries end', 'Electric trucks and HGVs', 'more'),
    ('/electric-van-batteries/', 'Who makes electric van batteries?', 'CATL, LG and more: the battery in each van, LFP vs NMC and prices', 'Electric van batteries', 'more'),
    ('/electric-van-fleets-uk/', "The UK's biggest electric van fleets", 'Royal Mail, Openreach, DPD, Tesco and more, and the vans they use', 'Electric van fleets', 'more'),
]
GROUPS = [('vans', 'Choose a van'), ('costs', 'Costs, grants and rules'), ('more', 'Trucks, batteries and fleets')]
SALE_PAGE = '/domain-for-sale/'
BRAND_MARK = ('<svg class="brand-mark" viewBox="0 0 32 32" width="30" height="30" aria-hidden="true" focusable="false">'
              '<rect width="32" height="32" rx="8" fill="currentColor"/><path d="M18 4 8 18h7l-2 10 11-15h-7z" fill="#06210f"/></svg>')


SOURCES = load('sources.json')


def nav(current):
    out = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == current else ''
        out.append(f'        <a href="{href}"{cur}>{label}</a>')
    return '\n'.join(out)


# Shared page parts. Generated pages get them from page(); build.py copies them
# into the hand-written pages between <!-- partial:NAME --> markers.

def assets_html():
    return (f'  <link rel="preload" href="/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
            f'  <link href="/css/site.css?v={CSS_VERSION}" rel="stylesheet">')


def header_html(current):
    strip = ''
    if current != SALE_PAGE:
        strip = ('  <div class="sale-strip"><div class="wrap"><p><span class="sale-long">CommercialEVs.co.uk and CommercialEV.co.uk are for sale as a pair.</span>'
                 '<span class="sale-short">This domain is for sale.</span> <a href="/domain-for-sale/">Make an offer</a></p></div></div>\n')
    return (f'  <a class="skip-link" href="#main">Skip to content</a>\n{strip}'
            f'  <header class="site-header">\n'
            f'    <div class="wrap site-header-inner">\n'
            f'      <a class="brand" href="/">{BRAND_MARK}<span class="brand-name">CommercialEVs<span class="tld">.co.uk</span></span></a>\n'
            f'      <nav class="site-nav" aria-label="Main">\n{nav(current)}\n      </nav>\n'
            f'    </div>\n'
            f'  </header>')


def footer_html():
    cols = []
    for key, label in GROUPS:
        items = '\n'.join(f'          <li><a href="{h}">{short}</a></li>' for h, _, _, short, g in GUIDES if g == key)
        cols.append(f'      <nav class="footer-col" aria-label="{label}">\n        <p class="footer-title">{label}</p>\n        <ul>\n{items}\n        </ul>\n      </nav>')
    return ('  <footer class="site-footer">\n'
            '    <div class="wrap footer-grid">\n'
            '      <div class="footer-about">\n'
            f'        <a class="brand" href="/">{BRAND_MARK}<span class="brand-name">CommercialEVs<span class="tld">.co.uk</span></span></a>\n'
            "        <p>Plain, sourced guides to electric vans, trucks and charging for UK businesses. We're not paid by any manufacturer or dealer.</p>\n"
            '      </div>\n'
            + '\n'.join(cols) + '\n'
            '      <nav class="footer-col" aria-label="This site">\n'
            '        <p class="footer-title">This site</p>\n'
            '        <ul>\n'
            '          <li><a href="/about/">About and how we check facts</a></li>\n'
            '          <li><a href="/privacy/">Privacy</a></li>\n'
            '          <li><a href="/domain-for-sale/">Domain for sale</a></li>\n'
            '          <li class="cookie-settings" hidden><button type="button" data-cookie-settings>Cookie settings</button></li>\n'
            '        </ul>\n'
            '      </nav>\n'
            '    </div>\n'
            '    <div class="wrap footer-base">\n'
            '      <p>CommercialEV.co.uk &amp; CommercialEVs.co.uk are offered for sale as domain names only.</p>\n'
            "      <p>We aren't responsible for the content of <a href=\"/about/#external-links\">external websites</a> linked from this site.</p>\n"
            '    </div>\n'
            '  </footer>')


def guide_card(h, t, d, indent):
    return (f'{indent}<a href="{h}"><span class="guide-icon">{icon(GUIDE_ICONS[h])}</span>'
            f'<strong>{t}</strong><span class="guide-desc">{d}</span></a>')


def guide_cards(indent='      '):
    return '\n'.join(guide_card(h, t, d, indent) for h, t, d, _, _ in GUIDES)


def guides_html(kind):
    if kind == 'flat':
        return f'      <nav class="guides" aria-label="Guides">\n{guide_cards("        ")}\n      </nav>'
    out = []
    for key, label in GROUPS:
        cards = '\n'.join(guide_card(h, t, d, '            ') for h, t, d, _, g in GUIDES if g == key)
        out.append(f'        <div class="guide-group">\n          <h3>{label}</h3>\n          <nav class="guides" aria-label="{label}">\n{cards}\n          </nav>\n        </div>')
    return '\n'.join(out)


THEME_COLOR = ('  <meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">\n'
               '  <meta name="theme-color" content="#0b1310" media="(prefers-color-scheme: dark)">')


def source_html(key):
    s = SOURCES[key]
    links = []
    for site, url, official in s['links']:
        rel = 'noopener' if official else 'nofollow noopener'
        links.append(f'<a href="{url}" rel="{rel}" target="_blank">{site}</a>')
    return s['label'] + ': ' + '; '.join(links)


def cite(body):
    """Replace [[key]] with numbered links in order of first use; return body and sources list HTML."""
    order = []

    def rep(m):
        k = m.group(1)
        if k not in SOURCES:
            raise KeyError(f'unknown source {k}')
        if k not in order:
            order.append(k)
        n = order.index(k) + 1
        return f'<a href="#s{n}">[{n}]</a>'

    body = re.sub(r'\[\[(\w+)\]\]', rep, body)
    lis = '\n'.join(f'      <li id="s{i + 1}">{source_html(k)}</li>' for i, k in enumerate(order))
    return body, lis


def refs(keys):
    """Citation markers for a list of source keys, e.g. '[[a]] [[b]]'."""
    return ' '.join(f'[[{k}]]' for k in keys)


def bar_chart(cid, title, sub, groups, note='', legend=None, scale=None):
    """A ranked bar list (name, bar, figure per row) drawn in HTML, so it follows the
    site's light/dark theme and reflows on phones. groups: [(heading or None,
    [(name, value, label, muted)])]. Bars share one scale from zero; muted rows
    are context (grey). legend: [(label, muted)] when rows mix the two."""
    top = scale or max(v for _, rows in groups for _, v, _, _ in rows)
    out = [f'    <figure class="barchart" id="{cid}" aria-labelledby="{cid}-title">',
           f'      <figcaption><strong class="barchart-title" id="{cid}-title">{title}</strong>'
           + (f'<span class="barchart-sub">{sub}</span>' if sub else '') + '</figcaption>']
    if legend:
        out.append('      <ul class="barchart-legend">' + ''.join(
            f'<li><span class="swatch{" is-muted" if m else ""}" aria-hidden="true"></span>{t}</li>' for t, m in legend) + '</ul>')
    for heading, rows in groups:
        if heading:
            out.append(f'      <p class="barchart-group">{heading}</p>')
        out.append('      <ol class="bars">')
        for name, value, label, muted in rows:
            f = max(value / top, 0.004)
            out.append(f'        <li><span class="bar-name">{name}</span><span class="bar-track">'
                       f'<span class="bar{" is-muted" if muted else ""}" style="--f:{f:.3f}" aria-hidden="true"></span>'
                       f'<span class="bar-value">{label}</span></span></li>')
        out.append('      </ol>')
    if note:
        out.append(f'      <p class="barchart-note">{note}</p>')
    out.append('    </figure>')
    return '\n'.join(out)


def page(slug, title, desc, og_desc, crumb, h1, published, modified, body, extra_graph=None):
    url = f'{SITE}/{slug}/'
    body = re.sub(r' *\{\{photo:([a-z-]+)\}\}', lambda m: photos.figure(m.group(1)), body)
    body, lis = cite(body)
    og = photos.OG[slug]
    og_url, og_alt = f'{SITE}/img/photos/{og}-og.jpg', html.escape(photos.PHOTOS[og]['alt'])
    jt = title.replace('"', '\\"')
    jd = desc.replace('"', '\\"')
    extra = ''
    if extra_graph:
        extra = ''.join(',\n      ' + json.dumps(g, ensure_ascii=False) for g in extra_graph)
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <!-- Generated by _build/build.py from _build/pages/{slug.replace('-', '_')}.py. Edit the source, not this file. -->
  <title>{html.escape(title, quote=False)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{url}">
  <meta name="robots" content="index, follow, max-image-preview:large">
{THEME_COLOR}

  <meta property="og:type" content="article">
  <meta property="og:site_name" content="CommercialEVs.co.uk">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(og_desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{og_url}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{og_alt}">
  <meta property="og:locale" content="en_GB">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/img/apple-touch-icon.png">

  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "Article",
        "@id": "{url}#article",
        "headline": "{jt}",
        "description": "{jd}",
        "datePublished": "{published}",
        "dateModified": "{modified}",
        "inLanguage": "en-GB",
        "image": "{og_url}",
        "mainEntityOfPage": "{url}",
        "author": {{ "@type": "Organization", "@id": "{SITE}/#organization", "name": "CommercialEVs.co.uk", "url": "{SITE}/", "logo": "{SITE}/img/logo.png" }},
        "publisher": {{ "@type": "Organization", "@id": "{SITE}/#organization", "name": "CommercialEVs.co.uk", "url": "{SITE}/", "logo": "{SITE}/img/logo.png" }},
        "isPartOf": {{ "@type": "WebSite", "name": "CommercialEVs.co.uk", "url": "{SITE}/" }}
      }},
      {{
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "Commercial EVs", "item": "{SITE}/" }},
          {{ "@type": "ListItem", "position": 2, "name": "{crumb}", "item": "{url}" }}
        ]
      }}{extra}
    ]
  }}
  </script>

  <!-- Analytics load only after the visitor accepts cookies: see /js/consent.js -->
  <script src="/js/consent.js?v=1" defer></script>

{assets_html()}
</head>
<body>
{header_html('/' + slug + '/')}

  <main id="main" class="doc">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Commercial EVs</a> / {crumb}</nav>

    <h1>{h1}</h1>
{body.rstrip()}

    <h2 id="sources">Sources</h2>
    <ol class="sources">
{lis}
    </ol>
  </main>

{footer_html()}
</body>
</html>
'''
