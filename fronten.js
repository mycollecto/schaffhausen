// Hausfronten der ganzen Altstadt mit echter Tiefe: Laibungen, Fensterrahmen, Räume hinter dem Glas, Läden im Erdgeschoss, Dachtraufen.
// Gebaut wird nur rund um den Spieler; weiter weg genügt das gemalte Fensterraster der Häuser (world.js), das dieselben Farben hat.
// Lage und Masse aus swissBUILDINGS3D (© swisstopo), Läden nach OpenStreetMap (ODbL): tools/prep_fronten_altstadt.py -> data/fronten.json
import * as THREE from 'three/webgpu';
import { scene, G, M, buildFronts, cleanFronts } from './kit.js';
import { LEICHT, STUFE } from './geraet.js';
import { merke, vergiss } from './sicht.js';
const FELD = 40, NAH = [45, 75, 105][STUFE], ART = ['plaster', 'stone', 'wood', 'metal', 'cloth', 'glass'];
// Schriftzüge: nur die Art des Geschäfts, keine Namen und keine Marken
const SCHILD = ['Bäckerei', 'Café', 'Restaurant', 'Bar', 'Mode', 'Schuhe', 'Buchhandlung', 'Apotheke', 'Bank', 'Optik', 'Uhren & Schmuck', 'Coiffeur', 'Blumen', 'Lebensmittel', 'Sport', 'Wohnen', 'Spielwaren', 'Kosmetik', 'Papeterie', 'Reisen', 'Elektronik', 'Praxis'], SB = 512, SH = 48;
let SM = null; const schilder = () => { if (SM) return SM; const c = document.createElement('canvas'); c.width = SB; c.height = SH * SCHILD.length; const x = c.getContext('2d'); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#f4ead0'; SCHILD.forEach((t, i) => { x.font = (i % 3 === 0 ? '600 34px Georgia, serif' : i % 3 === 1 ? '500 32px Inter, Helvetica, Arial, sans-serif' : 'italic 500 35px Georgia, serif'); x.fillText(i % 3 === 1 ? t.toUpperCase() : t, SB / 2, SH * (i + .54)); }); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; SM = new THREE.MeshStandardNodeMaterial({ map: t, alphaTest: .28, roughness: .5, metalness: .2 }); return SM; };
let K = null, bau = null; export const fstand = { felder: 0, fronten: 0, dreiecke: 0, ms: 0, da: () => K && ![...K.values()].some(f => f.soll && !f.m) };
export async function ladeFronten(url, FR) {
  const L = await (await fetch(url)).json(), alt = FR.slice(); K ||= new Map();
  // was am Startweg schon steht, nicht doppelt bauen
  const da = new Set(alt), F = L.filter(f => !alt.some(g => { if (f[2] * g[2] + f[3] * g[3] < .9) return false; const u = (f[0] + f[2] * f[5] * f[7] / 2 - g[0]) * g[2] + (f[1] + f[3] * f[5] * f[7] / 2 - g[1]) * g[3], w = -(f[0] - g[0]) * g[3] + (f[1] - g[1]) * g[2]; return Math.abs(w) < 1 && u > -.3 && u < g[5] * g[7] + .3; }));
  for (const f of F) { const x = f[0] + f[2] * f[5] * f[7] / 2, z = f[1] + f[3] * f[5] * f[7] / 2, i = Math.floor(x / FELD), j = Math.floor(z / FELD), k = i + '_' + j; let q = K.get(k); if (!q) K.set(k, q = { x: (i + .5) * FELD, z: (j + .5) * FELD, l: [], m: null, soll: false }); q.l.push(f); }
}
function* baue(q) { const B = { planters: [], tables: [], lanterns: [], flowers: [], signs: [] }; for (const n of ART) B[n] = new G(n === 'glass' ? 1 : undefined);
  for (const f of q.l) { buildFronts([f], B, LEICHT ? 2 : 0); yield; }
  const m = []; if (B.signs.length) { const g = new G(); for (const [F0, u, v, w, br, , , i] of B.signs) { if (!i) continue; const h = .5, b = h * SB / SH, k = Math.min(b, br * 1.5) / b, a = b * k / 2, e = h * k / 2, n = SCHILD.length, y0 = 1 - i / n, y1 = 1 - (i - 1) / n; g.quad(F0, [u - a, v - e, w + .012], [u + a, v - e, w + .012], [u + a, v + e, w + .012], [u - a, v + e, w + .012], [1, 1, 1], [[0, y0], [1, y0], [1, y1], [0, y1]]); } const o = g.mesh(schilder(), false); if (o) { o.userData.fein = 60; m.push(o); fstand.dreiecke += o.geometry.attributes.position.count / 3; } }
  for (const n of ART) { const o = B[n].mesh(M[n], !LEICHT && (n === 'plaster' || n === 'cloth')); yield; if (!o) continue; if (n !== 'plaster' && n !== 'glass') o.userData.fein = n === 'stone' ? 110 : 70; m.push(o); fstand.dreiecke += o.geometry.attributes.position.count / 3; }
  merke(m); q.m = m; }
const weg = q => { for (const o of q.m) { fstand.dreiecke -= o.geometry.attributes.position.count / 3; vergiss(o); o.removeFromParent(); o.geometry.dispose(); } q.m = null; };
export function frontenTick(x, z, zeit = 2.5) { if (!K) return; const t0 = performance.now();
  if (!bau) { let b = null, bd = 1e9; for (const q of K.values()) { const d = Math.hypot(Math.max(0, Math.abs(q.x - x) - FELD / 2), Math.max(0, Math.abs(q.z - z) - FELD / 2)); q.soll = d < NAH; if (q.m && d > NAH + 45) { weg(q); return; } if (q.soll && !q.m && d < bd) { bd = d; b = q; } } if (!b) return; bau = baue(b); }
  let r; do r = bau.next(); while (!r.done && performance.now() - t0 < zeit); if (r.done) bau = null;
  fstand.ms = Math.max(fstand.ms, performance.now() - t0); fstand.felder = [...K.values()].filter(q => q.m).length; }
// Ortskerne ausserhalb der Stadt: Name der Datei, Mitte; geladen wird, sobald man näher als 1,2 km ist (Rahmen in tools/prep_fronten_altstadt.py)
const KERNE = [['neunkirch', -9890, 975], ['schleitheim', -11110, -5720], ['thayngen', 5690, -5860], ['hallau', -12890, 250], ['stein', 17210, 3745], ['diessenhofen', 8910, 655], ['wilchingen', -12350, 2900], ['rheinau', -1995, 5640]];
export function kernTick(x, z, da) { for (let i = 0; i < KERNE.length; i++) { const [n, a, b] = KERNE[i]; if (Math.hypot(a - x, b - z) > 1200) continue; KERNE.splice(i, 1); (async () => { const alt = n === 'stein' ? await (await fetch('data/stein.json')).json() : []; await ladeFronten('data/fronten_' + n + '.json?v=1', alt); })().catch(e => { console.warn('Fronten', n, e); }); return; } }
