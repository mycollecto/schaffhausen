// Schloss Laufen und Burg Hohenklingen stehen als eigene Dateien im Ordner burg/. Beim Bauen der Hauskachel werden ihre Dreiecke aus dem Gebäudemodell
// herausgenommen und hier gesammelt; das nachgeladene Bauwerk setzt sie in eigenen Materialien wieder zusammen.
import { G, M, lin, rnd } from './kit.js';
export const TEILE = { laufen: [], klingen: [] };
const ZEIT = { laufen: 0, klingen: 0 }, LF = new Set(['150,90,70', '213,197,169', '160,78,52', '243,229,197', '231,221,149', '176,96,64', '230,186,150', '212,196,168', '240,218,172']);
const ORT = { '2688_1281': 'laufen', '2706_1280': 'klingen' };
// q: drei Ecken, c: Farbe der ersten Ecke. true = gehört zur Burg, nicht in der Kachel zeichnen
export const burgDreieck = (id, q, C, o) => { const n = ORT[id]; if (!n) return false; const x = (q[0][0] + q[1][0] + q[2][0]) / 3, z = (q[0][2] + q[1][2] + q[2][2]) / 3, dach = C[o + 3] === 255, f = C[o] + ',' + C[o + 1] + ',' + C[o + 2], nimm = a => { if (!ZEIT[n]) TEILE[n].push(...q[0], ...q[1], ...q[2], a); return true; };
  if (n === 'laufen') { if (x < -1195 || x > -1131 || z < 2119 || z > 2218) return false; if (x < -1190.5 && z > 2156 && z < 2159.5) return true; /* Lift: eigen */ if (x < -1190 || !LF.has(f)) return false; return nimm((dach ? 0 : 1) + (f === '160,78,52' || f === '243,229,197' || f === '231,221,149' ? 2 : 0)); }
  if (x < 17077 || x > 17147 || z < 2943 || z > 2972.5) return false; if (z > 2960.8 && (f === '86,90,92' || f === '246,216,206' && x > 17108 && !(x < 17137.2 && z < 2961.7))) return nimm(dach ? 0 : 1); return true; };
export const burgBauen = id => { const n = ORT[id]; if (!n || ZEIT[n] || !TEILE[n].length) return; ZEIT[n] = 1; const u = new URL('burg/' + n + '.js', document.baseURI).href, los = v => import(u).then(async m => { for (const g = m.baue({ G, M, lin, rnd, TEILE }); !g.next().done;) await new Promise(r => requestAnimationFrame(r)); TEILE[n].length = 0; }).catch(e => { console.warn(n, e); if (v) setTimeout(() => los(v - 1), 6000); }); los(5); };
