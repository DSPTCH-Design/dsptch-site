(function () {
  // Mobile menu
  document.querySelectorAll(".menu-btn").forEach(function (b) {
    b.addEventListener("click", function () {
      var nav = b.closest(".nav");
      var open = nav.classList.toggle("open");
      b.setAttribute("aria-expanded", open ? "true" : "false");
      b.textContent = open ? "Close" : "Menu";
    });
  });

  // Work filters
  var grid = document.querySelector("[data-grid]");
  var fbtns = [].slice.call(document.querySelectorAll("[data-filter]"));
  function filter(f) {
    fbtns.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.filter === f ? "true" : "false"); });
    if (!grid) return;
    var n = 0;
    [].forEach.call(grid.children, function (c) { c.hidden = !(f === "all" || c.dataset.type === f); if (!c.hidden) n++; });
    var cnt = document.querySelector("[data-count]");
    if (cnt) cnt.textContent = n + (n === 1 ? " project" : " projects");
  }
  var toHash = { website: "websites", creative: "creative", all: "all" };
  var fromHash = { websites: "website", creative: "creative", all: "all" };
  fbtns.forEach(function (b) {
    b.addEventListener("click", function () {
      filter(b.dataset.filter);
      try { history.replaceState(null, "", "#" + toHash[b.dataset.filter]); } catch (e) {}
    });
  });
  if (grid) filter(fromHash[(location.hash || "").slice(1)] || "website");

  // Query params (package / intent / ad source)
  var q = {};
  try { new URLSearchParams(location.search).forEach(function (v, k) { q[k] = v; }); } catch (e) {}
  // Ad tracking: keep the first ad click's tags for the visit, even if the visitor browses other pages
  var keys = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term"], t = {};
  try { t = JSON.parse(sessionStorage.getItem("dsptch_utm") || "{}"); } catch (e) {}
  if (keys.some(function (k) { return q[k]; })) { t = {}; keys.forEach(function (k) { if (q[k]) t[k] = q[k]; }); }
  if (!t.ref) t.ref = document.referrer || "direct";
  try { sessionStorage.setItem("dsptch_utm", JSON.stringify(t)); } catch (e) {}
  document.querySelectorAll("[data-track]").forEach(function (i) { i.value = t[i.dataset.track] || ""; });
  var src = document.getElementById("source");
  if (src) src.value = [t.utm_source, t.utm_medium, t.utm_campaign].filter(Boolean).join(" / ") || t.ref;
  var pkg = document.getElementById("package");
  if (pkg && (q.package || q.plan)) pkg.value = q.package || q.plan;

  // Start form: show the right questions for the chosen intent
  var form = document.querySelector("[data-intent-form]");
  if (form) {
    var sets = [].slice.call(form.querySelectorAll("[data-for]"));
    function show(intent) {
      sets.forEach(function (s) { s.hidden = s.dataset.for.split(" ").indexOf(intent) < 0; });
    }
    form.querySelectorAll('input[name="intent"]').forEach(function (r) {
      r.addEventListener("change", function () { show(r.value); });
    });
    if (q.intent) {
      var r = form.querySelector('input[name="intent"][value="' + q.intent + '"]');
      if (r) r.checked = true;
    }
    var cur = form.querySelector('input[name="intent"]:checked');
    show(cur ? cur.value : "website");
  }

  // Outside Netlify (local file or preview), forms go straight to the thank-you page
  var live = /netlify\.app$|dsptchdesign\.com$/.test(location.hostname);
  if (!live) {
    document.querySelectorAll("form[data-netlify]").forEach(function (f) {
      f.addEventListener("submit", function (ev) { ev.preventDefault(); location.href = "thanks.html"; });
    });
  }
})();

// before/after compare slider
document.querySelectorAll('.cmp input[type=range]').forEach(function (r) {
  var box = r.closest('.cmp');
  var set = function () { box.style.setProperty('--pos', r.value + '%'); };
  r.addEventListener('input', set); set();
});

