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
python3 _build/check.py          # check every page (links, citations, sitemap, nav, stale builds)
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
- **Change the stylesheet:** bump `CSS_VERSION` in `lib.py` and the `?v=`
  number in the hand-written pages, so browsers fetch the new file.
- **Change the navigation:** edit `NAV` in `lib.py` and the hand-written
  pages; `check.py` flags any page whose navigation differs.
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
6. **Dates:** for each page you changed, update its "Updated" line, its
   `dateModified` and its `lastmod` in `sitemap.xml`. If a figure was wrong
   rather than just out of date, add it to the corrections log on `/about/`.
7. Run `build.py` and `check.py`.

## Analytics and cookies

Google Analytics 4 and Google Tag Manager load from `/js/consent.js`, and only
after a visitor accepts on the cookie banner. Don't add Google tags to pages
directly. If `consent.js` changes, bump its `?v=` number in `lib.py` and the
hand-written pages.
