"""Launch fixes applied in place to dist/ (staging). Idempotent."""
import re, os, glob
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")
GTM = "GTM-NSFRKFX3"
pages = glob.glob(f"{D}/**/*.html", recursive=True)

gtm_head = (f"<!-- Google Tag Manager --><script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});"
            f"var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;"
            f"f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM}');</script><!-- End Google Tag Manager -->")
gtm_body = (f'<!-- Google Tag Manager (noscript) --><noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" '
            f'style="display:none;visibility:hidden"></iframe></noscript><!-- End Google Tag Manager (noscript) -->')

n_gtm = n_rev = 0
for p in pages:
    h = open(p).read(); o = h
    if GTM not in h:
        h = h.replace("<head>", "<head>" + gtm_head, 1)
        h = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + gtm_body, h, count=1)
        n_gtm += 1
    # review count: 84 -> 100+ (Google shows 118 at 4.6 as of Nov 2026)
    h2 = re.sub(r"Rated 4\.6 by 84 (Calgary|local) clients", r"Rated 4.6 by 100+ \1 clients", h)
    h2 = h2.replace("84 reviews", "100+ reviews").replace('"reviewCount": "84"', '"reviewCount": "118"').replace('"ratingCount": "84"', '"ratingCount": "118"')
    if h2 != h: n_rev += 1; h = h2
    if h != o: open(p, "w").write(h)
print("gtm added on", n_gtm, "pages; review count updated on", n_rev)

# homepage weight: section videos no longer autoplay (the IntersectionObserver starts them),
# Ken Burns stills 2..10 deferred until the slideshow actually needs them.
idx = f"{D}/index.html"; h = open(idx).read()
h = h.replace('<video class="vid" autoplay muted', '<video class="vid" muted').replace('<video class="vid-card" autoplay muted', '<video class="vid-card" muted')
pics = re.findall(r'<picture class="hs-pic[^"]*">.*?</picture>', h, re.S)
for pic in pics[1:]:
    new = pic.replace(' srcset="', ' data-srcset="').replace('<img class="hero-img" src="', '<img class="hero-img" data-src="')
    new = new.replace(' loading="lazy"', "")
    h = h.replace(pic, new)
open(idx, "w").write(h)
# other pages with section videos
for p in pages:
    h = open(p).read(); h2 = h.replace('<video class="vid" autoplay muted', '<video class="vid" muted').replace('<video class="vid-card" autoplay muted', '<video class="vid-card" muted')
    if h2 != h: open(p, "w").write(h2)

js = f"{D}/js/gt.js"; s = open(js).read()
if "hydrate(" not in s:
    s = s.replace("""      var idx = 0, timer = null, every = reduce ? 14000 : 9000;
      var step = function () {
        if (videoOn) return;
        slides[idx].classList.remove("on");
        idx = (idx + 1) % slides.length;
        slides[idx].classList.add("on");
      };""", """      var idx = 0, timer = null, every = reduce ? 14000 : 9000;
      var hydrate = function (pic) {   /* stills 2..n ship with data-src so they don't load behind the video */
        if (!pic || pic.getAttribute("data-live")) return;
        $$("source[data-srcset]", pic).forEach(function (so) { so.setAttribute("srcset", so.getAttribute("data-srcset")); });
        var im = $("img[data-src]", pic); if (im) im.setAttribute("src", im.getAttribute("data-src"));
        pic.setAttribute("data-live", "1");
      };
      var step = function () {
        if (videoOn) return;
        slides[idx].classList.remove("on");
        idx = (idx + 1) % slides.length;
        hydrate(slides[idx]); hydrate(slides[(idx + 1) % slides.length]);
        slides[idx].classList.add("on");
      };
      /* if the video never takes over, warm the next still ahead of the first fade */
      setTimeout(function () { if (!videoOn) hydrate(slides[1]); }, 2500);""")
    # the section-video observer: start playback on intersect even without the autoplay attribute (already does via v.play())
    open(js, "w").write(s)
print("homepage: section videos no longer autoplay; hero stills 2-10 deferred")

# dead weight: delete unreferenced files under img/ and video/
blob = "".join(open(f, errors="ignore").read() for f in glob.glob(f"{D}/**/*", recursive=True) if f.endswith((".html", ".css", ".js", ".xml", ".webmanifest")))
dead = []
for f in glob.glob(f"{D}/**/*.*", recursive=True):
    rel = os.path.relpath(f, D); top = rel.split("/")[0]
    if top not in ("img", "video"): continue
    stem = os.path.basename(rel); stem2 = re.sub(r"-(wide|tablet|phone|poster)\.(mp4|webm|jpg)$", "", stem).rsplit(".", 1)[0]
    if stem not in blob and stem2 not in blob: dead.append(f)
tot = sum(os.path.getsize(f) for f in dead)
for f in dead: os.remove(f)
print("removed", len(dead), "unreferenced files,", round(tot / 1e6, 1), "MB")
