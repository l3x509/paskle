/* Paskle service worker: makes practice work offline.
   App files, fonts and free questions are saved on install; the other questions (data/web/*-more.js)
   and the language files are saved the first time they load.
   Bump VERSION whenever any file changes, so phones pick up the new version. */
const VERSION = "paskle-2027-01-01a";
const CORE = [
  "app.html", "config.js", "manifest.webmanifest",
  "data/web/hha.js", "data/web/cna.js", "data/web/permit.js",
  // While Premium is switched off, everyone gets every question, so save them all for offline use.
  // When Premium goes live, remove these three lines: buyers' copies are saved the first time they load.
  "data/web/hha-more.js", "data/web/cna-more.js", "data/web/permit-more.js",
  "icons/favicon.png", "brand/paskle-logo-header.png", "icons/icon-192.png", "icons/icon-512.png", "icons/icon-maskable-512.png",
  "fonts/atkinson-hyperlegible-latin-400-normal.woff2", "fonts/atkinson-hyperlegible-latin-700-normal.woff2", "fonts/source-serif-4-latin-opsz-normal.woff2"
];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;

  // Pages: try the network first so updates show, fall back to the saved copy offline.
  if (req.mode === "navigate") {
    // The app lives at /app (app.html). The homepage and exam pages (/, /permit, /cna, /hha) are saved as they load.
    const app = url.pathname === "/app" || url.pathname.endsWith("/app.html");
    const key = app ? "app.html" : url.pathname;
    e.respondWith(fetch(req).then(r => {
      if (r.ok) { const c = r.clone(); caches.open(VERSION).then(x => x.put(key, c)); }
      return r;
    }).catch(() => caches.match(key).then(hit => hit || caches.match("app.html"))));
    return;
  }
  // Everything else: answer from the cache right away, refresh it in the background.
  e.respondWith(caches.open(VERSION).then(cache => cache.match(req).then(hit => {
    const net = fetch(req).then(r => { if (r && (r.ok || r.type === "opaque")) cache.put(req, r.clone()); return r; }).catch(() => hit);
    return hit || net;
  })));
});
