const CACHE = 'egx-watchlist-v5';
const SHELL = ['./', 'index.html', 'symbols.json', 'manifest.webmanifest', 'icon.svg'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (url.hostname === 'scanner.tradingview.com' || url.pathname.endsWith('news.json')) return; // always network
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request)));
});
