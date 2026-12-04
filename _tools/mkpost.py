import re, json, html, datetime, os, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(ROOT, "dist")
B = "/golden2"; DOMAIN = "https://www.goldentrowelstucco.com"
SRC = "top-5-signs-you-need-immediate-stucco-repair"
slug = "7-stucco-warning-signs-calgary-homeowners-video"
title = "7 Stucco Warning Signs Your House Is Showing You (Video)"
desc = "A two-minute animated walkthrough of the seven stucco problems we see most on Calgary homes, what each one means, and which ones can wait."
date = "2026-11-14"; datef = "November 14, 2026"
VIDEO = "golden-trowel-7-stucco-warning-signs"
YT = os.environ.get("YT_ID", "")   # set after upload to swap in the YouTube embed

def esc(s): return html.escape(s, quote=True)

embed = (f'<div class="post-yt"><iframe src="https://www.youtube-nocookie.com/embed/{YT}" title="{esc(title)}" loading="lazy" '
         f'allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>'
         if YT else
         f'<video controls preload="none" playsinline poster="{B}/video/{VIDEO}-poster.jpg" width="1920" height="1080">'
         f'<source src="{B}/video/{VIDEO}.mp4" type="video/mp4"><source src="{B}/video/{VIDEO}.webm" type="video/webm"></video>')

body = f"""<figure class="post-video">{embed}<figcaption>Seven stucco warning signs, in under two minutes. Narrated; captions in the text below.</figcaption></figure>
<p>Stucco fails quietly. By the time a wall looks bad from the street, water has usually been getting behind the finish for a season or two. The video above walks through the seven things we look for on every estimate in Calgary, and the notes below say what each one usually means and how urgent it is.</p>
<h2>1. Hairline cracks</h2><p>The most common thing we're called about, and most of the time it's cosmetic: stucco is a cement product, and fine shrinkage cracks are normal. The test is simple. If a loonie fits into the crack, it's wide enough to let water behind the wall, and it should be sealed before winter. Below that width, we usually tell people to watch it and photograph it once a year.</p>
<h2>2. Stair-step or wide cracks</h2><p>A crack that steps diagonally across the wall, or one wider than a few millimetres, is following something underneath: a joint in the sheathing, a header over a window, or movement in the foundation. These aren't a stucco problem so much as a stucco <em>symptom</em>, and they're worth a look sooner rather than later. We'll tell you honestly if it's a repair for us or a question for an engineer first.</p>
<h2>3. Stains and white, chalky streaks</h2><p>Dark runs under a window sill mean water is tracking down the wall instead of being kicked away from it. White, powdery streaks (efflorescence) mean water is moving <em>through</em> the stucco and leaving minerals behind as it dries. In both cases the fix starts with finding where the water gets in, not with painting over the mark.</p>
<h2>4. Bulging, or a hollow sound when you tap</h2><p>Knock on the wall with a knuckle. Solid stucco sounds solid. A hollow, drum-like note means the finish has separated from the base behind it, almost always because moisture got in and froze. A bulge you can see is the same problem further along. This one doesn't get better on its own, and a bulged section can come off the wall in a chinook.</p>
<h2>5. Hail dents and woodpecker holes</h2><p>Calgary's hail season leaves pockmarks in the finish coat; northern flickers and other woodpeckers go further and drill right through it. Either way the base coat and the paper behind it are now exposed. A small patch in the fall is a few hundred dollars. The same hole after a winter of freeze-thaw is a bigger job.</p>
<h2>6. Cracked caulking around windows and doors</h2><p>The sealant where stucco meets a window frame does more work than any other part of the wall, and Calgary's freeze-thaw cycle, with dozens of swings through zero every winter, wears it out faster than almost anywhere in the country. Look for sealant that's cracked, pulled away from one side, or gone hard and shiny. Re-caulking is inexpensive and prevents most of the problems above.</p>
<h2>7. Crumbling parging at the foundation</h2><p>Parging is the thin cement coat over the exposed concrete at grade. It takes snow, road salt and splash-back all winter, so it's usually the first thing on the house to flake. It's also one of the cheapest things to fix early. Left alone, water and salt get into the concrete itself.</p>
<h2>Which ones can wait?</h2><p>Hairline cracks below coin width, and a bit of surface staining, can usually wait for a convenient season. Anything hollow, bulging, stair-stepped, or open to the base coat should be looked at before the next winter. If you're not sure which you've got, send us a photo. We'll tell you honestly whether it can wait, and if it can't, you'll get a fixed written price before anyone picks up a trowel.</p>
<p><a href="{B}/stucco-repair-calgary/">Stucco repair in Calgary →</a> · <a href="{B}/parging-calgary/">Parging →</a> · <a href="{B}/#estimate">Request a free estimate →</a></p>"""

h = open(f"{D}/about/blog/{SRC}/index.html").read()
old_title = "Top 5 Signs You Need Immediate Stucco Repair"
old_desc_e = "Stucco is durable, but it tells you when it&#x27;s in trouble. Five warning signs that shouldn&#x27;t wait for next season."
old_desc = "Stucco is durable, but it tells you when it's in trouble. Five warning signs that shouldn't wait for next season."
h = h.replace(old_title, title).replace(old_desc_e, esc(desc)).replace(old_desc, desc)
h = h.replace(SRC, slug).replace("2025-04-26", date).replace("April 26, 2025", datef)
h = re.sub(r'<article class="prose">.*?</article>', '<article class="prose">' + body + '</article>', h, count=1, flags=re.S)
# video styles (scoped to the post; nothing else on the site changes)
css = ('<style>.post-video{margin:0 0 34px}.post-video video,.post-yt{display:block;width:100%;aspect-ratio:16/9;height:auto;object-fit:cover;border-radius:14px;background:#0B1B33;box-shadow:0 18px 50px rgba(11,27,51,.28)}'
       '.post-yt{position:relative;aspect-ratio:16/9;overflow:hidden}.post-yt iframe{position:absolute;inset:0;width:100%;height:100%;border:0}'
       '.post-video figcaption{margin-top:12px;font-size:14.5px;color:#6B7A8D}</style></head>')
h = h.replace("</head>", css, 1)
# og image -> poster; json-ld image + VideoObject
h = h.replace(f'{DOMAIN}/img/hero/hero-1-blue-curved-stucco-home-aerial-calgary.webp', f'{DOMAIN}/video/{VIDEO}-poster.jpg')
vo = {"@type": "VideoObject", "name": title, "description": desc, "thumbnailUrl": f"{DOMAIN}/video/{VIDEO}-poster.jpg",
      "uploadDate": date, "duration": "PT1M48S", "contentUrl": f"{DOMAIN}/video/{VIDEO}.mp4",
      "publisher": {"@id": f"{DOMAIN}/#business"}}
if YT: vo["embedUrl"] = f"https://www.youtube.com/embed/{YT}"
h = re.sub(r'(<script type="application/ld\+json">\{"@context": "https://schema.org", "@graph": \[)', lambda m: m.group(1) + json.dumps(vo) + ", ", h, count=1)
os.makedirs(f"{D}/about/blog/{slug}", exist_ok=True)
open(f"{D}/about/blog/{slug}/index.html", "w").write(h)

# blog index: prepend card
idx = f"{D}/about/blog/index.html"; s = open(idx).read()
card = (f'<article class="post"><a href="{B}/about/blog/{slug}/"><time datetime="{date}">{datef}</time><h3>{esc(title)}</h3>'
        f'<p>{esc(desc)}</p><span class="svc-go">Watch &amp; read →</span></a></article>')
if slug not in s:
    s = s.replace('<article class="post">', card + '<article class="post">', 1); open(idx, "w").write(s)
# sitemap
sm = f"{D}/sitemap.xml"; t = open(sm).read()
if slug not in t:
    t = t.replace("</urlset>", f"  <url><loc>{DOMAIN}/about/blog/{slug}/</loc><lastmod>{date}</lastmod><priority>0.7</priority></url>\n</urlset>")
    open(sm, "w").write(t)
print("post written:", f"{D}/about/blog/{slug}/index.html", "yt:", YT or "(self-hosted mp4)")
