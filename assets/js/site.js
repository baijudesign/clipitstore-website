/* Clipit Store site behaviour: language switch, product page order button, banner effects. */
(function () {
  var I = window.I18N, WA = I.wa;
  var lang = document.documentElement.lang === "ml" ? "ml" : "en";
  var P = window.PRODUCT || null;

  function tr(k) { return (I[lang] && I[lang][k] !== undefined) ? I[lang][k] : I.en[k]; }

  function applyLang(l) {
    lang = l;
    document.documentElement.lang = l;
    try { localStorage.setItem("clipit-lang", l); } catch (e) {}
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var v = tr(el.getAttribute("data-i18n"));
      if (v !== undefined) el.textContent = v;
    });
    document.querySelectorAll("[data-wa-general]").forEach(function (a) {
      a.href = "https://wa.me/" + WA + "?text=" + encodeURIComponent(tr("mGeneral"));
    });
    if (P) updateProduct();
  }

  var btn = document.getElementById("lang-btn");
  if (btn) btn.addEventListener("click", function () { applyLang(lang === "en" ? "ml" : "en"); });

  /* ---------- product page ---------- */
  var sel, priceEl, oldEl, dimsEl, buyEl;
  function updateProduct() {
    var name = tr(P.slug + ".name");
    var dims = tr(P.slug + ".dims");
    var price = P.price, orig = P.original, qty = "1";
    if (P.tiers) {
      sel.querySelectorAll("option").forEach(function (o, i) { o.textContent = P.tiers[i].label[lang]; });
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
      var cv = document.createElement("canvas"); cv.className = "hero-trail"; hero.appendChild(cv);
      var ctx = cv.getContext("2d"), pts = [], LIFE = 700, running = false;
      var size = function () { cv.width = hero.offsetWidth; cv.height = hero.offsetHeight; };
      size(); window.addEventListener("resize", size);
      var draw = function (now) {
        pts = pts.filter(function (p) { return now - p.t < LIFE; });
        ctx.clearRect(0, 0, cv.width, cv.height);
        ctx.lineCap = "round"; ctx.lineJoin = "round"; ctx.globalCompositeOperation = "lighter";
        for (var i = 1; i < pts.length; i++) {
          var a = pts[i - 1], b = pts[i], life = 1 - (now - b.t) / LIFE;
          ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y);
          ctx.shadowColor = "#FFCC1A"; ctx.shadowBlur = 18;
          ctx.strokeStyle = "rgba(255,204,26," + 0.6 * life + ")"; ctx.lineWidth = 4 + 8 * life; ctx.stroke();
          ctx.shadowBlur = 6; ctx.strokeStyle = "rgba(255,255,255," + 0.95 * life + ")"; ctx.lineWidth = 1.5 + 2 * life; ctx.stroke();
        }
        if (pts.length) requestAnimationFrame(draw); else running = false;
      };
      hero.addEventListener("mousemove", function (e) {
        var r = hero.getBoundingClientRect();
        pts.push({ x: e.clientX - r.left, y: e.clientY - r.top, t: performance.now() });
        hero.classList.add("hovering");
        if (!running) { running = true; requestAnimationFrame(draw); }
      });
      hero.addEventListener("mouseleave", function () { hero.classList.remove("hovering"); });
    }
  }

  applyLang(lang);
})();
