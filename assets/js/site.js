/* Clipit Store site behaviour: product page order button, banner effects. */
(function () {
  var I = window.I18N, WA = I.wa;
  var lang = document.documentElement.lang === "ml" ? "ml" : "en";
  var P = window.PRODUCT || null;

  function tr(k) { return (I[lang] && I[lang][k] !== undefined) ? I[lang][k] : I.en[k]; }

  document.querySelectorAll("[data-wa-general]").forEach(function (a) {
    a.href = "https://wa.me/" + WA + "?text=" + encodeURIComponent(tr("mGeneral"));
  });

  /* ---------- product page ---------- */
  var sel, priceEl, oldEl, dimsEl, buyEl;
  function updateProduct() {
    var name = P.name;
    var dims = P.dims;
    var price = P.price, orig = P.original, qty = "1";
    if (P.tiers) {
      var idx = sel.selectedIndex < 0 ? 0 : sel.selectedIndex;
      var t = P.tiers[idx];
      price = t.price;
      qty = t.qty[lang];
      if (t.dims) dims = t.dims[lang];
      orig = t.original !== undefined ? t.original : (idx === 0 ? P.original : null);
    }
    priceEl.textContent = price === null ? tr("talk") : "₹" + price;
    if (oldEl) { if (orig && price !== null) { oldEl.textContent = "₹" + orig; oldEl.style.display = ""; } else oldEl.style.display = "none"; }
    if (dimsEl) dimsEl.textContent = dims;
    var msg = tr("mHello") + "\n\n" +
      tr("mProduct") + ": " + name + "\n" +
      tr("mSize") + ": " + dims + "\n" +
      tr("mQty") + ": " + qty + "\n" +
      tr("mTotal") + ": " + (price === null ? tr("mQuote") : "₹" + price) + "\n\n" +
      tr("mLink") + ": " + P.url;
    buyEl.href = "https://wa.me/" + WA + "?text=" + encodeURIComponent(msg);
  }

  if (P) {
    sel = document.getElementById("qty-sel");
    priceEl = document.querySelector(".pp-price .price-val");
    oldEl = document.querySelector(".pp-price .old-price");
    dimsEl = document.getElementById("pp-dims");
    buyEl = document.getElementById("pp-buy");
    if (sel) sel.addEventListener("change", updateProduct);
    updateProduct();

    var main = document.getElementById("pp-main-img");
    document.querySelectorAll(".pp-thumb").forEach(function (b) {
      b.addEventListener("click", function () {
        main.src = b.dataset.src;
        document.querySelectorAll(".pp-thumb").forEach(function (x) { x.classList.toggle("active", x === b); });
      });
    });
    var copy = document.getElementById("copy-btn");
    if (copy) copy.addEventListener("click", function () {
      var done = function () { copy.style.background = "#25D366"; setTimeout(function () { copy.style.background = ""; }, 1500); };
      if (navigator.clipboard) navigator.clipboard.writeText(P.url).then(done, function () {});
    });
  }

  /* ---------- home banner: photo stack + neon trail ---------- */
  var stack = document.getElementById("stack");
  if (stack) {
    var cards = Array.prototype.slice.call(stack.querySelectorAll(".stack-card"));
    var order = cards.map(function (_, i) { return i; });
    var fanned = false;
    var rest = [{ x: 0, y: 0, r: 0 }, { x: 8, y: -6, r: 9 }, { x: -8, y: -9, r: -10 }];      // % of stack width
    var fan = [{ x: 0, y: 0, r: 0 }, { x: 20, y: -9, r: 13 }, { x: -19, y: -13, r: -15 }];
    function layout() {
      var w = stack.offsetWidth / 100;
      order.forEach(function (ci, rank) {
        var o = (fanned ? fan : rest)[rank];
        var c = cards[ci];
        c.style.transform = "translate(" + o.x * w + "px," + o.y * w + "px) rotate(" + o.r + "deg)";
        c.style.zIndex = 10 - rank;
        c.classList.toggle("front", rank === 0);
      });
    }
    cards.forEach(function (c, i) {
      c.addEventListener("click", function () { order = [i].concat(order.filter(function (k) { return k !== i; })); layout(); });
    });
    stack.addEventListener("mouseenter", function () { fanned = true; layout(); });
    stack.addEventListener("mouseleave", function () { fanned = false; layout(); });
    window.addEventListener("resize", layout);
    layout();

    var hero = document.querySelector(".hero");
    var fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
    var calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (hero && fine && !calm) {
      // Neon trail behind the real mouse pointer. The system cursor stays visible, so the
      // pointer itself never lags; the glow is drawn cheaply (no canvas shadows) at screen sharpness.
      var cv = document.createElement("canvas"); cv.className = "hero-trail"; hero.appendChild(cv);
      var ctx = cv.getContext("2d"), pts = [], LIFE = 320, running = false, rect = null, dpr = 1;
      var size = function () {
        dpr = Math.min(window.devicePixelRatio || 1, 2);
        cv.width = hero.offsetWidth * dpr; cv.height = hero.offsetHeight * dpr;
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0); rect = null;
      };
      size(); window.addEventListener("resize", size);
      window.addEventListener("scroll", function () { rect = null; }, { passive: true });
      var LAYERS = [[16, "255,204,26", 0.12], [9, "255,204,26", 0.28], [4, "255,230,140", 0.7], [1.6, "255,255,255", 1]];
      var draw = function (now) {
        while (pts.length && now - pts[0].t > LIFE) pts.shift();
        ctx.clearRect(0, 0, cv.width, cv.height);
        ctx.lineCap = "round"; ctx.lineJoin = "round";
        for (var i = 1; i < pts.length; i++) {
          var a = pts[i - 1], b = pts[i], life = 1 - (now - b.t) / LIFE;
          for (var k = 0; k < LAYERS.length; k++) {
            var L = LAYERS[k];
            ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y);
            ctx.strokeStyle = "rgba(" + L[1] + "," + (L[2] * life).toFixed(3) + ")";
            ctx.lineWidth = L[0] * (0.35 + 0.65 * life); ctx.stroke();
          }
        }
        if (pts.length) requestAnimationFrame(draw); else running = false;
      };
      hero.addEventListener("pointermove", function (e) {
        if (e.pointerType !== "mouse") return;
        if (!rect) rect = hero.getBoundingClientRect();
        var list = e.getCoalescedEvents ? e.getCoalescedEvents() : [e];
        if (!list.length) list = [e];
        var t = performance.now();
        for (var j = 0; j < list.length; j++) pts.push({ x: list[j].clientX - rect.left, y: list[j].clientY - rect.top, t: t });
        if (!running) { running = true; requestAnimationFrame(draw); }
      }, { passive: true });
      hero.addEventListener("pointerenter", function () { hero.classList.add("hovering"); });
      hero.addEventListener("pointerleave", function () { hero.classList.remove("hovering"); });
    }
  }

  /* ---------- seasonal snow on the home banner ----------
     Shows only until SNOW_UNTIL (India time), then switches itself off.
     To bring it back next season, change the date. */
  var SNOW_UNTIL = new Date("2027-01-03T00:00:00+05:30"); // last day shown: 2 January 2027
  var snowHero = document.querySelector(".hero");
  if (snowHero && new Date() < SNOW_UNTIL && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var sc = document.createElement("canvas"); sc.className = "hero-snow"; sc.setAttribute("aria-hidden", "true");
    snowHero.appendChild(sc);
    var sx = sc.getContext("2d"), flakes = [], W = 0, H = 0, sdpr = 1, visible = true, raf = 0, last = 0;
    // Snow that lands builds up along the bottom of the banner (one height per 6px column).
    var COL = 6, pile = [], PILE_MAX = 24;
    var makeFlake = function (top) {
      var r = 1 + Math.random() * 2.6;
      return { x: Math.random() * W, y: top ? -10 : Math.random() * H, r: r,
               vy: 18 + r * 14 + Math.random() * 10, sway: 10 + Math.random() * 18,
               ph: Math.random() * 6.28, sp: 0.6 + Math.random() * 0.9, a: 0.45 + Math.random() * 0.5 };
    };
    var resizeSnow = function () {
      sdpr = Math.min(window.devicePixelRatio || 1, 2);
      W = snowHero.offsetWidth; H = snowHero.offsetHeight;
      sc.width = W * sdpr; sc.height = H * sdpr; sx.setTransform(sdpr, 0, 0, sdpr, 0, 0);
      var count = Math.round(Math.min(W < 600 ? 45 : 110, W * H / 9000));
      while (flakes.length < count) flakes.push(makeFlake(false));
      flakes.length = count;
      PILE_MAX = W < 600 ? 16 : 26;
      var cols = Math.ceil(W / COL) + 1;
      while (pile.length < cols) pile.push(0);
      pile.length = cols;
    };
    var land = function (x, r) {
      var c = Math.max(0, Math.min(pile.length - 1, Math.round(x / COL)));
      var add = r * 0.55;
      for (var k = -3; k <= 3; k++) {
        var j = c + k; if (j < 0 || j >= pile.length) continue;
        pile[j] = Math.min(PILE_MAX * (0.75 + 0.25 * Math.sin(j * 0.21) * Math.sin(j * 0.05)), pile[j] + add * (1 - Math.abs(k) / 4));
      }
    };
    var drawPile = function () {
      sx.globalAlpha = 0.95;
      sx.beginPath(); sx.moveTo(0, H);
      for (var j = 0; j < pile.length; j++) sx.lineTo(j * COL, H - pile[j]);
      sx.lineTo(W, H); sx.closePath(); sx.fill();
      sx.globalAlpha = 1;
    };
    var tick = function (now) {
      var dt = Math.min((now - (last || now)) / 1000, 0.05); last = now;
      sx.clearRect(0, 0, W, H);
      sx.fillStyle = "#FFFFFF";
      for (var i = 0; i < flakes.length; i++) {
        var f = flakes[i];
        f.y += f.vy * dt; f.ph += f.sp * dt;
        var fx = f.x + Math.sin(f.ph) * f.sway;
        var ground = H - (pile[Math.max(0, Math.min(pile.length - 1, Math.round(fx / COL)))] || 0);
        if (f.y + f.r >= ground) { land(fx, f.r); flakes[i] = makeFlake(true); continue; }
        sx.globalAlpha = f.a;
        sx.beginPath(); sx.arc(fx, f.y, f.r, 0, 6.2832); sx.fill();
      }
      drawPile();
      raf = (visible && !document.hidden) ? requestAnimationFrame(tick) : 0;
    };
    var startSnow = function () { if (!raf && visible && !document.hidden) { last = 0; raf = requestAnimationFrame(tick); } };
    resizeSnow(); window.addEventListener("resize", resizeSnow);
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (es) { visible = es[0].isIntersecting; startSnow(); }).observe(snowHero);
    }
    document.addEventListener("visibilitychange", startSnow);
    startSnow();
  }

})();
