// Offline copy: after the first visit the guide opens without signal.
// Files are cached as they are first fetched; the page itself is always tried on the network first.
// Bump CACHE when any file changes.
const CACHE = "c5l-guide-9";
const CORE = ["./", "index.html", "house.html", "things-to-do.html", "food.html", "games.html", "credits.html", "guide.css", "favicon-96.png", "guide.js",
  "site-header/site-header.css", "site-header/logo.png", "site-header/roboto-400.woff2",
  "fonts/gelasio-latin-400.woff2", "fonts/gelasio-latin-ext-400.woff2",
  "fonts/selawik-300.woff2", "fonts/selawik-400.woff2", "fonts/selawik-600.woff2",
  "img/hero-900.webp", "img/glass-900.webp", "img/summit-900.webp", "img/fireside.webp",
  "img/gate.webp", "img/lift.webp", "img/pheasant.webp",
  "img/front-door.webp", "img/entrance.webp", "img/garden.webp", "img/living.webp", "img/dining.webp",
  "img/woodfire.webp", "img/bedroom-1.webp", "img/bedroom-2.webp",
  "img/sunset-peaks.webp", "img/chairlift.webp", "img/snow-gums.webp",
  "img/swaga/sunset-1000.webp", "img/swaga/van.webp", "img/swaga/creek.webp", "img/swaga/gravity.webp", "img/swaga/walk.webp", "img/swaga/family.webp", "img/swaga/wine.webp"];
// Photos in img/web are not in this list, to keep the first visit small: each is saved once it has been seen.
// The -1600 and -1800 photos (big screens only) are cached the first time a big screen asks for it.

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys()
    .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== location.origin) return;
  // player/ is the video player the website's live view loads. It is no part of the guide.
  if (new URL(req.url).pathname.startsWith("/player/")) return;
  const isPage = req.mode === "navigate";
  // events.json changes daily: network first, the saved copy only when offline.
  const fresh = isPage || new URL(req.url).pathname.endsWith("/events.json");
  e.respondWith(
    (fresh ? fetch(req).catch(() => caches.match(req, { ignoreSearch: true }).then((hit) => hit || (isPage ? caches.match("index.html") : undefined)))
            : caches.match(req).then((hit) => hit || fetch(req)))
      .then((res) => {
        if (res && res.ok) { const copy = res.clone(); caches.open(CACHE).then((c) => c.put(req, copy)); }
        return res;
      })
  );
});
