"""Electric cargo bikes for UK businesses, and how they compare with vans for last-mile delivery."""
from lib import page

META = {
    'slug': 'cargo-bikes-for-business',
    'title': 'Cargo Bikes for Business UK 2026: Last-Mile Delivery Guide',
    'desc': 'Electric cargo bikes for UK businesses: the rules, costs, payload and funding, and how they compare with vans for last-mile delivery in cities.',
    'og_desc': 'The rules, costs, payload and funding for electric cargo bikes, and the evidence on cargo bikes versus vans for last-mile delivery.',
    'crumb': 'Cargo bikes for business',
    'h1': 'Electric cargo bikes for business and last-mile delivery',
    'published': '2026-12-14',
    'modified': '2026-12-27',
}

BODY = r'''    <p class="meta">Updated 27 December 2026. Every figure links to its source. Prices and funding change often, so check them before you buy. We're not paid by any manufacturer or dealer. <a href="/about/">How we check facts</a>.</p>
    {{photo:cargo-bikes}}
    <p>An electric cargo bike is a pedal bike with a small motor and a box or platform for goods. In UK cities, parcel carriers and local businesses use them for last-mile delivery: the final leg from a depot or hub to the customer's door. They cost less to buy and run than a van, need no driving licence and can use cycle lanes, but they carry far less.</p>

    <section class="summary" aria-label="Quick answer">
      <h2>Quick answer</h2>
      <ul>
        <li><strong>No licence, tax or insurance is required by law</strong> if the bike has pedals, a motor of no more than 250 watts and assistance that cuts out at 15.5mph. Riders must be 14 or over. [[gov_ebike]]</li>
        <li><strong>Prices</strong> in one London business guide run from about £3,200 for a two-wheeled electric cargo bike to over £12,000 for an enclosed four-wheeler. [[cargo_types]]</li>
        <li><strong>They carry about 150&ndash;200kg</strong>, against roughly 700&ndash;800kg for a small electric van. [[cargo_types]] <a href="/small-electric-vans-compared/#payload">Small van payloads</a></li>
        <li><strong>In central London</strong>, a University of Westminster study found cargo bikes delivered 1.61 times faster than vans, with 90% less CO2 than diesel vans. [[westminster_cargo]]</li>
        <li><strong>Funding:</strong> the national e-cargo bike grant in England has closed; Scotland offers interest-free loans. [[est_ecargo]]</li>
      </ul>
    </section>

    <nav class="toc" aria-label="Contents">
      <ol>
        <li><a href="#rules">The rules</a></li>
        <li><a href="#cost">What they cost</a></li>
        <li><a href="#payload">What they carry</a></li>
        <li><a href="#funding">Grants and loans</a></li>
        <li><a href="#last-mile">Cargo bikes vs vans for last-mile delivery</a></li>
        <li><a href="#who">Who uses them</a></li>
        <li><a href="#verdict">When a cargo bike makes sense</a></li>
        <li><a href="#running">Running a cargo bike fleet</a></li>
        <li><a href="#sources">Sources</a></li>
      </ol>
    </nav>

    <h2 id="rules">Do you need a licence for an electric cargo bike?</h2>
    <p>No, as long as it counts as an electrically assisted pedal cycle (EAPC). To qualify, it must have pedals that can propel it, a motor with a maximum continuous power of 250 watts, and power assistance that cuts out at 15.5mph. An EAPC doesn't need to be registered, taxed or insured, riders must be 14 or over, and it can go anywhere a pedal bike can, including cycle lanes, but not on pavements. [[gov_ebike]]</p>
    <p>A cargo bike that goes beyond these limits is treated as a moped or motorcycle, so it needs registering, taxing and insuring, and the rider needs a licence. [[gov_ebike]] The government consulted on raising the power limit to 500 watts but decided not to go ahead. [[eapc_500w]] It consulted again in 2026 on the wider law for powered mobility devices, so check for changes. [[pmd_review]]</p>
    <p>Because a cargo bike isn't a motor vehicle, it doesn't pay the London Congestion Charge, ULEZ or Clean Air Zone charges. Compare <a href="/clean-air-zones-vans/">what vans pay in each zone</a>.</p>

    <h2 id="cost">How much does an electric cargo bike cost?</h2>
    <div class="table-wrap"><table>
      <caption>Examples of electric cargo bikes for business, from a London business guide (prices are indicative; check current prices)</caption>
      <thead><tr><th>Type</th><th>Example</th><th>Payload</th><th>Price</th></tr></thead>
      <tbody>
        <tr><td>Two-wheeled</td><td>Ridgeback Cargo-E</td><td>150kg [[cargo_types]]</td><td>about £3,200 [[cargo_types]]</td></tr>
        <tr><td>Three-wheeled (trike)</td><td>Butchers &amp; Bicycles MK1-E</td><td>200kg [[cargo_types]]</td><td>about £6,900 [[cargo_types]]</td></tr>
        <tr><td>Four-wheeled, enclosed</td><td>EAV 2cubed</td><td>150kg [[cargo_types]]</td><td>about £12,145 [[cargo_types]]</td></tr>
      </tbody>
    </table></div>
    <p>Two-wheelers are the cheapest and nimblest. Trikes and four-wheelers are more stable when stopped and can take bigger boxes, and enclosed four-wheelers keep goods and riders drier, but they cost more and are wider. Even after the grant, a new small electric van costs from about £18,500 excluding VAT. <a href="/small-electric-vans-compared/#price">Small van prices</a></p>

    <h2 id="payload">How much can a cargo bike carry compared with a van?</h2>
    <p>The examples above carry 150&ndash;200kg. [[cargo_types]] Small electric vans carry roughly 700&ndash;800kg and 2.9&ndash;4.4m³ of load space, so one van does the work of several bikes on heavy or bulky loads. <a href="/small-electric-vans-compared/#payload">Compare small vans</a> Cargo bikes suit parcels, food, documents, tools and spare parts rather than pallets or building materials.</p>

    <h2 id="funding">Are there grants for cargo bikes for business?</h2>
    <ul>
      <li><strong>England:</strong> the national eCargo Bike Grant Fund, run by the Energy Saving Trust, has closed. [[est_ecargo]] Some councils run their own schemes or free trials; Brighton &amp; Hove, for example, has run an eCargo bike accelerator project, though it says there's no live purchase grant. [[brighton_ecargo]] Ask your council.</li>
      <li><strong>Scotland:</strong> the Energy Saving Trust offers interest-free loans for e-cargo bikes, so businesses can spread the cost over four years. [[est_ecargo]]</li>
      <li><strong>Electric vans</strong> get the Zero Emission Van Grant instead. <a href="/commercial-electric-vehicles-uk/#grant">Van grants</a></li>
    </ul>

    <h2 id="last-mile">Are cargo bikes faster than vans for last-mile delivery?</h2>
    <p>In dense city centres, often yes. A University of Westminster study for the charity Possible, using delivery data from the London cargo bike firm Pedal Me, found that cargo bikes delivered 1.61 times faster than vans in central London. They also cut carbon emissions by 90% compared with diesel vans and 33% compared with electric vans. The van journeys were modelled rather than driven, so treat the figures as a guide. [[westminster_cargo]]</p>
    <p>Transport for London's Cargo Bike Action Plan estimates that cargo bikes could replace up to 17% of van kilometres in central London by 2030, and 1&ndash;4% across Greater London. [[tfl_cargo]] Outside city centres, with longer distances and fewer drops close together, a van is usually the better tool.</p>

    <h2 id="who">Which UK delivery firms use cargo bikes?</h2>
    <ul>
      <li><strong>Amazon</strong> delivers by e-cargo bike and on foot from micromobility hubs, with four in London and others in Glasgow and Belfast. [[amazon_hubs]]</li>
      <li><strong>Evri</strong> has announced plans for what it calls the UK's biggest pedal-powered parcel delivery fleet. In a winter trial, its four-wheeled cargo bikes kept running through the peak season. [[evri_cargo]]</li>
      <li><strong>Royal Mail</strong> has started using electric cargo cycles for urban deliveries, which don't need a licensed driver. [[royalmail_cycles]]</li>
    </ul>
    <p>The same firms run large electric van fleets for longer routes. See <a href="/electric-van-fleets-uk/">the UK's biggest electric van fleets</a>.</p>

    <h2 id="verdict">When does a cargo bike make sense instead of a van?</h2>
    <ul>
      <li><strong>Good fit:</strong> lots of short drops in a dense town or city centre, loads under about 150&ndash;200kg, streets where vans get stuck in traffic or can't park, and zones where vans pay daily charges.</li>
      <li><strong>Poor fit:</strong> long distances between drops, heavy or bulky goods, rural routes and fast main roads.</li>
      <li><strong>Many firms use both:</strong> vans or lorries bring goods to a city-centre hub, and cargo bikes do the final few miles. That's how Amazon's micromobility hubs work. [[amazon_hubs]]</li>
    </ul>

    <h2 id="running">What else do you need to run cargo bikes?</h2>
    <ul>
      <li><strong>Insurance:</strong> the law doesn't require it for an EAPC [[gov_ebike]], but a business will usually want cover for theft, public liability and the goods it carries.</li>
      <li><strong>Secure storage and charging:</strong> somewhere safe to park the bikes overnight and charge the batteries.</li>
      <li><strong>Rider training and maintenance:</strong> TfL has published a cargo bike safety standard for operators, which is a useful checklist even outside London. [[tfl_cargo_safety]]</li>
    </ul>
'''


def build(data):
    return META['slug'], page(**META, body=BODY)
