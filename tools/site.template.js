/* Paskle website: language switch, links into the app, and sharing.
   Made by tools/make_pages.py from tools/site.template.js. Do not edit site.js: edit the template and run the tool. */
(function () {
  "use strict";
  var D = /*DICT*/{};
  var SITE = "https://paskleapp.com/";
  var TO_APP = { ht: "both", fr: "fr", es: "es", en: "en" };          // website language -> app language mode
  var FROM_APP = { both: "ht", ht: "ht", fr: "fr", es: "es", en: "en" };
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

  function apply() {
    document.documentElement.lang = L;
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
  }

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

  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-share]");
    if (b) { e.preventDefault(); share(b.dataset.share); }
  });
  var sel = document.getElementById("lang");
  if (sel) sel.addEventListener("change", function () {
    L = sel.value;
    try { localStorage.setItem("paskle:site-lang", L); } catch (e) {}
    apply();
  });
  apply();
  // Clean the address after reading a shared link's language.
  if (q.has("lang")) { q.delete("lang"); try { history.replaceState(null, "", location.pathname + (q.toString() ? "?" + q : "") + location.hash); } catch (e) {} }

})();
