#!/usr/bin/env python3
"""Build the two interior-painting service pages from the exterior-painting template,
and add the Painting dropdown / footer links / sitemap entries across the site."""
import glob, html, json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
TPL = open('exterior-painting-calgary/index.html', encoding='utf-8').read()
BASE = 'https://www.goldentrowelstucco.com'

CARET = '<svg class="caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12l5 5L20 6"/></svg>'
PAINT_LINKS = [('/exterior-painting-calgary/', 'Exterior Painting'),
               ('/interior-painting-calgary/', 'Interior Painting'),
               ('/commercial-interior-painting-calgary/', 'Commercial Interior Painting')]

def nav_drop(on=False):
    links = ''.join(f'<a href="{h}">{t}</a>' for h, t in PAINT_LINKS)
    return (f'<div class="drop"><button aria-expanded="false"{" class=\"on\"" if on else ""}>Painting {CARET}</button>'
            f'<div class="panel panel-sm">{links}</div></div>')

DRAWER = '<p class="dgroup">Painting</p>' + ''.join(f'<a href="{h}">{t}</a>' for h, t in PAINT_LINKS)
FOOT = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in PAINT_LINKS)

PAGES = {
 'interior-painting-calgary': dict(
  nav_on=True,
  title='Interior Painting Calgary | Walls, Ceilings, Trim &amp; Cabinets | Golden Trowel Stucco',
  desc='Interior house painting in Calgary — walls, ceilings, trim, doors and kitchen cabinets, prepped properly and finished clean. Fixed written quotes, tidy crews, no hidden fees.',
  name='Interior Painting', crumb='Interior Painting',
  h1='Interior house painting in Calgary.',
  lede='Walls, ceilings, trim, doors and cabinets — patched, sanded, cut in sharp and left clean, by a crew that treats the inside of your home like its own.',
  hero='calgary-residential-interior-painting-sage-green-living-room',
  intro='Good interior painting is mostly what happens before the colour goes on. Nail pops filled, cracks taped and skimmed, glossy trim de-glossed, furniture and floors covered properly. Then two full coats of a quality washable paint, cut in by hand, so the lines stay crisp where wall meets ceiling and trim. We give one fixed written price, show up when we said we would, and leave each room ready to live in that evening.',
  scope_h='Interior painting done properly.',
  scope=[('Walls and ceilings','Patching, sanding and priming where the drywall needs it, then two coats of washable paint with clean cut-ins at every edge.'),
         ('Trim, doors and railings','De-glossed, filled, caulked and finished in a durable enamel that takes the knocks of family life.'),
         ('Kitchen cabinet painting','Doors and drawers removed and sprayed off-site, boxes finished in place, hardware refitted — a new kitchen for a fraction of a re-face.'),
         ('Feature walls and colour help','One accent wall or the whole floor. Not sure on colour? We bring samples and paint test patches before you commit.')],
  gal_eye='Colour ideas', gal_h='Finishes we paint, room by room.',
  gal_note='Colour and finish concepts shown for inspiration.',
  gallery=[('calgary-residential-interior-painting-sage-green-living-room','Sage-green living room with crisp white trim and fireplace'),
           ('calgary-kitchen-cabinet-painting-deep-navy-blue-shaker','Deep navy painted shaker kitchen cabinets with brass hardware'),
           ('calgary-primary-bedroom-dusty-blue-wall-painting','Primary bedroom in dusty blue with white crown moulding'),
           ('calgary-terracotta-accent-wall-painting-residential-entryway','Terracotta feature wall in a modern entryway'),
           ('calgary-interior-painting-olive-green-home-office-built-ins','Olive-green home office with painted built-ins'),
           ('calgary-bathroom-painting-warm-taupe-walls-vanity','Warm taupe bathroom walls with a painted greige vanity'),
           ('calgary-bedroom-wall-painting-muted-slate-blue-interior','Bedroom in muted slate blue with a white ceiling'),
           ('calgary-navy-painted-kitchen-cabinets-marble-countertops','Navy painted kitchen island and cabinets with marble counters'),
           ('calgary-sage-green-living-room-painted-walls-fireplace','Sunlit living room with sage-green walls and white fireplace surround'),
           ('calgary-terracotta-foyer-feature-wall-interior-painting','Entryway with a rich terracotta accent wall and wood console')],
  faq_h='Interior painting questions, answered.',
  faqs=[('How long does it take to paint a room?','A standard bedroom with walls and ceiling is usually one day including prep and two coats. A full main floor with trim is typically three to five days. We give you a schedule with the quote and stick to it.'),
        ('Do I need to move everything out?','No. We move and cover furniture, protect floors and fixtures, and put things back when we finish. Clearing small items and valuables off shelves and dressers is all we ask.'),
        ('What paint do you use?','Premium lines from Benjamin Moore, Sherwin-Williams or Dulux, chosen for the room — washable matte or eggshell on walls, flat on ceilings, a hard-wearing enamel on trim and cabinets. We are happy to use a brand you prefer.'),
        ('Can you paint in winter?','Yes. Interior painting runs year-round, and winter is often the easiest time to book. We use low-VOC paints so the house stays comfortable while we work.'),
        ('Is there a warranty?','Yes. Interior work carries our five-year workmanship warranty on peeling, flaking or blistering caused by application. Everything is in writing on the quote.')],
  rel=[('/exterior-painting-calgary/','Exterior Painting','Stucco, trim and siding, washed, primed and coated to last.'),
       ('/commercial-interior-painting-calgary/','Commercial Interior Painting','Offices, clinics, retail and restaurants — after hours if you need it.'),
       ('/stucco-painting-calgary/','Stucco Painting','Colour refresh or full re-coat, sealed for Calgary weather.'),
       ('/stucco-repair-calgary/','Stucco Repair','Cracks, holes, bulging stucco and failing parging, matched to your wall.'),
       ('/acrylic-stucco-calgary/','Acrylic Stucco','Flexible, colour-fast and crack-resistant — our specialty.'),
       ('/parging-calgary/','Parging','The foundation\'s protective skin, repaired or re-coated.')],
  contact_h='Tell us about the rooms.', msg_ph='e.g. main floor walls and ceilings, kitchen cabinets to navy, two bedrooms and the hallway trim…',
  promo_h='Seniors get 10% off interior painting too.',
 ),
 'commercial-interior-painting-calgary': dict(
  nav_on=True,
  title='Commercial Interior Painting Calgary | Offices, Clinics, Retail &amp; Restaurants | Golden Trowel Stucco',
  desc='Commercial interior painting in Calgary — offices, medical clinics, retail, restaurants, salons and multi-family common areas. After-hours and weekend scheduling, WCB covered, fully insured.',
  name='Commercial Interior Painting', crumb='Commercial Interior Painting',
  h1='Commercial interior painting in Calgary.',
  lede='Offices, clinics, retail, restaurants and common areas — painted on your schedule, around your hours, with the paperwork a property manager expects.',
  hero='calgary-commercial-office-reception-painting-warm-greige-walls',
  intro='A commercial repaint has to look sharp and get out of the way. We scope the job in one site visit, quote it as a fixed price, and plan the work so your business keeps running — evenings, weekends and phased areas are normal for us. Low-odour, fast-cure coatings mean a reception can be painted Friday night and open Monday morning. Licensed, bonded, insured and WCB covered, with certificates sent before the first drop sheet goes down.',
  scope_h='Commercial painting, scoped and scheduled properly.',
  scope=[('Offices and reception areas','Open-plan floors, boardrooms, corridors and lobbies, with feature walls and brand colours matched from your guide.'),
         ('Clinics, salons and retail','Scuff-resistant, scrubbable finishes for high-traffic walls, and careful work around fixtures, millwork and equipment.'),
         ('Restaurants and hospitality','Durable, washable coatings for dining rooms and corridors, scheduled overnight so you never close for paint.'),
         ('Multi-family and property management','Hallways, stairwells, suite turnovers and amenity rooms, with one point of contact and clear reporting for strata and owners.')],
  gal_eye='Spaces we paint', gal_h='From clinic receptions to boardrooms.',
  gal_note='Finish concepts shown for inspiration, for the kinds of spaces we paint.',
  gallery=[('calgary-commercial-office-reception-painting-warm-greige-walls','Office lobby in warm greige with fresh white trim'),
           ('calgary-commercial-interior-painting-sage-green-medical-reception','Clinic reception and waiting area in sage green'),
           ('calgary-commercial-boardroom-painting-deep-teal-feature-wall','Boardroom with a deep teal feature wall'),
           ('calgary-restaurant-interior-painting-terracotta-dining-room','Restaurant dining room with terracotta accent walls'),
           ('calgary-retail-store-interior-painting-dusty-blue-boutique','Boutique retail space in dusty blue with white trim'),
           ('calgary-office-interior-painting-navy-blue-accent-wall','Open office with a matte navy feature wall'),
           ('calgary-salon-interior-painting-dusty-rose-walls-cabinets','Hair salon in dusty rose with painted cabinetry'),
           ('calgary-commercial-interior-painting-charcoal-hotel-hallway','Hotel corridor in charcoal grey with white trim'),
           ('calgary-beauty-salon-interior-painting-rose-styling-stations','Salon styling stations with painted cabinetry in muted pink'),
           ('calgary-hair-salon-interior-painting-blush-pink-vanities','Hair salon in blush pink with painted vanity cabinets')],
  faq_h='Commercial painting questions, answered.',
  faqs=[('Can you work after hours or on weekends?','Yes, and most commercial jobs are done that way. We quote evening, overnight and weekend work as standard and phase larger floors so no area is out of use for long.'),
        ('What do you need from us before you start?','Access, a colour decision, and any building rules on hours, elevators and loading. We supply insurance and WCB certificates, a schedule and a single site lead you can call.'),
        ('Will the smell affect staff or customers?','We use low- and zero-VOC coatings for occupied spaces. Most areas are usable within hours, and we ventilate and tidy before each day of business opens.'),
        ('Do you handle drywall repair and minor patching?','Yes. Holes, cracks, anchor damage and water stains are repaired, primed and blended as part of the job, so the finished wall reads as one surface.'),
        ('Do you do exterior commercial work as well?','Yes. We paint and repair stucco and EIFS on commercial buildings across Calgary, so one contractor can handle inside and out.')],
  rel=[('/interior-painting-calgary/','Interior Painting','Walls, ceilings, trim and cabinets in homes across Calgary.'),
       ('/exterior-painting-calgary/','Exterior Painting','Stucco, trim and siding, washed, primed and coated to last.'),
       ('/eifs-stucco-calgary/','EIFS Stucco','Insulated exterior finish systems, installed and repaired to spec.'),
       ('/stucco-repair-calgary/','Stucco Repair','Cracks, holes, bulging stucco and failing parging, matched to your wall.'),
       ('/stucco-painting-calgary/','Stucco Painting','Colour refresh or full re-coat, sealed for Calgary weather.'),
       ('/parging-calgary/','Parging','The foundation\'s protective skin, repaired or re-coated.')],
  contact_h='Tell us about the space.', msg_ph='e.g. 4,000 sq ft office, two boardrooms and reception, evenings only, brand colours attached…',
  promo_h='Property managers: one contractor, inside and out.',
 ),
}

def esc(s): return html.escape(s, quote=False)

def build(slug, p):
    url = f'{BASE}/{slug}/'
    s = TPL
    # head
    s = s.replace('Exterior Painting Calgary | Trim, Siding &amp; Stucco | Golden Trowel Stucco', p['title'])
    s = s.replace('Exterior painting in Calgary — washed, masked, primed where needed and finished properly. Stucco, trim and siding, by the crew that does the stucco work too.', p['desc'])
    s = s.replace(f'{BASE}/exterior-painting-calgary/', url)
    s = s.replace('/img/bg/hs8-covered-patio-stucco-calgary.webp', f'/img/interior/{p["hero"]}.webp')
    slides = [p['hero']] + [f for f,_ in p['gallery'] if f != p['hero']][:5]
    pics = ''.join(
        (f'<picture class="hs-pic on"><img src="/img/interior/{f}.webp" alt="" fetchpriority="high" width="1672" height="941"></picture>' if i == 0 else
         f'<picture class="hs-pic"><img data-src="/img/interior/{f}.webp" alt="" loading="lazy" width="1672" height="941"></picture>')
        for i, f in enumerate(slides))
    s = re.sub(r'<img class="phero-img" [^>]*>', f'<div class="phero-slides" id="heroSlides" data-every="5000" data-eager aria-hidden="true">{pics}</div>', s, count=1)
    # schema: swap Service, FAQ, Breadcrumb
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    g = json.loads(m.group(1))
    for node in g['@graph']:
        t = node.get('@type')
        if t == 'Service':
            node.update(name=p['name'], serviceType=p['name'], url=url, description=html.unescape(p['desc']))
        elif t == 'FAQPage':
            node['mainEntity'] = [{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in p['faqs']]
        elif t == 'BreadcrumbList':
            node['itemListElement'] = [{'@type':'ListItem','position':1,'name':'Home','item':BASE+'/'},
                                       {'@type':'ListItem','position':2,'name':'Painting','item':BASE+'/exterior-painting-calgary/'},
                                       {'@type':'ListItem','position':3,'name':p['crumb']}]
        elif t == 'HomeAndConstructionBusiness':
            items = node['hasOfferCatalog']['itemListElement']
            have = {i['itemOffered']['url'] for i in items}
            for h, t2 in PAINT_LINKS[1:]:
                if BASE+h not in have:
                    items.append({'@type':'Offer','itemOffered':{'@type':'Service','name':t2,'url':BASE+h}})
    s = s[:m.start(1)] + json.dumps(g, ensure_ascii=False) + s[m.end(1):]
    # hero
    s = s.replace('<span>/</span> <a href="/stucco-repair-calgary/">Stucco Services</a> <span>/</span> <span>Exterior Painting</span>',
                  f'<span>/</span> <a href="/exterior-painting-calgary/">Painting</a> <span>/</span> <span>{p["crumb"]}</span>')
    s = s.replace('<h1>Exterior painting in Calgary.</h1>', f'<h1>{p["h1"]}</h1>')
    s = s.replace('Prepared properly, masked carefully and coated to last — stucco, trim and siding, by the same crew that does our stucco work.', p['lede'])
    s = re.sub(r'<p class="lede-lg">.*?</p>', '<p class="lede-lg">'+esc(p['intro'])+'</p>', s, count=1, flags=re.S)
    # scope
    scope = ''.join(f'<div class="rb"><b>{esc(b)}</b><p>{esc(t)}</p></div>' for b,t in p['scope'])
    s = re.sub(r'<span class="eyebrow">What\'s in the scope</span><h2>.*?</h2></div></div><div class="rb-grid">.*?</div></div></section>',
               f'<span class="eyebrow">What\'s in the scope</span><h2>{esc(p["scope_h"])}</h2></div></div><div class="rb-grid">{scope}</div></div></section>', s, count=1, flags=re.S)
    # gallery -> concept grid
    tiles = ''.join(
        f'<a class="tile{" extra" if i >= 8 else ""}" href="/img/interior/{f}.webp" data-cap="{esc(c)}"><img src="/img/interior/t/{f}.webp" '
        f'srcset="/img/interior/t/{f}.webp 720w, /img/interior/{f}.webp 1600w" sizes="(max-width:700px) 50vw, 25vw" '
        f'alt="{esc(c)} — interior painting, Calgary" loading="lazy" decoding="async" width="720" height="540"><span class="tile-cap">{esc(c)}</span></a>'
        for i,(f,c) in enumerate(p['gallery']))
    s = re.sub(r'<section class="sec"><div class="shell">\s*<div class="sec-head"><div><span class="eyebrow">Recent work</span>.*?</section>',
               f'<section class="sec"><div class="shell">\n  <div class="sec-head"><div><span class="eyebrow">{p["gal_eye"]}</span><h2>{esc(p["gal_h"])}</h2></div>\n'
               f'  <button type="button" class="btn btn-dark" data-showcase>View all {len(p["gallery"])} finishes</button></div>\n'
               f'  <div class="grid-work" data-gallery>{tiles}</div>\n  <p class="qf-fine" style="margin-top:14px">{esc(p["gal_note"])}</p>\n</div></section>', s, count=1, flags=re.S)
    # faqs
    faqs = ''.join(f'<details class="faq"><summary>{esc(q)}<i aria-hidden="true"></i></summary><div class="faq-a"><p>{esc(a)}</p></div></details>' for q,a in p['faqs'])
    s = re.sub(r'<h2>Exterior Painting questions, answered.</h2></div>\s*<div class="faqs">.*?</div>\n</div></section>',
               f'<h2>{esc(p["faq_h"])}</h2></div>\n  <div class="faqs">{faqs}</div>\n</div></section>', s, count=1, flags=re.S)
    # related
    rel = ''.join(f'<a class="rel" href="{h}"><b>{esc(t)}</b><span>{esc(d)}</span></a>' for h,t,d in p['rel'])
    s = re.sub(r'<div class="rel-grid">.*?</div>\n</div></section>', f'<div class="rel-grid">{rel}</div>\n</div></section>', s, count=1, flags=re.S)
    # promo + contact
    s = s.replace('<h3>Seniors get 10% off our stucco services.</h3>', f'<h3>{esc(p["promo_h"])}</h3>')
    s = s.replace('<h2>Tell us what the wall is doing.</h2>', f'<h2>{esc(p["contact_h"])}</h2>')
    s = s.replace('placeholder="e.g. hairline cracks on the south wall, parging flaking at grade, a full colour change…"', f'placeholder="{esc(p["msg_ph"])}"')
    s = s.replace('data-subject="Website enquiry"', f'data-subject="{p["name"]} enquiry"')
    os.makedirs(slug, exist_ok=True)
    open(f'{slug}/index.html','w',encoding='utf-8').write(s)
    return s

for slug, p in PAGES.items():
    build(slug, p)

# ---- site-wide nav / drawer / footer ----
n=0
for f in glob.glob('**/*.html', recursive=True):
    s = open(f, encoding='utf-8').read(); o = s
    on = '/interior-painting' in f or 'exterior-painting-calgary' in f
    s = s.replace('<a href="/exterior-painting-calgary/" class="on">Exterior Painting</a>', nav_drop(True))
    s = s.replace('\n      <a href="/exterior-painting-calgary/">Exterior Painting</a>\n      <div class="drop">', '\n      '+nav_drop(on)+'\n      <div class="drop">')
    s = s.replace('\n  <a href="/exterior-painting-calgary/">Exterior Painting</a>\n  <p class="dgroup">Locations</p>', '\n  '+DRAWER+'\n  <p class="dgroup">Locations</p>')
    s = s.replace('<li><a href="/exterior-painting-calgary/">Exterior Painting</a></li></ul>', FOOT+'</ul>')
    if s != o:
        open(f,'w',encoding='utf-8').write(s); n+=1
print('nav updated in', n, 'files')

# ---- sitemap ----
sm = open('sitemap.xml').read()
for slug in PAGES:
    u = f'{BASE}/{slug}/'
    if u not in sm:
        sm = sm.replace('</urlset>', f'  <url><loc>{u}</loc><lastmod>2026-12-06</lastmod><priority>0.9</priority></url>\n</urlset>')
open('sitemap.xml','w').write(sm)
print('done')
