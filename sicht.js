// Weniger zeichnen: Was hinter einem Hügel oder einer Häuserzeile liegt, muss die Grafikkarte gar nicht erst zeichnen.
// Rund um die Kamera entsteht laufend ein Horizont aus Gelände und Hausdächern (512 Richtungen); jedes Teil der Stadt,
// das ganz darunter liegt, fällt weg. Rechnet auf dem Prozessor und läuft darum auf jedem Gerät, auch unter WebGL.
// Ebenen: 0 = überall sichtbar, 1 = nicht in der Spiegelung des Rheins, 2 = weder in der Spiegelung noch im Schatten (Fensterrahmen, Läden, Gesimse ab userData.fein Metern).
import * as THREE from 'three/webgpu';
import { LEICHT } from './geraet.js';
const AZ = 512, KREIS = Math.PI * 2, DK = []; for (let d = 6; d < 7000; d += Math.max(2, d * .03)) DK.push(d); const NK = DK.length, SI = new Float32Array(AZ), CO = new Float32Array(AZ); for (let a = 0; a < AZ; a++) { SI[a] = Math.sin((a + .5) / AZ * KREIS); CO[a] = Math.cos((a + .5) / AZ * KREIS); }
let H = new Float32Array(AZ * NK), H2 = new Float32Array(AZ * NK), an = false;
export const GEL = new Map(), DACH = new Map();      // Kachel → Gelände (251², 4 m) und Dachhöhen (500², 2 m), beide als (Höhe + 80) · 50
export const gelaende = (te, tn, h) => GEL.set(te * 10000 + tn, h), dachWeg = (te, tn) => { DACH.delete(te * 10000 + tn); lk = -1; }, gelaendeWeg = (te, tn) => { GEL.delete(te * 10000 + tn); lk = -1; };
// Dachflächen eines Quadratkilometers ins Raster zeichnen; danach eine Zelle Rand abziehen, damit nie zu viel verdeckt wird
export function dach(te, tn, p, ix, x0, z0) { const n = 500, R = new Uint16Array(n * n); for (let i = 0; i < ix.length; i += 3) { const a = ix[i] * 3, b = ix[i + 1] * 3, c = ix[i + 2] * 3, ax = (p[a] - x0) / 2, az = (p[a + 2] - z0) / 2, bx = (p[b] - x0) / 2, bz = (p[b + 2] - z0) / 2, cx = (p[c] - x0) / 2, cz = (p[c + 2] - z0) / 2, D = (bz - cz) * (ax - cx) + (cx - bx) * (az - cz); if (Math.abs(D) < .05) continue;
    const i0 = Math.max(0, Math.ceil(Math.min(ax, bx, cx) - .5)), i1 = Math.min(n - 1, Math.floor(Math.max(ax, bx, cx) - .5)), j0 = Math.max(0, Math.ceil(Math.min(az, bz, cz) - .5)), j1 = Math.min(n - 1, Math.floor(Math.max(az, bz, cz) - .5)); for (let j = j0; j <= j1; j++) for (let k = i0; k <= i1; k++) { const x = k + .5, z = j + .5, u = ((bz - cz) * (x - cx) + (cx - bx) * (z - cz)) / D, v = ((cz - az) * (x - cx) + (ax - cx) * (z - cz)) / D; if (u < 0 || v < 0 || u + v > 1) continue; const h = (u * p[a + 1] + v * p[b + 1] + (1 - u - v) * p[c + 1] + 80) * 50; if (h > R[j * n + k]) R[j * n + k] = h; } }
  const S = new Uint16Array(n * n); for (let j = 1; j < n - 1; j++) for (let k = 1; k < n - 1; k++) { const o = j * n + k; if (!R[o]) continue; let m = R[o]; for (const q of [o - 1, o + 1, o - n, o + n, o - n - 1, o - n + 1, o + n - 1, o + n + 1]) if (R[q] < m) m = R[q]; S[o] = m; } DACH.set(te * 10000 + tn, S); }
let E0 = 0, N0 = 0, lk = -1, lg = null, ld = null; export const ursprung = (e, n) => { E0 = e; N0 = n; };
export const ursprungWert = () => [E0, N0];
export const dachRaster = (te, tn) => DACH.get(te * 10000 + tn);
export const deck = (x, z) => { const E = x + E0, N = N0 - z, te = Math.floor(E / 1000), tn = Math.floor(N / 1000), k = te * 10000 + tn; if (k !== lk) { lk = k; lg = GEL.get(k); ld = DACH.get(k); } if (!lg) return -1e4; const fx = E - te * 1000, fz = 1000 - (N - tn * 1000), c = fx / 4 | 0, r = fz / 4 | 0, o = (r > 249 ? 249 : r) * 251 + (c > 249 ? 249 : c); let h = Math.min(lg[o], lg[o + 1], lg[o + 251], lg[o + 252]); if (ld) { const q = ld[Math.min(499, fz / 2 | 0) * 500 + Math.min(499, fx / 2 | 0)]; if (q > h) h = q; } return h / 50 - 80; };
// ---------- angemeldete Teile ----------
const FT = LEICHT ? .6 : 1; const T = new Map(); let geo = null; const bx = new THREE.Box3();
export const formen = g => { geo = g; };
export function merke(l) { for (const m of l) { if (!m.isMesh || m.userData.nie || T.has(m) || m.isSkinnedMesh || !m.geometry?.attributes.position) continue; if (m.isInstancedMesh) { m.computeBoundingBox(); bx.copy(m.boundingBox); } else { if (!m.geometry.boundingBox) m.geometry.computeBoundingBox(); bx.copy(m.geometry.boundingBox); } m.updateMatrixWorld(); bx.applyMatrix4(m.matrixWorld); if (!isFinite(bx.min.x) || !isFinite(bx.max.y)) continue; const k = m.userData.k; m.userData.fest = 1; T.set(m, { x: (bx.min.x + bx.max.x) / 2, z: (bx.min.z + bx.max.z) / 2, r: Math.hypot(bx.max.x - bx.min.x, bx.max.z - bx.min.z) / 2, h: bx.max.y + (k ? 1 : .3), k, g0: m.geometry }); pruefe(m, T.get(m)); } }
export const teile = T;
export const vergiss = m => { T.delete(m); };
const P = { x: 0, y: -1e9, z: 0 }, C = { x: 0, y: 0, z: 0, f: 1 }; let neben = -1, zaehl = 0; export const stand = { teile: 0, gezeigt: 0 };
function pruefe(m, t) { const dx = t.x - C.x, dz = t.z - C.z, d = Math.sqrt(dx * dx + dz * dz), dn = d - t.r, e = dn * C.f; let v = true;
  if (an && dn > 24) { const w = Math.asin(Math.min(1, t.r / d)), a = Math.atan2(dx, dz), q = AZ / KREIS, a0 = Math.floor((a - w) * q) - 1, a1 = Math.ceil((a + w) * q) + 1; let k = 0, k1 = NK - 1; while (k < k1) { const u = (k + k1 + 1) >> 1; if (DK[u] <= dn) k = u; else k1 = u - 1; } const s = (t.h - P.y + .5) / (t.h > P.y ? dn : d + t.r); v = false; for (let i = a0; i <= a1; i++) if (H[((i % AZ) + AZ) % AZ * NK + k] < s) { v = true; break; } }
  if (t.k === 'shr' && e > (t.weg ? 400 : 440)) { v = false; t.weg = true; } else t.weg = false;
  // ferne Bäume mit weniger Flächen
  if (v && geo && t.k) { const u = t.k === 'fcon' || t.k === 'con' ? (e > (t.l ? 330 : 370) * FT ? geo.ncon : null) : t.k === 'dec' ? (e > (t.l ? 250 : 280) * FT ? geo.far : null) : null; if (!!u !== !!t.l) { t.l = !!u; m.geometry = u || t.g0; } }
  m.layers.mask = !v ? 0 : t.k === 'shr' || m.userData.flach || e > 1500 ? 2 : m.userData.fein && e > m.userData.fein ? (e > (LEICHT ? 2.6 : 6) * m.userData.fein ? 0 : 4) : 1; if (v) zaehl++; }
const alle = () => { zaehl = 0; for (const [m, t] of T) pruefe(m, t); stand.teile = T.size; stand.gezeigt = zaehl; };
const horizont = (a0, a1) => { for (let a = a0; a < a1; a++) { let m = -1e9; const s = SI[a], c = CO[a], o = a * NK; for (let k = 0; k < NK; k++) { H2[o + k] = m; const d = DK[k], h = deck(P2.x + s * d, P2.z + c * d); if (h > -1e3 && d > ab) { const t = (h - P2.y) / d; if (t > m) m = t; } } } };      // H[k] = steilster Blick auf Deckung näher als DK[k]
const P2 = { x: 0, y: 0, z: 0 }; let letzt = 0, ab = 0; const boden = (x, z) => { lk = -1; deck(x, z); ld = null; const h = deck(x, z); lk = -1; return h; };
export function sicht(cam, frei) { const p = cam.position; C.x = p.x; C.y = p.y; C.z = p.z; C.f = Math.tan(cam.fov * Math.PI / 360) / .577; const sprung = Math.hypot(p.x - P.x, p.z - P.z) > 40 || Math.abs(p.y - P.y) > 12;
  if (frei || boden(p.x, p.z) > p.y - .3) { if (an || sprung) { an = false; Object.assign(P, { x: p.x, y: p.y, z: p.z }); alle(); } neben = -1; return; }      // im Tunnel, im Raum: alles zeigen
  if (neben < 0) ab = deck(p.x, p.z) > p.y - .3 ? 20 : 0;      // dicht an oder unter einem Dach: die nächsten 20 m nicht als Deckung zählen
  if (sprung || !an) { Object.assign(P2, { x: p.x, y: p.y, z: p.z }); horizont(0, AZ); neben = AZ; }
  if (neben < 0) { if (Math.hypot(p.x - P.x, p.z - P.z) < .4 && Math.abs(p.y - P.y) < .15) { if (++letzt < 40) return; } letzt = 0; Object.assign(P2, { x: p.x, y: p.y, z: p.z }); neben = 0; return; }
  if (neben < AZ) { horizont(neben, neben + 64); neben += 64; return; }
  [H, H2] = [H2, H]; Object.assign(P, P2); an = true; neben = -1; alle(); }
