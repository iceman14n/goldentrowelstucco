import re, json, html, os
ROOT = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(ROOT, "dist")
B = "/golden2"; DOMAIN = "https://www.goldentrowelstucco.com"
SRC = "top-5-signs-you-need-immediate-stucco-repair"
slug = "calgary-stucco-before-and-after-transformations-video"
title = "Before and After: 8 Calgary Stucco Transformations (Video)"
desc = "A 36-second reel of real Calgary homes we've re-clad, repainted and repaired, plus the before and after photos of each one."
date = "2026-11-14"; datef = "November 14, 2026"
VIDEO = "golden-trowel-before-after-reel"
YT = os.environ.get("YT_ID", "")
def esc(s): return html.escape(s, quote=True)

PAIRS = [
 ("tudor-style-home-white-to-charcoal-acrylic-stucco", "Tudor-style two-storey, white to charcoal acrylic",
  "The red-taped windows in the before shot are our prep: every opening is masked and the old finish is checked for hollow spots before the new acrylic coat goes on. The half-timber trim was kept and painted to match."),
 ("arched-window-home-navy-stucco-reclad", "Arched-window home, re-clad in navy",
  "Scaffold up in the before photo; this was a full re-clad rather than a repaint. Navy is one of the most requested colours in Calgary right now, and acrylic holds a dark colour far better than a cement finish would."),
 ("stone-column-entry-brown-to-light-grey-stucco", "Stone-column entry, brown to light grey",
  "Same house, same stone, a different decade. The columns and arch were in good shape, so this was a surface repaint over sound stucco, done in two days."),
 ("garage-gable-brown-to-blue-grey-stucco", "Garage gable, brown to blue-grey",
  "The round-top detail over the door had hairline cracking that we filled and bridged before the colour went on, so the new finish doesn't telegraph the old cracks."),
 ("detached-garage-plywood-to-charcoal-stucco", "Detached garage, plywood to charcoal stucco",
  "New construction: paper, wire, base coat and a charcoal acrylic finish on a bare sheathed garage. The parging at the base was done in the same visit."),
 ("split-level-stucco-and-stone-renovation", "Split-level, stucco and stone renovation",
  "Brown siding and tired stucco to a blue-grey acrylic with a stone veneer base. The biggest visual change in this set, and the one that gets the most comments from neighbours."),
 ("bungalow-entry-dark-grey-to-white-stucco", "Bungalow entry, dark grey to white",
  "A repaint plus new railings. White shows every flaw, so the wall was patched and sanded smooth before the first coat."),
]

embed = (f'<div class="post-yt"><iframe src="https://www.youtube-nocookie.com/embed/{YT}" title="{esc(title)}" loading="lazy" '
         f'allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>'
         if YT else
         f'<video controls preload="none" playsinline poster="{B}/video/{VIDEO}-poster.jpg" width="1920" height="1080">'
         f'<source src="{B}/video/{VIDEO}.mp4" type="video/mp4"><source src="{B}/video/{VIDEO}.webm" type="video/webm"></video>')

pairs_html = ""
for i, (s, cap, note) in enumerate(PAIRS, 1):
    bf = f"{B}/img/blog/calgary-stucco-{s}-before-golden-trowel.webp"; af = f"{B}/img/blog/calgary-stucco-{s}-after-golden-trowel.webp"
    land = s in ('detached-garage-plywood-to-charcoal-stucco','split-level-stucco-and-stone-renovation')
    pairs_html += (f'<h2>{i}. {esc(cap)}</h2>'
                   f'<figure class="ba-pair{" wide" if land else ""}"><div><img src="{bf}" alt="Before: {esc(cap)}, Calgary" loading="lazy" decoding="async"><span>Before</span></div>'
                   f'<div><img src="{af}" alt="After: {esc(cap)}, Calgary" loading="lazy" decoding="async"><span class="a">After</span></div></figure>'
                   f'<p>{esc(note)}</p>')

body = f"""<figure class="post-video">{embed}<figcaption>Eight Calgary homes in 36 seconds. The first one is a single continuous drone shot of the same property, before and after.</figcaption></figure>
<p>Photos sell stucco better than words do, so here are the jobs from the reel with the before and after side by side. Every one of these is a Calgary home, photographed on site by our own crew, and every one was done on a fixed written price agreed before we started. Where a job had a wrinkle worth knowing about, we've said so under the photos.</p>
<h2>The drone shot</h2><p>The opening clip is one property: a three-storey infill with tan stucco and patched repairs, flown before and after a full navy acrylic re-clad from the same camera position. No editing trick beyond the cross-fade; the solar panels, the umbrella and the neighbour's deck are all in the same place.</p>
{pairs_html}
<h2>Thinking about your own house?</h2><p>Send us a photo of the wall you're not happy with and we'll tell you honestly whether it's a repaint, a repair or a re-clad, and roughly what each would run. Estimates are free, the quote is a fixed written price, and seniors save 10%.</p>
<p><a href="{B}/about/gallery/">See all the before and afters in the gallery →</a> · <a href="{B}/acrylic-stucco-calgary/">Acrylic stucco →</a> · <a href="{B}/#estimate">Request a free estimate →</a></p>"""

h = open(f"{D}/about/blog/{SRC}/index.html").read()
old_title = "Top 5 Signs You Need Immediate Stucco Repair"
old_desc_e = "Stucco is durable, but it tells you when it&#x27;s in trouble. Five warning signs that shouldn&#x27;t wait for next season."
old_desc = "Stucco is durable, but it tells you when it's in trouble. Five warning signs that shouldn't wait for next season."
h = h.replace(old_title, title).replace(old_desc_e, esc(desc)).replace(old_desc, desc)
h = h.replace(SRC, slug).replace("2025-04-26", date).replace("April 26, 2025", datef)
h = re.sub(r'<article class="prose">.*?</article>', '<article class="prose">' + body + '</article>', h, count=1, flags=re.S)
css = ('<style>.post-video{margin:0 0 34px}.post-video video,.post-yt{display:block;width:100%;aspect-ratio:16/9;height:auto;object-fit:cover;border-radius:14px;background:#0B1B33;box-shadow:0 18px 50px rgba(11,27,51,.28)}'
       '.post-yt{position:relative;aspect-ratio:16/9;overflow:hidden}.post-yt iframe{position:absolute;inset:0;width:100%;height:100%;border:0}'
       '.post-video figcaption{margin-top:12px;font-size:14.5px;color:#6B7A8D}'
       '.ba-pair{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:18px 0 14px}.ba-pair div{position:relative;border-radius:10px;overflow:hidden;background:#0B1B33;aspect-ratio:4/5}'
       '.ba-pair img{width:100%;height:100%;object-fit:cover;display:block}.ba-pair span{position:absolute;left:12px;top:12px;font:800 11.5px/1 Inter,sans-serif;letter-spacing:.18em;text-transform:uppercase;padding:8px 10px;border-radius:6px;background:rgba(11,27,51,.85);color:#F4EFE6}'
       '.ba-pair span.a{background:#E9A826;color:#0B1B33}.ba-pair.wide div{aspect-ratio:4/3}@media(max-width:560px){.ba-pair{gap:6px}.ba-pair div{aspect-ratio:3/4}.ba-pair.wide div{aspect-ratio:4/3}}</style></head>')
h = h.replace("</head>", css, 1)
h = h.replace(f'{DOMAIN}/img/hero/hero-1-blue-curved-stucco-home-aerial-calgary.webp', f'{DOMAIN}/video/{VIDEO}-poster.jpg')
vo = {"@type": "VideoObject", "name": title, "description": desc, "thumbnailUrl": f"{DOMAIN}/video/{VIDEO}-poster.jpg",
      "uploadDate": date, "duration": "PT36S", "contentUrl": f"{DOMAIN}/video/{VIDEO}.mp4", "publisher": {"@id": f"{DOMAIN}/#business"}}
if YT: vo["embedUrl"] = f"https://www.youtube.com/embed/{YT}"
h = re.sub(r'(<script type="application/ld\+json">\{"@context": "https://schema.org", "@graph": \[)', lambda m: m.group(1) + json.dumps(vo) + ", ", h, count=1)
os.makedirs(f"{D}/about/blog/{slug}", exist_ok=True); open(f"{D}/about/blog/{slug}/index.html", "w").write(h)
idx = f"{D}/about/blog/index.html"; s = open(idx).read()
card = (f'<article class="post"><a href="{B}/about/blog/{slug}/"><time datetime="{date}">{datef}</time><h3>{esc(title)}</h3>'
        f'<p>{esc(desc)}</p><span class="svc-go">Watch &amp; read →</span></a></article>')
if slug not in s: s = s.replace('<article class="post">', card + '<article class="post">', 1); open(idx, "w").write(s)
sm = f"{D}/sitemap.xml"; t = open(sm).read()
if slug not in t:
    t = t.replace("</urlset>", f"  <url><loc>{DOMAIN}/about/blog/{slug}/</loc><lastmod>{date}</lastmod><priority>0.7</priority></url>\n</urlset>"); open(sm, "w").write(t)
print("post written", slug)
