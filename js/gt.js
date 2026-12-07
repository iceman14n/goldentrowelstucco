/* Golden Trowel Stucco — site script. No dependencies. */
(function () {
  "use strict";
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---- sticky header state ---- */
  var hdr = $("#hdr");
  if (hdr) {
    var onScroll = function () { hdr.classList.toggle("stuck", window.scrollY > 10); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---- mobile drawer ---- */
  var drawer = $("#drawer"), burger = $(".burger");
  if (drawer && burger) {
    var open = function (o) {
      drawer.classList.toggle("open", o);
      burger.setAttribute("aria-expanded", o ? "true" : "false");
      document.body.style.overflow = o ? "hidden" : "";
    };
    burger.addEventListener("click", function () { open(!drawer.classList.contains("open")); });
    $(".x", drawer).addEventListener("click", function () { open(false); });
    $$("a", drawer).forEach(function (a) { a.addEventListener("click", function () { open(false); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") open(false); });
  }

  /* ---- dropdown menus: keyboard/touch support alongside the CSS hover ---- */
  $$(".drop > button").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      var panel = btn.nextElementSibling, isOpen = btn.getAttribute("aria-expanded") === "true";
      $$(".drop > button").forEach(function (b) { b.setAttribute("aria-expanded", "false"); b.nextElementSibling.style.cssText = ""; });
      if (!isOpen) { btn.setAttribute("aria-expanded", "true"); panel.style.cssText = "opacity:1;visibility:visible;transform:none"; }
    });
  });
  document.addEventListener("click", function (e) {
    if (e.target.closest(".drop")) return;
    $$(".drop > button").forEach(function (b) { b.setAttribute("aria-expanded", "false"); b.nextElementSibling.style.cssText = ""; });
  });


  /* ---- video: attach straight away and play as soon as the browser allows.
         Stills keep running until the video is genuinely playing, so a blocked
         autoplay (Brave, Low Power Mode) degrades to the slideshow rather than a black box. ---- */
  /* ---- video: the markup carries autoplay/muted/playsinline and real <source>s,
         so the browser's own muted-autoplay path applies. JS only retries after a
         gesture and swaps the slideshow out once the video is genuinely playing. ---- */
  var GESTURES = ["touchstart", "pointerdown", "click", "scroll", "keydown"];
  var kick = function (v) {
    var go = function () { var p = v.play(); if (p && p.catch) p.catch(function () {}); };
    go();
    var once = function () { go(); GESTURES.forEach(function (ev) { window.removeEventListener(ev, once); }); };
    GESTURES.forEach(function (ev) { window.addEventListener(ev, once, { passive: true }); });
  };

  /* Data Saver (Android: Settings > Connections > Data usage > Data saver, or the
     browser's own) makes Chrome refuse muted autoplay outright, and the point of the
     setting is to not spend the visitor's data. So don't fight it: drop the sources
     so nothing downloads and let the slideshow be the hero. Same for reduced motion. */
  var conn = navigator.connection || navigator.webkitConnection || null;
  var saveData = !!(conn && conn.saveData);
  var noVideo = saveData || reduce;

  var videoOn = false;
  var heroOff = function () {                                  /* give the hero back to the stills */
    videoOn = false; if (heroEl) heroEl.classList.remove("has-video");
  };
  try {
    var heroEl = $(".hero");
    $$(".hero-video").forEach(function (v) {
      if (noVideo) {
        v.removeAttribute("autoplay"); v.pause();
        v.innerHTML = ""; v.preload = "none"; v.removeAttribute("poster");
        try { v.load(); } catch (e) {}
        return;
      }
      var mark = function () {
        if (getComputedStyle(v).display === "none") return;   /* the hidden variant doesn't count */
        if (v.paused || !v.currentTime) return;
        videoOn = true; if (heroEl) heroEl.classList.add("has-video");
      };
      v.addEventListener("playing", mark);
      v.addEventListener("timeupdate", mark);                 /* catch a start that beat this script */
      /* a stall or a decode failure mid-play hands the hero back to the stills */
      ["error", "stalled", "abort", "emptied"].forEach(function (ev) {
        v.addEventListener(ev, function () { if (getComputedStyle(v).display !== "none") heroOff(); });
      });
      v.addEventListener("pause", function () {
        if (!document.hidden && getComputedStyle(v).display !== "none") heroOff();
      });
      if (getComputedStyle(v).display !== "none") { kick(v); mark(); }
    });
    /* nothing playing a few seconds in: whatever the reason -- blocked autoplay, a
       codec the device won't take, a dead connection -- the stills carry the hero. */
    if (!noVideo) setTimeout(function () { if (!videoOn) heroOff(); }, 4500);
    var sectionVids = $$("video.vid, video.vid-card");
    if (sectionVids.length && !noVideo && "IntersectionObserver" in window) {
      var vio = new IntersectionObserver(function (es) {
        es.forEach(function (en) { if (en.isIntersecting) kick(en.target); else en.target.pause(); });
      }, { threshold: 0.2, rootMargin: "300px 0px" });
      sectionVids.forEach(function (v) { v.removeAttribute("autoplay"); vio.observe(v); });
    }
    document.addEventListener("visibilitychange", function () {
      $$("video").forEach(function (v) { if (document.hidden) v.pause(); });
    });
  } catch (e) { if (window.console) console.warn("video init", e); }

  /* ---- keep the page in frame on phones: no pinch or double-tap zoom ---- */
  ["gesturestart", "gesturechange"].forEach(function (ev) { document.addEventListener(ev, function (e) { e.preventDefault(); }, { passive: false }); });
  document.addEventListener("touchmove", function (e) { if (e.scale && e.scale !== 1) e.preventDefault(); }, { passive: false });

  /* ---- top-bar promotion: one line fades to the next. Every line is in the markup,
         so it all gets crawled; reduced motion just holds the first a lot longer. ---- */
  var promoBox = $("[data-promo]");
  if (promoBox) {
    var lines = $$(".pm", promoBox);
    if (lines.length > 1) {
      var pi = 0;
      setInterval(function () {
        if (document.hidden) return;
        lines[pi].classList.remove("on");
        pi = (pi + 1) % lines.length;
        lines[pi].classList.add("on");
      }, reduce ? 12000 : 6000);
    }
  }

  /* ---- Ken Burns slideshow: the baseline hero; steps aside only if video plays ---- */
  var slideBox = $("#heroSlides");
  if (slideBox) {
    var slides = $$(".hs-pic", slideBox);
    if (slides.length > 1) {
      /* Reduced motion keeps the pan-and-zoom off (the CSS handles that) but the
         stills still cross-fade, slowly -- otherwise the hero is one frozen frame. */
      var idx = 0, timer = null, every = reduce ? 14000 : (parseInt(slideBox.getAttribute("data-every"), 10) || 9000);
      var hydrate = function (pic) {   /* stills 2..n ship with data-src so they don't load behind the video */
        if (!pic || pic.getAttribute("data-live")) return;
        $$("source[data-srcset]", pic).forEach(function (so) { so.setAttribute("srcset", so.getAttribute("data-srcset")); });
        var im = $("img[data-src]", pic); if (im) im.setAttribute("src", im.getAttribute("data-src"));
        pic.setAttribute("data-live", "1");
      };
      var step = function () {
        if (videoOn) return;
        var prev = slides[idx];
        prev.classList.remove("on"); prev.classList.add("leaving");   /* keep its pan running while it fades */
        setTimeout(function () { prev.classList.remove("leaving"); }, 2000);
        idx = (idx + 1) % slides.length;
        hydrate(slides[idx]); hydrate(slides[(idx + 1) % slides.length]);
        slides[idx].classList.add("on");
      };
      /* if the video never takes over, warm the next still ahead of the first fade */
      setTimeout(function () { if (!videoOn) hydrate(slides[1]); }, 2500);
      if (slideBox.hasAttribute("data-eager")) {   /* service pages: decode every still before it is due */
        window.addEventListener("load", function () { setTimeout(function () { slides.forEach(hydrate); }, 800); });
      }
      var start = function () { if (!timer) timer = setInterval(step, every); };
      var stop = function () { clearInterval(timer); timer = null; };
      document.addEventListener("visibilitychange", function () { if (document.hidden) stop(); else start(); });
      start();
    }
  }

  /* ---- before/after compare: range input drives the clip ---- */
  $$(".cmp").forEach(function (cmp) {
    var after = $(".after", cmp), handle = $(".handle", cmp), range = $("input[type=range]", cmp);
    if (!after || !handle || !range) return;
    var tagB = $(".tag-b", cmp), tagA = $(".tag-a", cmp);
    var set = function (v) {
      after.style.clipPath = "inset(0 0 0 " + v + "%)";
      handle.style.left = v + "%";
      /* light the label for whichever photo is mostly on screen; neutral near the middle */
      if (tagB && tagA) {
        var b = v > 58, a = v < 42;
        tagB.classList.toggle("on", b); tagB.classList.toggle("off", a);
        tagA.classList.toggle("on", a); tagA.classList.toggle("off", b);
      }
    };
    var apply = function (v) { range.value = v; set(v); };
    range.addEventListener("input", function () { set(+range.value); });
    set(+range.value);

    /* Scroll-linked: as the card travels up the screen the handle sweeps from mostly
       "before" to mostly "after", so the change happens without anyone dragging. The
       first touch of the control hands it over to the visitor for good. */
    if (reduce) return;
    var manual = false, ticking = false;
    var release = function () { manual = true; cmp.classList.remove("auto"); };
    ["pointerdown", "touchstart", "keydown"].forEach(function (ev) { cmp.addEventListener(ev, release, { passive: true }); });
    range.addEventListener("input", release);
    var easeIO = function (t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; };
    var sync = function () {
      ticking = false;
      if (manual) return;
      var r = cmp.getBoundingClientRect(), vh = window.innerHeight;
      if (r.bottom < 0 || r.top > vh) return;
      var p = (vh - r.top) / (vh + r.height);          /* 0 = entering at the bottom, 1 = leaving at the top */
      var k = Math.min(1, Math.max(0, (p - 0.18) / 0.5)); /* the sweep happens through the middle of the trip */
      apply(Math.round(92 - 84 * easeIO(k)));
    };
    var onScroll = function () { if (!ticking) { ticking = true; requestAnimationFrame(sync); } };
    cmp.classList.add("auto");
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    sync();
  });

  /* ---- gallery filters ---- */
  $$(".gfilter").forEach(function (bar) {
    var wrap = bar.parentNode, grid = $(".grid-work", wrap), out = $(".gcount", wrap);
    if (!grid) return;
    var items = $$(".tile", grid);
    var label = { all: "", homes: "home", commercial: "commercial", stone: "stone & brick", progress: "on-the-job", "before-after": "before & after" };
    $$("button", bar).forEach(function (btn) {
      btn.addEventListener("click", function () {
        var f = btn.getAttribute("data-filter"), n = 0;
        $$("button", bar).forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
        items.forEach(function (it) {
          var show = f === "all" || (" " + it.getAttribute("data-tags") + " ").indexOf(" " + f + " ") > -1;
          it.hidden = !show; if (show) n++;
        });
        if (out) out.textContent = f === "all" ? "Showing all " + n + " photos" : "Showing " + n + " " + label[f] + " photos";
      });
    });
  });

  /* ---- lightbox: pages through the visible tiles of the set that was clicked ---- */
  var sets = $$("[data-gallery]");
  if (sets.length) {
    var icon = function (d) {
      return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + d + '"/></svg>';
    };
    var box = document.createElement("div");
    box.className = "lb";
    box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true"); box.setAttribute("aria-label", "Photo viewer");
    box.innerHTML = '<button class="x" type="button" aria-label="Close">' + icon("M6 6l12 12M18 6L6 18") + '</button>' +
      '<button class="pv" type="button" aria-label="Previous photo">' + icon("M15 5l-7 7 7 7") + '</button>' +
      '<button class="nx" type="button" aria-label="Next photo">' + icon("M9 5l7 7-7 7") + '</button>' +
      '<figure><img alt=""><figcaption><span class="cap"></span><b class="ct"></b></figcaption></figure>';
    document.body.appendChild(box);
    var img = $("img", box), cap = $(".cap", box), ct = $(".ct", box);
    var list = [], cur = 0, opener = null, tx = null;

    var show = function (i) {
      cur = (i + list.length) % list.length;
      var a = list[cur], thumb = $("img", a);
      img.src = a.getAttribute("href");
      img.alt = thumb ? thumb.alt : "";
      cap.textContent = a.getAttribute("data-cap") || "";
      ct.textContent = (cur + 1) + " / " + list.length;
      var nx = list[(cur + 1) % list.length];
      if (nx) { var pre = new Image(); pre.src = nx.getAttribute("href"); }
    };
    var openAt = function (set, a) {
      list = $$(".tile", set).filter(function (x) { return !x.hidden; });
      opener = a; show(list.indexOf(a));
      box.classList.add("open"); document.body.style.overflow = "hidden";
      $(".x", box).focus();
    };
    var close = function () {
      box.classList.remove("open"); document.body.style.overflow = ""; img.removeAttribute("src");
      if (opener) opener.focus();
    };
    $$("[data-showcase]").forEach(function (b) {
      b.addEventListener("click", function () {
        var set = sets[0], first = $$(".tile", set).filter(function (x) { return !x.hidden; })[0];
        if (first) openAt(set, first);
      });
    });
    sets.forEach(function (set) {
      $$(".tile", set).forEach(function (a) {
        a.addEventListener("click", function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey) return;
          e.preventDefault(); openAt(set, a);
        });
      });
    });
    $(".x", box).addEventListener("click", close);
    $(".pv", box).addEventListener("click", function () { show(cur - 1); });
    $(".nx", box).addEventListener("click", function () { show(cur + 1); });
    box.addEventListener("click", function (e) { if (e.target === box || e.target.tagName === "FIGURE") close(); });
    document.addEventListener("keydown", function (e) {
      if (!box.classList.contains("open")) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowRight") show(cur + 1);
      else if (e.key === "ArrowLeft") show(cur - 1);
      else if (e.key === "Tab") {
        var f = $$("button", box), i = f.indexOf(document.activeElement);
        e.preventDefault(); f[(i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus();
      }
    });
    box.addEventListener("touchstart", function (e) { tx = e.touches[0].clientX; }, { passive: true });
    box.addEventListener("touchend", function (e) {
      if (tx === null) return;
      var dx = e.changedTouches[0].clientX - tx; tx = null;
      if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1));
    });
  }

  /* ---- forms: validate, then submit via endpoint if set, else the visitor's mail app ---- */
  var FORM_ENDPOINT = "https://api.web3forms.com/submit";   /* delivers to info@goldentrowelstucco.com */
  var FORM_ACCESS_KEY = "adfa11b2-0f93-4db4-a702-6a5f6f78891c";   /* public key, by design */

  $$("form[data-form]").forEach(function (form) {
    var sent = $(".sent", form.parentNode);
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (form.company && form.company.value) return; /* honeypot */
      var ok = true;
      $$(".fld[data-req]", form).forEach(function (f) {
        var inp = $("input,textarea", f);
        var bad = !inp.value.trim() || (f.hasAttribute("data-email") && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(inp.value));
        f.classList.toggle("bad", bad);
        if (bad) ok = false;
      });
      if (!ok) { var first = $(".fld.bad input,.fld.bad textarea", form); if (first) first.focus(); return; }

      var d = new FormData(form);
      var subject = form.getAttribute("data-subject") || "Website enquiry";
      var lines = [];
      d.forEach(function (v, k) { if (k !== "company" && v) lines.push(k.charAt(0).toUpperCase() + k.slice(1) + ": " + v); });
      lines.push("Page: " + location.href);
      var done = function () { form.style.display = "none"; if (sent) sent.classList.add("show"); };
      var mailto = function () {
        location.href = "mailto:info@goldentrowelstucco.com?subject=" + encodeURIComponent(subject) +
          "&body=" + encodeURIComponent(lines.join("\n"));
        done();
      };
      if (FORM_ENDPOINT) {
        var payload = {}; d.forEach(function (v, k) { payload[k] = v; });
        payload.subject = subject + " \u2014 goldentrowelstucco.com"; payload.page = location.href;
        payload.from_name = "Golden Trowel website"; if (payload.email) payload.replyto = payload.email; payload.botcheck = "";
        if (FORM_ACCESS_KEY) payload.access_key = FORM_ACCESS_KEY;
        fetch(FORM_ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(payload) })
          .then(function (r) {
            if (!r.ok) throw new Error(r.status);
            done();
            /* lead record for Google Ads enhanced conversions (read by the GTM "UPD – Lead" variable),
               then the event the GTM form-conversion tags fire on */
            try {
              var ph = String(payload.phone || "").replace(/\D/g, "");
              if (ph.length === 10) ph = "1" + ph;
              window.sessionStorage.setItem("gt_lead", JSON.stringify({
                email: String(payload.email || "").trim().toLowerCase(),
                phone: ph ? "+" + ph : ""
              }));
            } catch (e) {}
            (window.dataLayer = window.dataLayer || []).push({ event: "quote_submitted", form: subject });
          })
          .catch(mailto);
      } else { mailto(); }
    });
    $$(".fld input,.fld textarea", form).forEach(function (i) {
      i.addEventListener("input", function () { i.closest(".fld").classList.remove("bad"); });
    });
  });

  /* ---- section videos: play only while on screen ---- */
  var vids = $$("video.vid, video.vid-card");
  if (vids.length && "IntersectionObserver" in window) {
    var vio = new IntersectionObserver(function (es) {
      es.forEach(function (en) { var v = en.target; if (en.isIntersecting) { v.play && v.play().catch(function () {}); } else { v.pause(); } });
    }, { threshold: 0.25 });
    vids.forEach(function (v) {
      var rate = parseFloat(v.getAttribute("data-rate"));
      if (rate) { var setRate = function () { try { v.playbackRate = rate; } catch (e) {} }; setRate(); v.addEventListener("loadedmetadata", setRate); v.addEventListener("play", setRate); }
      if (reduce) { v.removeAttribute("autoplay"); v.pause(); } else vio.observe(v);
    });
  }


  /* ---- quote / consultation buttons: scroll to the form on this page; only leave the page if it has none ---- */
  $$('a[href$="#estimate"]').forEach(function (a) {
    a.addEventListener("click", function (e) {
      var form = $("form[data-form]");
      if (!form || form.style.display === "none") return; /* no form here: follow the link home */
      e.preventDefault();
      var hdr = $("#hdr"), off = (hdr ? hdr.getBoundingClientRect().height : 0) + 16;
      var top = form.getBoundingClientRect().top + window.scrollY - off;
      window.scrollTo({ top: top, behavior: reduce ? "auto" : "smooth" });
      var first = $("input:not([type=hidden])", form);
      if (first) setTimeout(function () { first.focus({ preventScroll: true }); }, reduce ? 0 : 500);
      var dr = $("#drawer"); if (dr && dr.classList.contains("open")) { dr.classList.remove("open"); document.body.style.overflow = ""; }
    });
  });

  /* ---- reveal on scroll ---- */
  var revealSel = ".sec-head, .split-txt, .split-img, .svc, .step, .rev-grid .rev, .aud, .adv, .rb, .rel, .post, .faqs, .card-form, .band-in, .grid-work, .prose, .trust";
  var els = $$(revealSel);
  if ("IntersectionObserver" in window && !reduce) {
    els.forEach(function (el, i) { el.classList.add("rv"); el.style.transitionDelay = (Math.min(i % 4, 3) * 60) + "ms"; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { threshold: 0.06, rootMargin: "0px 0px -50px 0px" });
    els.forEach(function (el) { io.observe(el); });
  }

  /* ---- parallax on band photos: transform only, batched, off on mobile / reduced motion ---- */
  var px = $$("[data-px]");
  if (px.length && !reduce && !window.matchMedia("(max-width:760px)").matches) {
    var ticking = false;
    var update = function () {
      var vh = window.innerHeight;
      px.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom < -300 || r.top > vh + 300) return;
        var rate = parseFloat(el.getAttribute("data-px")) || 0.12;
        var off = Math.max(-55, Math.min(55, (r.top + r.height / 2 - vh / 2) * rate * -1));
        el.style.transform = "translate3d(0," + off.toFixed(1) + "px,0)";
      });
      ticking = false;
    };
    var req = function () { if (!ticking) { requestAnimationFrame(update); ticking = true; } };
    window.addEventListener("scroll", req, { passive: true });
    window.addEventListener("resize", req, { passive: true });
    update();
  }
})();
