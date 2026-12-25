// Rhy City service worker: map tiles, models and libraries are cached on first use, so a second visit starts
// almost instantly. Code and JSON are always revalidated (no stale versions after an update).
// Bump DATA when tile files change.
const DATA = 'rc-data-v15', LIBS = 'rc-libs-v1', CODE = 'rc-code-v3';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (![DATA, LIBS, CODE].includes(k)) await caches.delete(k);
  await self.clients.claim();
})()));
async function cacheFirst(req, name) {
  const c = await caches.open(name), hit = await c.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res.ok) c.put(req, res.clone()).catch(() => {});
  return res;
}
async function networkFirst(req) {
  const c = await caches.open(CODE);
  try { const res = await fetch(req.url, { cache: 'no-cache' }); if (res.ok) c.put(req, res.clone()).catch(() => {}); return res; }
  catch (e) { const hit = await c.match(req); if (hit) return hit; throw e; }
}
// spiel.js?v= und start.pak?v=: jede Version ändert sich nie, die vorige wird entfernt
async function version(req) { const c = await caches.open(CODE), hit = await c.match(req); if (hit) return hit; const res = await fetch(req); if (res.ok) { const p = new URL(req.url).pathname, k = res.clone(); c.keys().then(async K => { for (const q of K) if (new URL(q.url).pathname === p) await c.delete(q); await c.put(req, k); }).catch(() => {}); } return res; }
self.addEventListener('fetch', e => {
  const req = e.request; if (req.method !== 'GET') return;
  const u = new URL(req.url);
  if (u.hostname === 'cdn.jsdelivr.net' || /fonts\.(googleapis|gstatic)\.com/.test(u.hostname)) { e.respondWith(cacheFirst(req, LIBS)); return; }
  if (u.origin !== location.origin) return;
  if (/\/data\/.+\.(bgz|webp|glb)$/.test(u.pathname)) { e.respondWith(cacheFirst(req, DATA)); return; }
  if (/\?v=/.test(u.search)) { e.respondWith(version(req)); return; }
  e.respondWith(networkFirst(req));                                          // index.html, game.js, *.json
});
