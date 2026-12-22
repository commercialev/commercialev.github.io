"""Plug-in hybrid vans on sale in the UK, and the grant, tax and clean air zone rules that apply to them."""
from lib import page

META = {
    'slug': 'plug-in-hybrid-vans-uk',
    'title': 'Plug-in Hybrid Vans UK 2026: Range, Price and Rules',
    'desc': 'The plug-in hybrid vans on sale in the UK compared on electric range, payload, towing and price, plus the grant, tax and ULEZ rules for hybrid vans.',
    'og_desc': 'Electric range, payload, towing and price for the plug-in hybrid vans on sale in the UK, and how they compare with electric vans.',
    'crumb': 'Plug-in hybrid vans',
    'h1': 'Plug-in hybrid vans in the UK: range, price and the rules',
    'published': '2026-12-14',
    'modified': '2026-12-14',
}

BODY = r'''    <p class="meta">Updated 14 December 2026. Figures are manufacturers' and reviewers' published specifications, each linked to its source. Specs and prices vary by version and change often, so check the exact van before you buy. We're not paid by any manufacturer or dealer. <a href="/about/">How we check facts</a>.</p>
    {{photo:hybrid}}
    <p>A plug-in hybrid van has a battery you charge from a plug and a petrol engine. It runs on electricity for short trips and on petrol when the battery is empty. The main models on sale in the UK are two small vans, the Volkswagen Caddy Cargo eHybrid and the Ford Transit Connect PHEV, and two medium vans, the Volkswagen Transporter eHybrid and the Ford Transit Custom PHEV. The Transporter is built on the Transit Custom and uses the same hybrid system. [[transporter_ford]]</p>

    <section class="summary" aria-label="Quick answer">
      <h2>Quick answer</h2>
      <ul>
        <li><strong>Small plug-in hybrid vans</strong> go about 68&ndash;70 miles on electricity before the engine starts. [[caddy_ehybrid]] [[connect_phev]]</li>
        <li><strong>Medium plug-in hybrid vans</strong> go about 31&ndash;35 miles, but can tow up to 2,300kg. [[custom_phev_rac]] [[transporter_ehybrid]]</li>
        <li><strong>The costs of a petrol van stay:</strong> no grant, the full £4,170 company van tax and the full £18 London Congestion Charge. Electric vans get a grant, pay no van benefit charge and get 50% off the Congestion Charge. [[grant_phev]] [[vbc]] [[tfl_cc]]</li>
        <li><strong>They do meet ULEZ and Clean Air Zone standards</strong>, and new ones can be sold until 2035. [[ulez_vans]] [[bvrla_zev]]</li>
      </ul>
    </section>

    <nav class="toc" aria-label="Contents">
      <ol>
        <li><a href="#models">Which plug-in hybrid vans you can buy</a></li>
        <li><a href="#range">Electric range and charging</a></li>
        <li><a href="#grant">Grants</a></li>
        <li><a href="#tax">Company van tax</a></li>
        <li><a href="#zones">ULEZ, Clean Air Zones and the Congestion Charge</a></li>
        <li><a href="#2035">How long they'll be sold</a></li>
        <li><a href="#verdict">Plug-in hybrid or electric?</a></li>
        <li><a href="#sources">Sources</a></li>
      </ol>
    </nav>

    <h2 id="models">Which plug-in hybrid vans can you buy in the UK?</h2>
    <p class="swipe-hint" aria-hidden="true">Scroll the table sideways to see every column.</p>
    <div class="table-wrap"><table class="wide compare">
      <caption>Plug-in hybrid vans on sale in the UK, as of December 2026 (best figure for each van; varies by version)</caption>
      <thead><tr><th>Van</th><th>Size</th><th>Electric range, up to</th><th>Payload, up to</th><th>Braked towing</th><th>Price from, excl. VAT</th></tr></thead>
      <tbody>
        <tr><td>Volkswagen Caddy Cargo eHybrid</td><td>Small</td><td>about 70 miles [[caddy_ehybrid]]</td><td>740kg [[caddy_ae]]</td><td>not published</td><td>about £29,000 [[caddy_ehybrid]]</td></tr>
        <tr><td>Ford Transit Connect PHEV</td><td>Small</td><td>68 miles [[connect_phev]]</td><td>770kg [[connect_phev]]</td><td>1,400kg [[connect_phev]]</td><td>ask a dealer</td></tr>
        <tr><td>Volkswagen Transporter eHybrid</td><td>Medium</td><td>35 miles [[transporter_ehybrid]]</td><td>1,132kg [[transporter_ehybrid]]</td><td>2,300kg [[transporter_ehybrid]]</td><td>£38,155 [[transporter_ehybrid]]</td></tr>
        <tr><td>Ford Transit Custom PHEV</td><td>Medium</td><td>about 31 miles [[custom_phev_rac]]</td><td>1,088kg [[custom_phev_hj]]</td><td>2,300kg [[custom_phev_hj]]</td><td>£39,985 [[custom_phev_price]]</td></tr>
      </tbody>
    </table></div>
    <p class="note">We couldn't find a towing figure for the Caddy Cargo eHybrid or a current UK price for the Transit Connect PHEV, so check those with Volkswagen and Ford. Expect less payload than a diesel van: the Transit Custom PHEV carries up to 1,088kg against 1,384kg for the diesel versions [[custom_phev_hj]], and Autotrader found the Caddy Cargo eHybrid's payload lower than its rivals'. [[caddy_ehybrid]]</p>

    <h2 id="range">How far can a plug-in hybrid van go on electricity?</h2>
    <p>On the official test, about 68&ndash;70 miles for the small vans and 31&ndash;35 miles for the medium ones. [[caddy_ehybrid]] [[connect_phev]] [[custom_phev_rac]] [[transporter_ehybrid]] Expect less in winter and with a heavy load, as with any battery van. [[winter_range]] When the battery runs out the petrol engine takes over, so the van keeps going: Autotrader got about 300 miles in total from the Caddy Cargo eHybrid on a full tank and a full charge. [[caddy_ehybrid]]</p>
    <p>The batteries are small, so they charge quickly at home. The Transit Custom PHEV's 11.8kWh battery fills in under four hours from a domestic supply. [[custom_phev_hj]] To keep running costs down you need to charge most days: a plug-in hybrid that isn't charged runs on petrol all the time. For charger costs and tariffs, see <a href="/charging-an-electric-van/">charging an electric van</a>.</p>

    <h2 id="grant">Do plug-in hybrid vans get a grant?</h2>
    <p>No. The Zero Emission Van Grant only covers vans with zero tailpipe emissions that can travel at least 60 miles without any emissions, which rules out every van with an engine. Earlier versions of the grant covered some plug-in hybrids, so older articles may say otherwise. [[grant_phev]] An electric van gets up to £2,500 off if it's small and up to £5,000 if it weighs 2.5 to 4.25 tonnes. [[grant]] See <a href="/commercial-electric-vehicles-uk/#grant">van and truck grants</a>.</p>

    <h2 id="tax">How are plug-in hybrid company vans taxed?</h2>
    <p>As a petrol or diesel van. If a driver uses a company van privately, the van benefit charge for 2026/27 is based on a taxable value of £4,170 for any van that isn't zero-emission, including plug-in hybrids. For a zero-emission van it's £0. [[vbc]] More on tax in <a href="/diesel-vs-electric-vans/#tax">diesel vs electric vans</a>.</p>

    <h2 id="zones">Are plug-in hybrid vans ULEZ compliant?</h2>
    <ul>
      <li><strong>London ULEZ and Clean Air Zones:</strong> yes. Petrol vans that meet the Euro 4 standard don't pay, and new plug-in hybrids meet it. [[ulez_vans]] [[govuk_caz]]</li>
      <li><strong>London Congestion Charge:</strong> plug-in hybrids pay the full £18 a day. Only electric vans registered for Auto Pay get the 50% discount. [[tfl_cc]]</li>
      <li><strong>Oxford Zero Emission Zone:</strong> plug-in hybrids pay, because only zero-emission vehicles drive in free. [[oxford]]</li>
    </ul>
    <p>Daily charges for every zone are in <a href="/clean-air-zones-vans/">clean air zones and ULEZ for vans</a>.</p>

    <h2 id="2035">Can you still buy a hybrid van after 2030?</h2>
    <p>Yes. Under the ZEV mandate rules set in April 2025, new petrol, diesel and hybrid vans can all be sold until 2035. [[bvrla_zev]] The government is reviewing the van targets; see <a href="/commercial-electric-vehicles-uk/#zev-review">the ZEV mandate review</a>.</p>

    <h2 id="verdict">Should you buy a plug-in hybrid van or an electric van?</h2>
    <ul>
      <li><strong>Choose electric</strong> if you can charge at home or a depot and your day fits its range. Small electric vans manage 186&ndash;213 miles on the official test and medium ones 219&ndash;277 miles, with the grant, no van benefit charge and cheaper London driving. <a href="/small-electric-vans-compared/">Small electric vans</a> &middot; <a href="/medium-electric-vans-compared/">medium electric vans</a></li>
      <li><strong>Consider a plug-in hybrid</strong> if you tow heavy trailers or have long, unpredictable days with no time to charge, but can still plug in most nights. The medium hybrids tow 2,300kg; the best-towing medium electric van tows 2,000kg. [[transporter_ehybrid]] <a href="/medium-electric-vans-compared/#towing">Compare towing</a></li>
      <li><strong>Neither makes sense without a charger.</strong> A plug-in hybrid you can't charge is a petrol van carrying a heavy battery.</li>
      <li><strong>"Hybrid" isn't always plug-in.</strong> A mild hybrid diesel van can't be plugged in and runs on diesel all the time; the small electric motor only helps the engine.</li>
    </ul>
    <p>To compare running costs per mile, see <a href="/diesel-vs-electric-vans/#costs">diesel vs electric vans</a>.</p>
'''


def build(data):
    return META['slug'], page(**META, body=BODY)
