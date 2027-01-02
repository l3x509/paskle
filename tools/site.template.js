/* Paskle website: language switch, links into the app, and sharing.
   Made by tools/make_pages.py from tools/site.template.js. Do not edit site.js: edit the template and run the tool. */
(function () {
  "use strict";
  var D = /*DICT*/{};
  var SITE = "https://paskleapp.com/";
  var TO_APP = { ht: "both", fr: "fr", es: "es", pt: "pt", en: "en" };          // website language -> app language mode
  var FROM_APP = { both: "ht", ht: "ht", fr: "fr", es: "es", pt: "pt", en: "en" };
  var app = {};
  try { app = JSON.parse(localStorage.getItem("pase:v1") || "{}") || {}; } catch (e) {}
  var q = new URLSearchParams(location.search);

  function pick() {
    var u = q.get("lang");
    if (u && FROM_APP[u]) return FROM_APP[u];                         // a shared link carries the sharer's language
    try { var s = localStorage.getItem("paskle:site-lang"); if (s && D[s]) return s; } catch (e) {}
    if (app.lang && FROM_APP[app.lang]) return FROM_APP[app.lang];      // someone who already uses the app
    var list = navigator.languages || [navigator.language || "en"];
    for (var i = 0; i < list.length; i++) {
      var b = String(list[i]).slice(0, 2).toLowerCase();
      if (D[b]) return b;
    }
    return "en";
  }
  var L = pick();

  function t(key, el) {
    var s = (D[L] && D[L][key]) || D.en[key];
    if (s == null) return null;
    return s.replace(/\{(\w+)\}/g, function (m, k) {
      if (k === "code" && el && el.dataset.code != null) { var p = document.body.dataset.page; return (D[L][p + ".abbr"] || el.dataset.code); }
      return el && el.dataset[k] != null ? el.dataset[k] : m;
    });
  }

  // Career pages carry their Kreyòl, French and Spanish text in <template data-lang="..."> next to the English <main>.
  var swap = document.querySelector("main[data-swap]");
  var swapEn = swap ? swap.innerHTML : "";

  function apply() {
    document.documentElement.lang = L;
    if (swap) {
      var tpl = document.querySelector('template[data-lang="' + L + '"]');
      var html = tpl ? tpl.innerHTML : swapEn;
      if (swap.dataset.lang !== (tpl ? L : "en")) { swap.innerHTML = html; swap.dataset.lang = tpl ? L : "en"; }
    }
    document.querySelectorAll("[data-t]").forEach(function (el) { var v = t(el.dataset.t, el); if (v != null) el.textContent = v; });
    document.querySelectorAll("[data-ta]").forEach(function (el) { var v = t(el.dataset.ta, el); if (v != null) el.alt = v; });
    document.querySelectorAll("a[data-app]").forEach(function (a) {
      var p = new URLSearchParams();
      if (a.dataset.app) p.set("exam", a.dataset.app);
      p.set("lang", TO_APP[L]);
      a.href = "/app?" + p.toString();
    });
    // People who already study with Paskle get "Continue studying" and go straight back to their exam.
    var cta = document.getElementById("cta");
    if (cta && app.track) { cta.textContent = t("cta_continue"); cta.href = "/app"; }
  
  var sel = document.getElementById("lang");
    if (sel) sel.value = L;
    // Pages that exist only in English for now say so to people reading the site in another language.
    document.querySelectorAll("[data-ennote]").forEach(function (el) { el.hidden = L === "en"; });
  }

  // Sources sit in a folded box; a citation link (or arriving with #src-3 in the address) opens it.
  function openSource(hash) {
    if (!hash || hash.indexOf("#src-") !== 0) return;
    var el = document.getElementById(hash.slice(1));
    var box = el && el.closest("details");
    if (box && !box.open) box.open = true;
    if (el) el.scrollIntoView({ block: "center" });
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#src-"]');
    if (!a) return;
    e.preventDefault();
    var h = a.getAttribute("href");
    try { history.replaceState(null, "", h); } catch (err) {}
    openSource(h);
  });


  function toast(msg) {
    var el = document.getElementById("toast");
    if (!el) return;
    el.textContent = msg; el.classList.add("on");
    clearTimeout(toast.t); toast.t = setTimeout(function () { el.classList.remove("on"); }, 2600);
  }

  function share(exam) {
    var url = SITE + (exam || "") + (L !== "en" ? "?lang=" + TO_APP[L] : "");
    var name = exam ? t(exam + ".name") : "", code = exam ? D.en[exam + ".abbr"] : "";
    if (exam && exam !== "permit" && name.indexOf(code) < 0) name += " (" + code + ")";   // people know these exams by their letters
    var text = exam ? t("share_exam").replace("{exam}", name) : t("share_home");
    if (navigator.share) {
      navigator.share({ title: "Paskle", text: text, url: url }).catch(function () {});
      return;
    }
    var done = function () { toast(t("copied")); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text + " " + url).then(done, function () { window.prompt("", url); });
    else window.prompt("", url);
  }

  /* Anonymous daily counts, the same as in the app (content/COUNTS.md): totals only, no cookies or IDs,
     nothing counted when the browser asks not to be tracked. */
  var CFG = window.PASKLE_CONFIG || {}, SB = String(CFG.supabaseUrl || "").replace(/\/+$/, "");
  function count(ev, key) {
    try {
      if (!SB || navigator.doNotTrack === "1" || navigator.globalPrivacyControl === true) return;
      fetch(SB + "/rest/v1/rpc/count_event", { method: "POST", keepalive: true,
        headers: { "Content-Type": "application/json", apikey: CFG.supabaseKey },
        body: JSON.stringify({ p_event: ev, p_key: String(key || "").toLowerCase().slice(0, 32) }) }).catch(function () {});
    } catch (e) {}
  }
  function countOnce(ev, key) {
    try { var k = "pk.c." + ev + "." + (key || ""); if (sessionStorage.getItem(k)) return; sessionStorage.setItem(k, "1"); } catch (e) {}
    count(ev, key);
  }
  // Where a visit came from, as a rough label: a ?ref= tag you add to links, else the site that linked here.
  function source() {
    try {
      var tag = (q.get("ref") || q.get("utm_source") || "").toLowerCase().replace(/[^a-z0-9_.-]/g, "").slice(0, 24);
      if (tag) return "ref:" + tag;
      if (q.has("lang")) return "shared_link";
      var r = document.referrer ? new URL(document.referrer).hostname : "";
      if (!r) return "direct";
      if (/(^|\.)paskleapp\.com$/.test(r)) return "internal";
      var M = [["google", "google"], ["bing", "bing"], ["duckduckgo", "duckduckgo"], ["yahoo", "yahoo"], ["facebook", "facebook"], ["fb.", "facebook"],
        ["instagram", "instagram"], ["whatsapp", "whatsapp"], ["tiktok", "tiktok"], ["youtube", "youtube"], ["reddit", "reddit"], ["t.co", "x"],
        ["twitter", "x"], ["x.com", "x"], ["linkedin", "linkedin"], ["play.google", "play"], ["android-app", "android"]];
      for (var i = 0; i < M.length; i++) if (r.indexOf(M[i][0]) >= 0) return M[i][1];
      return "other";
    } catch (e) { return "other"; }
  }
  countOnce("visit", document.body.dataset.page);
  countOnce("source", source());

  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-share]");
    if (b) { e.preventDefault(); count("share", b.dataset.share || "site"); share(b.dataset.share); return; }
    var a = e.target.closest("a[data-app]");
    if (a) { count("start", a.dataset.app || "home"); return; }
    if (e.target.closest("a[href*='play.google.com']")) count("play_click", document.body.dataset.page);
  });
  // Careers: job filters (/careers), the 3-question finder (/careers/start) and the map (/careers/map).
  // The page body is swapped when the language changes, so everything here uses delegation and re-reads the DOM.
  function fill(el, n, extra) {
    if (!el) return;
    var t = el.getAttribute("data-count") || "";
    el.textContent = t.replace("{n}", n).replace("{t}", extra && extra.t != null ? extra.t : "").replace("{start}", extra && extra.start || "");
  }
  // /careers: one state drives the doors, the filters, the map and the list, and survives a language switch.
  var CS = { pick: "", field: "", show: "all", view: "map", job: "", rest: false };
  (function () {
    var f = q.get("from"), g = q.get("field"), v = q.get("view"), j = q.get("job");
    if (/^(cna|hha|license|fresh)$/.test(f || "")) CS.pick = f;
    if (/^[a-z]+$/.test(g || "")) CS.field = g;
    if (v === "list") CS.view = "list";
    if (/^[a-z]+$/.test(j || "")) CS.job = j;
  })();
  function press(attr, v) {
    document.querySelectorAll("[" + attr + "]").forEach(function (b) {
      if (b.closest(".finder")) return;
      b.setAttribute("aria-pressed", b.getAttribute(attr) === v ? "true" : "false");
    });
  }
  function has(s, x) { return (" " + (s || "") + " ").indexOf(" " + x + " ") > -1; }
  function careersInit() {
    var ex = document.getElementById("explore");
    if (!ex || !ex.querySelector("[data-view-pane]")) return;
    press("data-pick", CS.pick); press("data-view", CS.view); press("data-field", CS.field); press("data-filter", CS.show);
    var fsel = ex.querySelector("[data-field-select]"), ssel = ex.querySelector("[data-filter-select]");
    if (fsel) fsel.value = CS.field; if (ssel) ssel.value = CS.show;
    var dirty = !!(CS.pick || CS.field || CS.show !== "all");
    ex.querySelectorAll(".subbar [data-clear]").forEach(function (b) { b.hidden = !dirty; });
    var v = CS.pick, n = 0, m = 0, shown = 0, total = 0;
    var mapPane = ex.querySelector('[data-view-pane="map"]'), listPane = ex.querySelector('[data-view-pane="list"]');
    mapPane.hidden = CS.view !== "map"; listPane.hidden = CS.view !== "list";
    listPane.classList.toggle("picked", !!v);
    ex.querySelectorAll(".startbox").forEach(function (sb) { sb.hidden = sb.dataset.start !== v; });
    function passes(el) {
      var d = el.dataset;
      return (!CS.field || d.group === CS.field) &&
             (CS.show === "all" || (CS.show === "practice" ? el.hasAttribute("data-practice") :
              CS.show === "nodegree" ? "ABC".indexOf(d.class) > -1 : d.kind === CS.show));
    }
    // The map: two columns that answer "where can this start lead?" (next steps, then jobs that need a new program);
    // every other job waits behind one button. With no start chosen: first jobs, then the $80k+ jobs.
    var cols = { a: [], b: [], rest: [] }, isMap = CS.view === "map";
    mapPane.querySelectorAll(".mnode").forEach(function (el) {
      var d = el.dataset, ok = passes(el), where;
      var hit = !!v && has(d.near, v), far = !!v && !hit && has(d.far, v);
      el.classList.toggle("focus", !!CS.job && d.key === CS.job);
      if (!v) where = d.kind === "dest" ? "b" : "a";
      else if (v === "fresh") where = hit ? (d.kind === "dest" ? "b" : "a") : "rest";
      else if (d.self === v) where = null;
      else where = hit ? "a" : far ? "b" : "rest";
      el.hidden = !ok || !where;
      if (where) cols[where].push(el);
      if (isMap) { total++; if (ok && where && where !== "rest") { shown++; if (hit) n++; if (far) m++; } }
    });
    function byPay(x, y) { return (+y.dataset.pay || 0) - (+x.dataset.pay || 0); }
    ["a", "b"].forEach(function (c) {
      var sec = mapPane.querySelector('[data-col="' + c + '"]'), ol = sec.querySelector("ol"), h = sec.querySelector(".colh");
      cols[c].sort(byPay).forEach(function (el) { ol.appendChild(el); });
      var mode = v && v !== "fresh" ? "data-h-pick" : "data-h", sub = sec.querySelector(".colsub");
      var cnt = cols[c].filter(function (el) { return !el.hidden; }).length;
      h.textContent = h.getAttribute(mode) + (v ? " (" + cnt + ")" : "");
      if (sub) sub.textContent = sub.getAttribute(mode);
      sec.hidden = !ol.querySelector(".mnode:not([hidden])");
    });
    var rb = mapPane.querySelector(".restbox"), rc = rb.querySelector(".restcol"), rbtn = rb.querySelector("[data-rest]");
    cols.rest.sort(byPay).forEach(function (el) { rc.appendChild(el); });
    var nRest = cols.rest.filter(function (el) { return !el.hidden; }).length;
    rb.hidden = !v || !nRest; rc.hidden = !CS.rest;
    rbtn.textContent = CS.rest ? rbtn.getAttribute("data-t-hide") : rbtn.getAttribute("data-t-show").replace("{n}", nRest);
    rbtn.setAttribute("aria-expanded", CS.rest ? "true" : "false");
    // The list: the jobs a chosen start leads to, marked solid (next step) or dashed (new program).
    listPane.querySelectorAll(".jobcard").forEach(function (el) {
      var d = el.dataset, ok = passes(el);
      var hit = !!v && has(d.near, v), far = !!v && !hit && has(d.far, v), self = !!v && d.self === v;
      if (v && !hit && !far && !self) ok = false;
      el.hidden = !ok;
      el.classList.toggle("hit", hit); el.classList.toggle("far", far); el.classList.toggle("self", self);
      el.classList.toggle("focus", !!CS.job && d.key === CS.job);
      if (!isMap) { total++; if (ok) { shown++; if (hit) n++; if (far) m++; } }
    });
    var out = ex.querySelector(".fcount"), names = {};
    try { names = JSON.parse(out.getAttribute("data-names") || "{}"); } catch (e) {}
    out.hidden = !!v && isMap;
    if (v === "fresh") out.textContent = (out.getAttribute("data-count-fresh") || "").replace("{n}", n);
    else if (v) out.textContent = (out.getAttribute("data-count-start") || "").replace("{start}", names[v] || v).replace("{n}", n).replace("{m}", m);
    else out.textContent = (out.getAttribute("data-count") || "").replace("{n}", shown).replace("{t}", total);
    ex.querySelector(".fnone").hidden = shown > 0;
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-pick],[data-view],[data-clear],[data-open-finder],[data-field],[data-filter],[data-rest]");
    if (!b || b.closest(".finder")) return;
    if (b.hasAttribute("data-open-finder")) { var fb = document.getElementById("finder"); if (fb) fb.open = true; return; }
    if (b.hasAttribute("data-rest")) CS.rest = !CS.rest;
    else if (b.hasAttribute("data-clear")) { CS.pick = ""; CS.field = ""; CS.show = "all"; CS.job = ""; CS.rest = false; }
    else if (b.hasAttribute("data-pick")) {
      // a second tap on the chosen start clears it
      CS.pick = b.getAttribute("aria-pressed") === "true" ? "" : b.dataset.pick; CS.field = ""; CS.show = "all"; CS.job = ""; CS.rest = false;
      count("map_pick", CS.pick || "all");
    } else if (b.hasAttribute("data-view")) { CS.view = b.dataset.view; count("careers_view", CS.view); }
    else if (b.hasAttribute("data-field")) CS.field = b.dataset.field;
    else if (b.hasAttribute("data-filter")) CS.show = b.dataset.filter;
    careersInit();
    if (b.classList.contains("door")) {
      var fc = document.querySelector("#explore .fcount");
      if (fc && fc.getBoundingClientRect().top > innerHeight * 0.8) fc.scrollIntoView({ behavior: "smooth", block: "center" });
    }
  });
  document.addEventListener("change", function (e) {
    var t = e.target;
    if (t.matches && t.matches("[data-field-select]")) { CS.field = t.value; careersInit(); return; }
    if (t.matches && t.matches("[data-filter-select]")) { CS.show = t.value; careersInit(); return; }
    var fm = e.target.closest && e.target.closest("[data-finder]");
    if (fm) fm.querySelector(".ferr").textContent = "";
  });
  document.addEventListener("submit", function (e) {
    var fm = e.target.closest("[data-finder]");
    if (!fm) return;
    e.preventDefault();
    var a = {};
    ["f1", "f2", "f3"].forEach(function (n) { var x = fm.querySelector("input[name=" + n + "]:checked"); a[n] = x ? x.value : ""; });
    var err = fm.querySelector(".ferr");
    if (!a.f1 || !a.f2 || !a.f3) { err.textContent = err.getAttribute("data-err"); return; }
    err.textContent = "";
    var groups = a.f1.split(" "), res = fm.parentNode.querySelector(".fitres"), list = res.querySelector(".fitlist");
    // A job shows if it's in the chosen field, or if it fits the timing and the reader's current start leads to it.
    // Their own job, and jobs that come before it (home health aide for a CNA), never show.
    var items = Array.prototype.slice.call(list.children).map(function (li) {
      var from = " " + li.dataset.from + " ", below = " " + li.dataset.below + " ";
      var g = groups.indexOf(li.dataset.group) > -1, t = li.dataset.kind === a.f2;
      var r = a.f3 !== "none" && from.indexOf(" " + a.f3 + " ") > -1;
      var s = (g ? 4 : 0) + (t ? 2 : 0) + (r ? 1 : 0);
      if (!g && !(t && r)) s = 0;
      if (li.dataset.key === a.f3 || below.indexOf(" " + a.f3 + " ") > -1) s = 0;
      return { li: li, s: s, pay: +li.dataset.pay };
    });
    items.sort(function (x, y) { return y.s - x.s || y.pay - x.pay; });
    items.forEach(function (it, i) { it.li.hidden = i > 2 || it.s <= 0; list.appendChild(it.li); });
    res.querySelector(".fithead").hidden = false;
    res.querySelector(".fitnote").hidden = false;
    count("finder", a.f1.split(" ")[0] + "/" + a.f2 + "/" + a.f3);
    res.querySelector(".fithead").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  });
  var sel = document.getElementById("lang");
  if (sel) sel.addEventListener("change", function () {
    L = sel.value;
    try { localStorage.setItem("paskle:site-lang", L); } catch (e) {}
    apply();
    careersInit();
  });
  apply();
  careersInit();
  openSource(location.hash);
  if (CS.job) {
    var fj = document.querySelector('[data-view-pane="map"] .mnode.focus');
    if (fj) setTimeout(function () { fj.scrollIntoView({ block: "center" }); }, 60);
  }
  // Clean the address after reading a shared link's language.
  if (q.has("lang")) { q.delete("lang"); try { history.replaceState(null, "", location.pathname + (q.toString() ? "?" + q : "") + location.hash); } catch (e) {} }

})();
