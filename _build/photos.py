"""Photos used on the site. All are from Wikimedia Commons under CC BY, CC BY-SA or CC0,
and every one is shown with its author and licence: see credit().

PHOTOS    one entry per photo: alt text, credit, where it came from, and where to crop
FIGURES   what each page shows. Generated pages place one with {{photo:KEY}}; hand-written
          pages with <!-- partial:photo-KEY --> markers
OG        the photo used as each guide's sharing image

After adding a photo, run _build/make_photos.py to crop it into img/photos/."""
import html

LEAD, CARD = (1480, 740), (720, 360)   # widths made for each shape
RATIO = {'lead': 1200 / 630, 'card': 16 / 10, 'tall': 3 / 2}   # tall: a lead photo that needs more height

PHOTOS = {
    'volkswagen-id-buzz-cargo': {
        "alt": "White and blue Volkswagen ID. Buzz Cargo electric van parked on a street",
        "author": "Mr.choppers", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:2023_Volkswagen_ID.Buzz_Cargo_in_Candy_White_%28and_Blue%29%2C_front_left.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/c/c6/2023_Volkswagen_ID.Buzz_Cargo_in_Candy_White_%28and_Blue%29%2C_front_left.jpg",
        "focus": (0.5, 0.5, 1),
    },
    'renault-kangoo-e-tech': {
        "alt": "Dark red Renault Kangoo E-Tech small electric van",
        "author": "Calreyn88", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:2024_Renault_Kangoo_Advance_ML19_E-Tech.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/9/94/2024_Renault_Kangoo_Advance_ML19_E-Tech.jpg",
        "focus": (0.5, 0.5, 1),
    },
    'kia-pv5-cargo': {
        "alt": "White Kia PV5 Cargo electric van seen from the front left",
        "author": "Mr.choppers", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:2026_Kia_PV5_Cargo_in_Clear_White%2C_front_left.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/0/05/2026_Kia_PV5_Cargo_in_Clear_White%2C_front_left.jpg",
        "focus": (0.5, 0.55, 1),
    },
    'kia-pv5-cargo-grey': {
        "alt": "Grey Kia PV5 Cargo electric van seen from the front right",
        "author": "Alexander Migl", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:Kia_PV5_Cargo_IMG_6279.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/f/fa/Kia_PV5_Cargo_IMG_6279.jpg",
        "focus": (0.5, 0.5, 1),
    },
    'ford-transit-custom-phev': {
        "alt": "Bright pink Ford Transit Custom plug-in hybrid van with MS-RT sports styling",
        "author": "Calreyn88", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:2025_Ford_Transit_Custom_320_MS-RT_PHEV.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/8/89/2025_Ford_Transit_Custom_320_MS-RT_PHEV.jpg",
        "focus": (0.5, 0.45, 1),
    },
    'volvo-fh-electric-truck': {
        "alt": "Blue Volvo FH Electric tractor unit in Ashcourt Group livery",
        "author": "Hullian111", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:Ashcourt_Volvo_FH_Electric_%40_Let%27s_Go_Electric%2C_Priory_Park%2C_Kingston_upon_Hull.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/b/b7/Ashcourt_Volvo_FH_Electric_%40_Let%27s_Go_Electric%2C_Priory_Park%2C_Kingston_upon_Hull.jpg",
        "focus": (0.6, 0.5, 0.86),
    },
    'maxus-electric-vans': {
        "alt": "Two white Maxus electric vans, one large and one medium, parked side by side",
        "author": "Hullian111", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:Maxus_eDeliver_Vans_%40_Let%27s_Go_Electric%2C_Priory_Park%2C_Kingston_upon_Hull.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/2/2c/Maxus_eDeliver_Vans_%40_Let%27s_Go_Electric%2C_Priory_Park%2C_Kingston_upon_Hull.jpg",
        "focus": (0.5, 0.52, 1),
    },
    'lez-ulez-road-sign': {
        "title": "LEZ and ULEZ ahead",   # CC 2.0 licences ask for the title too
        "alt": "London road sign for Edgware, Brent Cross and Harrow with LEZ and ULEZ symbols on every exit",
        "author": "Matt Brown", "licence": "CC BY 2.0",
        "licence_url": "https://creativecommons.org/licenses/by/2.0/",
        "page": "https://commons.wikimedia.org/wiki/File:LEZ_and_ULEZ_ahead_2024-04-15.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/8/88/LEZ_and_ULEZ_ahead_2024-04-15.jpg",
        "focus": (0.5, 0, 0.93),
    },
    'ionity-rapid-chargers': {
        "title": "Cullompton Services M5 with Ionity ev charging points",   # CC 2.0 licences ask for the title too
        "alt": "Electric cars plugged in at a row of Ionity rapid chargers at a motorway service area",
        "author": "David Hawgood", "licence": "CC BY-SA 2.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/2.0/",
        "page": "https://commons.wikimedia.org/wiki/File:Cullompton_Services_M5_with_Ionity_ev_charging_points_-_geograph.org.uk_-_8044049.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/e/ec/Cullompton_Services_M5_with_Ionity_ev_charging_points_-_geograph.org.uk_-_8044049.jpg",
        "focus": (0.5, 0.55, 1),
    },
    'zappi-wall-charger': {
        "alt": "Zappi electric vehicle charger with a coiled cable on a brick wall",
        "author": "Aethonatic", "licence": "CC0",
        "licence_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "page": "https://commons.wikimedia.org/wiki/File:Zappi_EV_charger_-_25_November_2025.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/4/47/Zappi_EV_charger_-_25_November_2025.jpg",
        "focus": (0.5, 0.5, 1),
    },
    'amazon-mercedes-esprinter': {
        "alt": "Grey Mercedes-Benz eSprinter electric van in Amazon Prime livery",
        "author": "Aethonatic", "licence": "CC0",
        "licence_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "page": "https://commons.wikimedia.org/wiki/File:Amazon_Prime_van_-_7_July_2025.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/5/5a/Amazon_Prime_van_-_7_July_2025.jpg",
        "focus": (0.5, 0.55, 1),
    },
    'royal-mail-peugeot-e-partner': {
        "alt": "Red Royal Mail Peugeot e-Partner electric van on a residential street",
        "author": "Aethonatic", "licence": "CC0",
        "licence_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "page": "https://commons.wikimedia.org/wiki/File:Royal_Mail_electric_van_-_25_November_2025.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/8/86/Royal_Mail_electric_van_-_25_November_2025.jpg",
        "focus": (0.5, 0.55, 1),
    },
    'openreach-vauxhall-vivaro-e': {
        "alt": "White Openreach Vauxhall Vivaro-e electric van with ladders on the roof",
        "author": "Calreyn88", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:2021_Vauxhall_Vivaro-e_3100_Dynamic.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/4/46/2021_Vauxhall_Vivaro-e_3100_Dynamic.jpg",
        "focus": (0.5, 0.55, 1),
    },
    'dpd-ford-e-transit': {
        "alt": "DPD Ford E-Transit van seen from behind, with 100% electric written on its rear doors",
        "author": "Calreyn88", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:2022_Ford_E-Transit_350_Leader.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/5/56/2022_Ford_E-Transit_350_Leader.jpg",
        "focus": (0.5, 0.5, 1),
    },
    'ford-e-transit-custom': {
        "alt": "White Ford E-Transit Custom electric van on a motor show stand",
        "author": "Matti Blume", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:Ford_Pro%2C_IAA_2024%2C_Hanover_%28P1200078%29.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/9/98/Ford_Pro%2C_IAA_2024%2C_Hanover_%28P1200078%29.jpg",
        "focus": (0.55, 0.6, 0.94),
    },
    'ford-transit-custom-diesel': {
        "alt": "Red diesel Ford Transit Custom van in a car park",
        "author": "Harvey Bold", "licence": "CC0",
        "licence_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "page": "https://commons.wikimedia.org/wiki/File:2024_Ford_Transit_Custom_Limited_TDCi_-_1996cc_2.0_%28136PS%29_Diesel_-_Artisan_Red_-_08-2024%2C_Front.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/8/89/2024_Ford_Transit_Custom_Limited_TDCi_-_1996cc_2.0_%28136PS%29_Diesel_-_Artisan_Red_-_08-2024%2C_Front.jpg",
        "focus": (0.6, 0.55, 1),
    },
    'catl-battery-pack': {
        "alt": "Black CATL battery pack with orange high-voltage connectors on a show stand",
        "author": "Matti Blume", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:CATL%2C_IAA_2024%2C_Hanover_%28P1190829%29.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/7/7c/CATL%2C_IAA_2024%2C_Hanover_%28P1190829%29.jpg",
        "focus": (0.55, 0.55, 1),
    },
    'electric-cargo-trike': {
        "alt": "Cargo trike with a large red delivery box behind the saddle",
        "author": "Rich257", "licence": "CC BY-SA 4.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "page": "https://commons.wikimedia.org/wiki/File:Iceni_Cycles_Chariot_trike_with_cargo_box.jpg",
        "original": "https://upload.wikimedia.org/wikipedia/commons/b/b5/Iceni_Cycles_Chariot_trike_with_cargo_box.jpg",
        "focus": (0.5, 0.5, 1),
    },
}


# (caption, photo id) pairs. kind: lead = one wide photo, tall = one 3:2 photo, grid = small photos side by side.
FIGURES = {
    'home': ('tall', [('Volkswagen ID. Buzz Cargo, one of the electric vans we compare', 'volkswagen-id-buzz-cargo')]),
    'electric-vans': ('grid', [('<strong>Small:</strong> Renault Kangoo E-Tech', 'renault-kangoo-e-tech'),
                               ('<strong>Medium:</strong> Ford E-Transit Custom', 'ford-e-transit-custom'),
                               ('<strong>Large:</strong> Mercedes-Benz eSprinter', 'amazon-mercedes-esprinter')]),
    'small-vans': ('grid', [("Peugeot e-Partner, a twin of the Vauxhall Combo Electric", 'royal-mail-peugeot-e-partner'),
                            ('Renault Kangoo E-Tech', 'renault-kangoo-e-tech'),
                            ('Kia PV5 Cargo', 'kia-pv5-cargo-grey')]),
    'medium-vans': ('grid', [('Ford E-Transit Custom', 'ford-e-transit-custom'),
                             ('Volkswagen ID. Buzz Cargo', 'volkswagen-id-buzz-cargo'),
                             ('Kia PV5 Cargo', 'kia-pv5-cargo-grey'),
                             ('Vauxhall Vivaro-e, the earlier name for the Vivaro Electric', 'openreach-vauxhall-vivaro-e')]),
    'cheapest': ('lead', [('The Kia PV5 Cargo, the second-cheapest new electric van after the grant', 'kia-pv5-cargo')]),
    'hybrid': ('tall', [('A Ford Transit Custom plug-in hybrid in sporty MS-RT trim', 'ford-transit-custom-phev')]),
    'cargo-bikes': ('tall', [('An Iceni Cycles trike with electric assist and a box for local deliveries', 'electric-cargo-trike')]),
    'charging': ('lead', [('Rapid chargers at Cullompton services on the M5 in Devon, May 2025', 'ionity-rapid-chargers')]),
    'charging-home': ('lead', [('A wall-mounted Zappi charger', 'zappi-wall-charger')]),
    'diesel': ('grid', [('<strong>Diesel:</strong> Ford Transit Custom', 'ford-transit-custom-diesel'),
                        ('<strong>Electric:</strong> Ford E-Transit Custom', 'ford-e-transit-custom')]),
    'zones': ('tall', [('A London road sign marking the LEZ and ULEZ, April 2024', 'lez-ulez-road-sign')]),
    'rules': ('lead', [("Maxus eDeliver 9 (left) and eDeliver 5 electric vans at the Let's Go Electric event in Hull, June 2025", 'maxus-electric-vans')]),
    'trucks': ('tall', [("Ashcourt Group's Volvo FH Electric at the Let's Go Electric event in Hull, June 2025", 'volvo-fh-electric-truck')]),
    'batteries': ('lead', [('A CATL battery pack at the IAA Transportation show in Hanover, September 2024', 'catl-battery-pack')]),
    'fleets': ('lead', [('A Royal Mail Peugeot e-Partner, November 2025', 'royal-mail-peugeot-e-partner')]),
    'fleets-more': ('grid', [('<strong>Openreach:</strong> Vauxhall Vivaro-e', 'openreach-vauxhall-vivaro-e'),
                             ('<strong>DPD:</strong> Ford E-Transit', 'dpd-ford-e-transit'),
                             ('<strong>Amazon:</strong> Mercedes-Benz eSprinter in Derby', 'amazon-mercedes-esprinter')]),
}
LAZY = {'charging-home', 'fleets-more'}   # further down the page, so loaded only when needed

OG = {
    'electric-vans-uk': 'volkswagen-id-buzz-cargo', 'small-electric-vans-compared': 'renault-kangoo-e-tech',
    'medium-electric-vans-compared': 'ford-e-transit-custom', 'cheapest-electric-vans-uk': 'kia-pv5-cargo',
    'plug-in-hybrid-vans-uk': 'ford-transit-custom-phev', 'cargo-bikes-for-business': 'electric-cargo-trike',
    'charging-an-electric-van': 'ionity-rapid-chargers', 'diesel-vs-electric-vans': 'ford-transit-custom-diesel',
    'clean-air-zones-vans': 'lez-ulez-road-sign', 'commercial-electric-vehicles-uk': 'maxus-electric-vans',
    'electric-trucks-uk': 'volvo-fh-electric-truck', 'electric-van-batteries': 'catl-battery-pack',
    'electric-van-fleets-uk': 'royal-mail-peugeot-e-partner',
}


def credit(pid):
    p = PHOTOS[pid]
    title = f'&ldquo;{html.escape(p["title"])}&rdquo; by ' if 'title' in p else ''
    return (f'<span class="photo-credit">Photo: {title}<a href="{html.escape(p["page"])}" target="_blank" rel="noopener">{html.escape(p["author"])}</a>, '
            f'<a href="{p["licence_url"]}" target="_blank" rel="license noopener">{p["licence"]}</a>, cropped</span>')


def img(pid, shape, sizes, lazy):
    big, small = CARD if shape == 'card' else LEAD
    name = f'/img/photos/{pid}-{shape}'
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"'
    return (f'<img src="{name}-{small}.webp" srcset="{name}-{small}.webp {small}w, {name}-{big}.webp {big}w" sizes="{sizes}" '
            f'width="{big}" height="{round(big / RATIO[shape])}" alt="{html.escape(PHOTOS[pid]["alt"])}" {load}>')


def figure(key, indent='    '):
    kind, items = FIGURES[key]
    lazy = key in LAZY
    if kind != 'grid':
        cap, pid = items[0]
        sizes = '(min-width: 1180px) 520px, (min-width: 960px) 45vw, calc(100vw - 40px)' if key == 'home' else '(min-width: 804px) 740px, calc(100vw - 40px)'
        return (f'{indent}<figure class="photo">{img(pid, kind, sizes, lazy)}'
                f'<figcaption>{cap}. {credit(pid)}</figcaption></figure>')
    n = len(items)
    sizes = f'(min-width: 804px) {740 // (2 if n in (2, 4) else 3)}px, ' + ('calc(50vw - 26px)' if n in (2, 4) else '(min-width: 560px) 30vw, 150px')
    cells = '\n'.join(f'{indent}  <figure class="photo">{img(pid, "card", sizes, lazy)}<figcaption>{cap}. {credit(pid)}</figcaption></figure>'
                      for cap, pid in items)
    return f'{indent}<div class="photo-grid photo-grid-{n}">\n{cells}\n{indent}</div>'
