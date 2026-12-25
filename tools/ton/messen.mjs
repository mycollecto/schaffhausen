// Rendert ton.js offline (ohne Browser) und misst: node tools/ton/messen.mjs <ton.js> <Ausgabeordner> [Szene …]
// Braucht node-web-audio-api (npm i node-web-audio-api, Ordner in TONLIB). Auswertung danach mit messen.py.
import { writeFileSync, mkdirSync } from 'fs'; import path from 'path'; import { pathToFileURL } from 'url';
const { OfflineAudioContext } = await import(pathToFileURL(path.join(process.env.TONLIB || '/tmp/tonm', 'node_modules/node-web-audio-api/index.js')));
const [, , datei, ziel, ...nur] = process.argv, SR = 48000, FPS = 60; mkdirSync(ziel, { recursive: true });
// Zufall festhalten, damit zwei Läufe vergleichbar sind
let z = 1; Math.random = () => { z = (z * 16807) % 2147483647; return z / 2147483647; };
const V = 41, FERN = { x: 0, y: 30, z: 0 }, weg = m => ({ x: -1165, y: -5, z: 2022 + m });
// Fahrt nach der Formel aus main.js: 8.6·(1-(v/41)²), Bremse 15, Rollen .28
function fahrt(plan) { let v = 0; const L = []; let t = 0; for (const [d, gas] of plan) for (let i = 0; i < d * FPS; i++) { if (gas > 0) v += 8.6 * (1 - (v / V) ** 2) * gas / FPS; else if (gas < 0) v = Math.max(0, v + 15 * gas / FPS); v *= 1 - (.05 + (gas ? 0 : .28)) / FPS; L.push([v, gas]); } return t => L[Math.min(L.length - 1, Math.floor(t * FPS))]; }
const F15 = fahrt([[1.5, 0], [6.5, 1], [1.5, 0], [1.5, -.6], [4, 1]]);
const S = {
  leerlauf: { d: 8, w: 'ton', f: () => [0, 0] },
  halb: { d: 10, w: 'ton', f: () => [15, .4] },
  vollgas: { d: 14, w: 'ton', f: fahrt([[14, 1]]) },
  dauer: { d: 12, w: 'ton', f: () => [40, 1] },
  fahrt: { d: 15, w: 'ton', f: F15 },
  fahrtradio: { d: 15, w: 0, f: F15 },
  reifen: { d: 6, w: 'ton', f: t => [18, .3, t > 2 && t < 4 ? 7 : 0] },
  fall0: { d: 14, w: 'ton', f: () => [0, 0, 0, weg(60)] },
  fall200: { d: 8, w: 'ton', f: () => [0, 0, 0, weg(200)] },
  fall500: { d: 8, w: 'ton', f: () => [0, 0, 0, weg(500)] },
  vorbei: { d: 20, w: 'ton', f: t => [14, .3, 0, weg(-300 + t * 30)] },
  crash: { d: 5, w: 'ton', f: t => t < 2 ? [16, .5] : [-2.4 * Math.exp(-(t - 2) * 3) - .3, 0] },
  crashleicht: { d: 5, w: 'ton', f: t => t < 2 ? [9, .5] : [5, 0] },
  knall: { d: 6, w: 'ton', f: () => [10, .3], e: [[1.5, T => T.knall(.6, 0)], [3, T => T.knall(1, 2)], [4.5, T => T.knall(1, 5)]] },
  haufen: { d: 5, w: 0, f: () => [30, 1, 8, weg(40)], e: Array.from({ length: 12 }, (_, i) => [2 + i * .06, T => T.knall(1, i % 6)]) },
  platsch: { d: 6, w: 'ton', f: () => [0, 0], e: [[1.5, T => T.platsch()]] },
  stumm: { d: 6, w: 0, f: () => [30, 1, 8, weg(40)], e: [[3, T => T.waehle('stumm')], [3.05, T => T.knall(1, 0)]] },
  schlaf: { d: 6, w: 0, f: () => [30, 1, 0], e: [[2, T => T.schlaf(true)], [4, T => T.schlaf(false)]] },
  wechsel: { d: 12, w: 0, f: () => [0, 0], e: [[4, T => T.waehle(1)], [6, T => T.waehle(2)], [6.2, T => T.waehle(3)], [9, T => T.waehle('ton')]] },
  ...Object.fromEntries([0, 1, 2, 3, 4].map(i => ['radio' + i, { d: 40, w: i, f: () => [0, 0], nurRadio: true }])),
};
for (const [n, s] of Object.entries(S)) { if (nur.length && !nur.includes(n)) continue; z = 7;
  const c = new OfflineAudioContext(2, s.d * SR, SR), weiter = c.resume.bind(c), warten = c.suspend.bind(c); let gebaut = 0, takt = null, T;
  const px = new Proxy(c, { get(o, k) { if (k === 'state') return 'running'; if (k === 'resume' || k === 'suspend') return () => Promise.resolve(); const v = o[k]; return typeof v === 'function' ? v.bind(o) : v; } });
  globalThis.window = globalThis; globalThis.AudioContext = function () { gebaut++; return px; }; globalThis.localStorage = { getItem: () => null, setItem() { } }; globalThis.addEventListener = () => { }; globalThis.document = { hidden: false }; globalThis.fetch = u => { throw Error('lädt ' + u); };
  const si = globalThis.setInterval, st = globalThis.setTimeout; globalThis.setInterval = f => (takt = f, 1); globalThis.clearInterval = () => { takt = null; };
  globalThis.setTimeout = () => 0; globalThis.clearTimeout = () => { }; const m = await import(pathToFileURL(path.resolve(datei)) + '?' + n); T = m.baueTon(() => { }); if (gebaut) console.log('FEHLER: Ton vor dem Start gebaut'); T.waehle(s.w);
  const E = [...(s.e || [])].map(e => [...e]); let lt = 0;
  for (let i = 0, letzt = -1; i < s.d * FPS; i++) { const t = Math.ceil(i / FPS * SR / 128) * 128 / SR; if (t <= letzt || t >= s.d) continue; letzt = t; warten(t).then(() => { const [v, gas, r = 0, wo = FERN] = s.f(i / FPS); T.tick(1 / FPS, v, gas, r, !s.nurRadio, wo); while (E.length && E[0][0] <= i / FPS) E.shift()[1](T); if (takt && i / FPS - lt >= .08 || !i) { takt?.(); lt = i / FPS; } weiter(); }).catch(() => { }); }
  const b = await c.startRendering(), L = b.getChannelData(0), R = b.getChannelData(1), o = new Float32Array(L.length * 2); for (let i = 0; i < L.length; i++) { o[2 * i] = L[i]; o[2 * i + 1] = R[i]; } writeFileSync(path.join(ziel, n + '.f32'), Buffer.from(o.buffer)); globalThis.setInterval = si; globalThis.setTimeout = st; }
process.exit(0);
