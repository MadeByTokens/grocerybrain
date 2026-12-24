// Newest version first; the saved copy only when there is no signal. So new data shows up without any version number here.
const CACHE = "grocery-brain";
// The app itself, kept from the very first visit. Checked by tests/offline.test.mjs: add new files here.
const APP = ["./", "style.css", "app.js", "config.js", "kitchen.js", "mine.js", "packs.js", "products.js", "img/logo.svg", "app.webmanifest", "data/release.json"];
self.addEventListener("install", e => { self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(c => Promise.allSettled(APP.map(u => c.add(new Request(u, { cache: "reload" })))))); });
self.addEventListener("activate", e => e.waitUntil(self.clients.claim()));
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(e.request, copy))); }
    return r;
  }).catch(async () => (await caches.match(e.request, { ignoreSearch: true })) || Response.error()));
});
