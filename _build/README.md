# Page builder

GitHub Pages doesn't publish this folder (Jekyll skips folders that start with `_`).

Some guide pages are generated from templates and shared data, so a figure is
written once and every page that shows it stays in step. The rest are
hand-written HTML.

| Page | Built from |
|---|---|
| `/electric-vans-uk/` | `pages/electric_vans_uk.py` + `data/vans.json` |
| `/medium-electric-vans-compared/` | `pages/medium_electric_vans_compared.py` + `data/vans.json` |
| `/small-electric-vans-compared/` | `pages/small_electric_vans_compared.py` + `data/vans.json` |
| `/cheapest-electric-vans-uk/` | `pages/cheapest_electric_vans_uk.py` + `data/vans.json` |
| `/plug-in-hybrid-vans-uk/` | `pages/plug_in_hybrid_vans_uk.py` |
| `/cargo-bikes-for-business/` | `pages/cargo_bikes_for_business.py` |
| `/electric-van-batteries/` | `pages/electric_van_batteries.py` + `data/vans.json` |
| `/electric-trucks-uk/` | `pages/electric_trucks_uk.py` |
| `/clean-air-zones-vans/` | `pages/clean_air_zones_vans.py` + `data/zones.json` |

Generated pages carry a comment at the top saying so. Edit the source, not the HTML.

## Common jobs

```sh
python3 _build/build.py          # rebuild the generated pages
python3 _build/check.py          # check every page (links, citations, SEO tags, dates, sitemap, nav, stale builds)
python3 _build/touch.py 2026-12-27 about home   # set the date on pages you changed
```

- **Change a van figure:** edit `data/vans.json`, rebuild. Each figure is
  `{"v": "value", "src": ["source_key"]}`, and the tables on the vans,
  comparison and batteries pages all read it.
- **Update the ZEV sales chart:** edit `SALES` in `charts/zev_van_chart.py`,
  run it, then `node _build/charts/render.js` to redraw the PNGs. Update the
  alt text and figures on the grants page to match.
- **Change a zone's charge:** edit `data/zones.json`, rebuild. Yearly costs are
  worked out from `daily` x `days_per_year`.
- **Cite a source:** add it once to `data/sources.json`, then write
  `[[source_key]]` in a page template. Numbers and the sources list are
  generated in order of first use.
- **Change the stylesheet:** bump `CSS_VERSION` in `lib.py` and run
  `build.py`; it writes the new `?v=` number into every page.
- **Change the header, footer, navigation or guide cards:** edit them once in
  `lib.py` (`NAV`, `GUIDES`, `GROUPS`, `header_html()`, `footer_html()`) and
  run `build.py`. Generated pages get them from `page()`. Hand-written pages
  get them between `<!-- partial:NAME -->` and `<!-- /partial:NAME -->`
  markers (`theme`, `assets`, `header`, `footer`, `guides-grouped`,
  `guides-flat`, `chart-cost-per-mile`, `cost-calculator`, `photo-KEY`): never
  edit inside a marker, because `build.py` overwrites it and `check.py` fails
  until the page matches.
- **New guide:** add it to `GUIDES` in `lib.py` (it then appears in the
  homepage, domain for sale and 404 cards and the footer), give it an icon in
  `GUIDE_ICONS` in `icons.py` and, if it needs a top-level link, add it to `NAV`.
- **Photos:** `photos.py` holds each photo's alt text, author, licence and crop,
  and says which photos each page shows. Only add photos under CC BY, CC BY-SA or
  CC0, and check the photographer's own reuse terms on the file page too. Put the
  original in a folder as `<photo id>.jpg`, run `make_photos.py FOLDER` (needs
  Pillow, and every original, because it deletes crops no page uses), then
  `build.py`. Generated pages place a figure with `{{photo:KEY}}`; hand-written
  pages use `photo-KEY` partial markers. The credit line is added automatically
  and `check.py` fails without it.
- **Charts:** `lib.bar_chart()` draws a ranked bar list in HTML, so it
  follows the light or dark theme and its figures stay readable as text. The
  range, cheapest-van and clean-air-zone charts are built from `data/*.json`
  with the tables beside them. The cost-per-mile chart on
  `/diesel-vs-electric-vans/` sits between `chart-cost-per-mile` partial
  markers and is drawn from that page's own cost table, so updating the table
  and running `build.py` updates the chart.
- **Running cost calculator:** `/js/cost-calculator.js` on
  `/diesel-vs-electric-vans/#calculator`. `build.py` draws the form
  (`cost-calculator` marker) with starting figures from that page's cost table
  and the note under it. If the script changes, bump its `?v=` in `build.py`.
- **New page:** add a page or its URL to `sitemap.xml`; `check.py` flags any
  indexable page missing from it.

Before committing, run both commands. `check.py` also fails if a generated
page no longer matches a fresh build.

## Monthly refresh

Run this once a month, soon after SMMT publishes the previous month's new van
registrations (usually in the first week). Dated figures are what search
engines and AI answers quote, so stale ones cost traffic.

1. **Van sales (SMMT):** update `SALES` in `charts/zev_van_chart.py` with the
   year-to-date battery-electric share, redraw the chart, and update the
   figures and alt text on `/commercial-electric-vehicles-uk/` and the
   homepage stat and quick answer.
2. **Diesel price (RAC Fuel Watch, start of month):** update the diesel row and
   the worked figures in `/diesel-vs-electric-vans/#costs`.
3. **Energy price cap (Ofgem):** the cap changes on 1 January, 1 April, 1 July
   and 1 October, and Ofgem announces each one about five weeks ahead. Update
   the home rows on `/diesel-vs-electric-vans/#costs` and
   `/charging-an-electric-van/#cost`. The zero VAT rate on household
   electricity runs until 30 June 2027; check it hasn't changed.
4. **Public charging (Zapmap Charging Price Index):** update the public rows on
   the same two pages.
5. **ZEV mandate and grants:** check for a government decision on the ZEV
   mandate review and any change to the van or truck grants.
6. **Van prices:** search for price cuts and new entry-level versions from every
   maker, including ones not listed yet, and update `data/vans.json`. The
   homepage and guide cards take the lowest price from it.
7. **Dates:** run `touch.py` with the date and the pages you changed (`home` for
   the homepage). It sets the "Updated" line, `dateModified` and `lastmod`. If a
   figure was wrong rather than just out of date, add it to the corrections log
   on `/about/`.
8. Run `build.py` and `check.py`.

## Analytics and cookies

Google Analytics 4 and Google Tag Manager load from `/js/consent.js`, and only
after a visitor accepts on the cookie banner. Don't add Google tags to pages
directly. If `consent.js` changes, bump its `?v=` number in `lib.py` and the
hand-written pages.

## Fonts and design

Inter is self-hosted from `/fonts/` (SIL Open Font License, `fonts/OFL.txt`),
so pages make no requests to a font service. `css/site.css` is light by
default and switches to dark with the visitor's system setting. Colours are
CSS variables at the top of the file; text colours meet WCAG AA contrast in
both themes, so check new ones before using them.

Guide-card icons are from [Lucide](https://lucide.dev) (ISC licence,
`img/lucide-LICENSE.txt`). `icons.py` holds only the shapes used; to add one,
copy its `<path>`/`<circle>` elements from the `lucide-static` npm package
into `SHAPES`. The About page's Credits section names the icon set and font.

## Offer form

The form on `/domain-for-sale/` posts to a Cloudflare Worker in
`_worker/offer/` (see its README). It stays hidden, with the Google Form
button in its place, until the form's `data-sitekey` holds the Turnstile site
key. Its script is `/js/offer.js`.
