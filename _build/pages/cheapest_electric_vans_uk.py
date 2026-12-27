"""The cheapest new electric vans in the UK, ranked by price after the van grant. Prices for each van must match data/vans.json."""
from lib import bar_chart, page, refs

META = {
    'slug': 'cheapest-electric-vans-uk',
    'title': 'Cheapest Electric Vans UK 2026: Prices After the Grant',
    'desc': 'The cheapest new electric vans in the UK, ranked by price after the Zero Emission Van Grant, from £18,495 excl. VAT, plus the cheapest one-tonne and used vans.',
    'og_desc': 'The cheapest new electric vans in the UK, ranked by price after the van grant, with prices before it, range and payload.',
    'crumb': 'Cheapest electric vans',
    'h1': 'The cheapest electric vans in the UK, ranked by price',
    'published': '2026-12-14',
    'modified': '2026-12-27',
}

# (van id in vans.json, display name, before the grant, after the grant, price sources,
#  official range of the cheapest version, range sources)
CHEAPEST = [
    ('edeliver3', 'Maxus eDeliver 3', 'about £23,495*', '£18,495', ['maxus_ed3'], '141 miles', ['maxus_ed3']),
    ('pv5', 'Kia PV5 Cargo', '£27,595', 'about £22,595*', ['pv5_price'], '177 miles', ['pv5_price']),
    ('v7e', 'Farizon V7E', '£28,000', 'about £23,000*', ['v7e_price'], '149 miles', ['v7e']),
    ('kangoo', 'Renault Kangoo E-Tech', '£26,850', 'about £24,350*', ['kangoo_price'], '186 miles', ['hj_kangoo']),
    ('idb', 'Volkswagen ID. Buzz Cargo', '£29,995', '£24,995', ['idb_58'], '218 miles', ['idb_58']),
    ('courier', 'Ford E-Transit Courier', '£28,832', 'about £26,330*', ['courier_price'], 'up to 207 miles', ['ford_courier_2026']),
    ('berlingo', 'Vauxhall Combo Electric', 'not quoted', '£26,800', ['vr_combo'], '213 miles', ['whatcar_epartner']),
]

# (van id, display name, after the grant, price sources)
TONNE = [
    ('edeliver3', 'Maxus eDeliver 3', '£18,495', ['maxus_ed3']),
    ('v7e', 'Farizon V7E', 'about £23,000*', ['v7e_price']),
    ('master', 'Renault Master E-Tech', '£37,500', ['fw_master']),
    ('vivaro', 'Vauxhall Vivaro Electric', '£38,450', ['viv_price']),
    ('etc', 'Ford E-Transit Custom', 'about £38,630', ['etc_price', 'ae_evans']),
]

BODY = r'''    <p class="meta">Updated 27 December 2026. Maxus and Kia prices checked on 27 December 2026, the rest on 14 December, all linked to their sources. Prices change often and dealers discount, so treat these as starting points and get quotes. We're not paid by any manufacturer or dealer. <a href="/about/">How we check facts</a>.</p>
    {{photo:cheapest}}
    <p>New electric vans in the UK start at about £18,500 excluding VAT once the government's van grant is taken off. Manufacturers quote prices in different ways, some before the grant and some after, so we've put each van on both bases where we could and ranked them by what you pay after the grant.</p>

    <section class="summary" aria-label="Quick answer">
      <h2>Quick answer</h2>
      <ul>
        <li><strong>Cheapest new electric van:</strong> the Maxus eDeliver 3, at £18,495 excluding VAT after the £5,000 grant. It carries up to 1,045kg, but its official range is only 141 miles. [[maxus_ed3]]</li>
        <li><strong>Next cheapest:</strong> the Kia PV5 Cargo, from £27,595 before the £5,000 grant, about £22,595 after. [[pv5_price]]</li>
        <li><strong>Cheapest medium van that carries over a tonne:</strong> the Farizon V7E, from £28,000 before the grant, about £23,000 after, with up to 1,338kg of payload but 149 miles of official range in its cheapest form. [[v7e_price]] [[v7e]]</li>
        <li><strong>Cheapest used electric van:</strong> an early Nissan e-NV200, from around £8,000, though the first versions have a very short range. [[enav200_used]]</li>
      </ul>
    </section>

    <nav class="toc" aria-label="Contents">
      <ol>
        <li><a href="#cheapest">The cheapest new electric vans</a></li>
        <li><a href="#grant">How much the grant takes off</a></li>
        <li><a href="#range">What the cheapest versions give up</a></li>
        <li><a href="#tonne">The cheapest one-tonne electric vans</a></li>
        <li><a href="#vat">VAT and company van tax</a></li>
        <li><a href="#running">Running costs</a></li>
        <li><a href="#used">The cheapest used electric vans</a></li>
        <li><a href="#sources">Sources</a></li>
      </ol>
    </nav>

    <h2 id="cheapest">What is the cheapest electric van in the UK?</h2>
    <p>The Maxus eDeliver 3, at £18,495 excluding VAT after the £5,000 grant, since Maxus cut its price in September 2026. [[maxus_ed3]] Here are the seven cheapest new electric vans we found, cheapest first.</p>
{{price_chart}}
    <p class="swipe-hint" aria-hidden="true">Scroll the table sideways to see every column.</p>
{{cheapest_table}}
    <p class="note">* Our sum: the maker's price before the grant, less the grant for that size of van. Maxus quotes the eDeliver 3 only with the £5,000 grant taken off, so we've added it back to show the price before. [[maxus_ed3]] Kia's website gives the price without naming the version; the short L1/H1 van is the entry point to the range, so we show its range. [[pv5_price]] Ford shows the £2,500 grant against the E-Transit Courier, and Renault the £2,500 grant against the Kangoo E-Tech. [[courier_price]] [[kangoo_price]] The Farizon V7E is on the government's list of vans that qualify and weighs 3,150kg fully loaded, which puts it in the £5,000 band. [[grant_list]] [[v7e_gvw]] [[grant]] Our source quotes the Combo Electric only after the grant. Its twin, the Citro&euml;n &euml;-Berlingo, is from £27,405 after the grant. [[ae_evans]]</p>

    <h2 id="grant">How much does the grant take off an electric van?</h2>
    <p>Up to £2,500 for a van under 2.5 tonnes gross weight, and up to £5,000 for a van of 2.5 to 4.25 tonnes, under the Zero Emission Van Grant. You don't apply: the dealer takes it off the price. [[grant]] [[grant_list]]</p>
    <p>That's why the eDeliver 3, PV5 Cargo, ID. Buzz Cargo and Farizon V7E, which are heavy enough for the £5,000 grant, can cost less after the grant than the Kangoo E-Tech or E-Transit Courier, which get £2,500. [[maxus_ed3]] [[pv5_price]] [[idb_58]] [[v7e_gvw]] For the rules, limits and dates, see <a href="/commercial-electric-vehicles-uk/#grant">van and truck grants</a>.</p>

    <h2 id="range">What do you give up with the cheapest versions?</h2>
    <p>Usually range. The Maxus eDeliver 3 has the shortest official range of any van we list, 141 miles. [[maxus_ed3]] On the others, the lowest prices are for versions with the smallest battery:</p>
    <ul>
      <li><strong>Kia PV5 Cargo:</strong> 177 miles on the official test for the short L1/H1 van with the standard battery, or 243 miles with the larger one. The longer L2/H1 van manages 184 or 258 miles. [[pv5_price]] [[whatcar_small]] [[pv5_spec]]</li>
      <li><strong>Volkswagen ID. Buzz Cargo:</strong> 218 miles with the 58kWh battery added in August 2026, against 277 miles with the 79kWh battery. [[idb_58]] [[idb_spec]]</li>
      <li><strong>Farizon V7E:</strong> 149 miles with the 50kWh battery, against 204 miles with the 67kWh battery, from £30,500 before the grant. [[v7e]] [[v7e_price]]</li>
    </ul>
    <p>Fleet tests suggest a fully loaded van in winter manages 60&ndash;70% of its official range, so a van rated at 141 miles may cover about 85&ndash;100 miles on a cold day. [[winter_range]] Check the range of the exact version you're quoted against your longest day. For range, payload and load space side by side, see <a href="/small-electric-vans-compared/">small electric vans compared</a> and <a href="/medium-electric-vans-compared/">medium electric vans compared</a>.</p>

    <h2 id="tonne">What is the cheapest electric van that carries a tonne?</h2>
    <p>The Maxus eDeliver 3, at £18,495 excluding VAT after the grant, with up to 1,045kg of payload. [[maxus_ed3]] The Farizon V7E costs about £23,000 after the grant, but carries up to 1,338kg and has more space. [[v7e_price]] [[v7e]] The other one-tonne electric vans we compare cost from about £37,500 after the grant.</p>
{{tonne_table}}
    <p class="note">* Our sum, as above. The Citro&euml;n &euml;-Dispatch, a twin of the Vivaro Electric, is from £37,699 after the grant. [[ae_evans]] For every large van, see <a href="/electric-vans-uk/#large">electric vans compared</a>.</p>

    <h2 id="vat">Are electric van prices with or without VAT?</h2>
    <p>Van prices are normally quoted excluding VAT, as they are here. If you can't reclaim VAT, add 20%, and ask the dealer for the on-the-road price, which also covers delivery and first registration.</p>
    <p>A zero-emission company van is also cheaper to give a driver who uses it privately. For 2026/27 the van benefit charge is £0 for a zero-emission van, against a taxable value of £4,170 for petrol, diesel and hybrid vans. [[vbc]]</p>

    <h2 id="running">Is a cheap electric van cheaper to run than a diesel?</h2>
    <p>Usually, if you charge at home or at a depot. Charged that way, an electric van costs less than half as much per mile as diesel; on rapid public chargers it costs about the same. See <a href="/diesel-vs-electric-vans/#costs">diesel vs electric vans</a> for the cost per mile, and <a href="/charging-an-electric-van/">charging an electric van</a> for tariffs and home chargers. In London, an electric van registered for Auto Pay also gets 50% off the Congestion Charge. [[tfl_cc]]</p>

    <h2 id="used">What is the cheapest used electric van?</h2>
    <p>An early Nissan e-NV200. Around £8,000 buys an early example with average mileage, according to Electrifying.com, which says to be very careful choosing one and to avoid the first 24kWh versions unless you drive very few miles a day. [[enav200_used]] Ask for a battery health report before you buy any used electric van, and check how much of the battery warranty is left; see <a href="/electric-vans-uk/#battery">how long electric van batteries last</a>.</p>

    <p>Next: <a href="/electric-vans-uk/">the main electric vans on sale, compared</a>, or <a href="/plug-in-hybrid-vans-uk/">plug-in hybrid vans</a> if you need to tow heavy trailers or drive long days without charging.</p>
'''


def _num(price):
    return int(''.join(c for c in price if c.isdigit()))


def _check(vans, vid, after):
    # The page's prices must agree with data/vans.json, so a price change there forces an update here.
    if abs(_num(after) - vans[vid]['price_from']) > 100:
        raise ValueError(f'{vid}: page says {after}, vans.json price_from is {vans[vid]["price_from"]}')


def cheapest_table(data):
    vans = {v['id']: v for v in data['vans']}
    rows = []
    for n, (vid, name, before, after, psrc, rng, rsrc) in enumerate(CHEAPEST, 1):
        _check(vans, vid, after)
        v = vans[vid]
        rows.append(f"        <tr><td>{n}. {name}</td><td><strong>{after}</strong> {refs(psrc)}</td><td>{before}</td>"
                    f"<td>{v['size'].capitalize()}</td><td>{rng} {refs(rsrc)}</td>"
                    f"<td>{v['payload']['v']} {refs(v['payload']['src'])}</td></tr>")
    return ('    <div class="table-wrap"><table class="wide compare">\n'
            '      <caption>The cheapest new electric vans in the UK, December 2026, cheapest first after the grant. Prices exclude VAT.</caption>\n'
            '      <thead><tr><th>Van</th><th>After the grant</th><th>Before the grant</th><th>Size</th>'
            '<th>Official range, cheapest version</th><th>Payload, up to</th></tr></thead>\n'
            '      <tbody>\n' + '\n'.join(rows) + '\n      </tbody>\n    </table></div>')


def tonne_table(data):
    vans = {v['id']: v for v in data['vans']}
    rows = []
    for vid, name, after, psrc in TONNE:
        _check(vans, vid, after)
        v = vans[vid]
        rows.append(f"        <tr><td>{name}</td><td>{v['size'].capitalize()}</td><td>{after} {refs(psrc)}</td>"
                    f"<td>{v['payload']['v']} {refs(v['payload']['src'])}</td></tr>")
    return ('    <div class="table-wrap"><table class="wide">\n'
            '      <caption>The cheapest electric vans with a payload of over a tonne, after the grant, excluding VAT</caption>\n'
            '      <thead><tr><th>Van</th><th>Size</th><th>Price from, after the grant</th><th>Payload, up to</th></tr></thead>\n'
            '      <tbody>\n' + '\n'.join(rows) + '\n      </tbody>\n    </table></div>')


def price_chart(data):
    vans = {v['id']: v for v in data['vans']}
    rows = [(name, vans[vid]['price_from'], after.replace('about ', ''), False) for vid, name, _, after, *_ in CHEAPEST]
    return bar_chart('chart-cheapest', 'The cheapest new electric vans, after the grant',
                     'Price from, excluding VAT, cheapest first', [(None, rows)],
                     '* Our sum: the price before the grant, less the grant for that size of van. Each price is sourced in the table below.')


def build(data):
    body = BODY.replace('{{price_chart}}', price_chart(data)).replace('{{cheapest_table}}', cheapest_table(data)).replace('{{tonne_table}}', tonne_table(data))
    return META['slug'], page(**META, body=body)
