// IWC Manufakturzentrum im Mühlental (Strasse nach Hemmental): Grundriss und Höhen aus swissBUILDINGS3D und SWISSIMAGE (© swisstopo), Fassade frei nachgebaut, ohne Firmenlogo
import * as THREE from 'three/webgpu';
import { G, M, lin, scene } from './kit.js';
const O = [-793.2, -4202.8], S = [.252, .968], E = [.968, -.252], Y = 92.3, T = 97.5;   // Hanglage: Eingang an der Strasse (T) fünf Meter höher als der Hof im Osten (Y)
// s = nach Süden entlang der Strasse, e = nach Osten
const W = (e, s) => [O[0] + E[0] * e + S[0] * s, O[1] + E[1] * e + S[1] * s];
export const istIwc = q => q.every(p => { const x = p[0] - O[0], z = p[2] - O[1], e = x * E[0] + z * E[1], s = x * S[0] + z * S[1]; return e > -1.5 && e < 57 && s > -1.5 && s < 124; });
export function* baueIwc() {
  const Q = new G(), K = new G(), H = new G(), GL = new G(1), D = new G(), weiss = lin(0xf2f0ea), hell = lin(0xe4ddd0), beton = lin(0xb9b6ae), schwarz = [.025, .026, .03], braun = lin(0x4b2f27), chrom = lin(0xaab0b4), pv = [.012, .016, .035], gruen = [.16, .15, .07];
  // Seite: 'w' Westen (Strasse), 's' Süden, 'o' Osten, 'n' Norden; a..b entlang der Seite, c = Lage der Wand
  const rahmen = (d, a, b, c, y) => { const [p, t, l] = d === 'w' ? [W(c, a), S, b - a] : d === 's' ? [W(a, c), E, b - a] : d === 'o' ? [W(c, b), [-S[0], -S[1]], b - a] : [W(b, c), [-E[0], -E[1]], b - a]; return [{ x: p[0], y, z: p[1], tx: t[0], tz: t[1] }, l]; };
  const glas = (d, a, b, c, y0, y1, stock, sockel = .5) => { const [F, l] = rahmen(d, a, b, c, y0), h = y1 - y0, n = Math.max(1, Math.round(l / 2.7)), ns = Math.max(1, Math.round(h / stock)), b0 = l / n, sh = h / ns; Q.box(F, 0, l, -1.2, sockel, -.3, .12, beton);
    for (let j = 0; j < ns; j++) { const v0 = j ? j * sh + .28 : sockel, v1 = (j + 1) * sh - .28; for (let i = 0; i < n; i++) GL.quad(F, [i * b0 + .06, v0, .02], [(i + 1) * b0 - .06, v0, .02], [(i + 1) * b0 - .06, v1, .02], [i * b0 + .06, v1, .02], [1, 1, 1], [[0, 0], [1, 0], [1, 1], [0, 1]], [b0, v1 - v0, ((i * 7 + j * 13) % 10) / 10, 0]); if (j) Q.box(F, 0, l, j * sh - .28, j * sh + .28, -.1, .16, weiss); }
    for (let i = 0; i <= n; i++) K.box(F, i * b0 - .06, i * b0 + .06, sockel, h, -.05, .12, schwarz); K.quad(F, [0, 0, -.12], [l, 0, -.12], [l, h, -.12], [0, h, -.12], schwarz); };
  const lamellen = (d, a, b, c, y0, y1) => { const [F, l] = rahmen(d, a, b, c, y0), h = y1 - y0; Q.box(F, 0, l, -1.2, .5, -.3, .1, beton); H.quad(F, [0, 0, -.02], [l, 0, -.02], [l, h, -.02], [0, h, -.02], braun.map(v => v * .55)); for (let u = .2; u < l; u += .46) H.box(F, u, u + .2, .5, h - .3, 0, .2, braun); const n = Math.round(l / 5.4); for (let i = 0; i < n; i++) for (const v of h > 8 ? [1.4, 6.4] : [2.2]) { const u = (i + .5) * l / n; GL.quad(F, [u - 1.9, v, .23], [u + 1.9, v, .23], [u + 1.9, v + 2.3, .23], [u - 1.9, v + 2.3, .23], [1, 1, 1], [[0, 0], [1, 0], [1, 1], [0, 1]], [3.8, 2.3, ((i * 3 + v) % 10) / 10, 0]); K.box(F, u - 2, u + 2, v - .1, v, .18, .3, schwarz); K.box(F, u - 2, u + 2, v + 2.3, v + 2.4, .18, .3, schwarz); } };
  // Dachplatte: weisse Kante, begrünte Fläche
  const dach = (e0, e1, s0, s1, y, dk, ue, col) => { const [F] = rahmen('s', e0 - ue, e1 + ue, s0 - ue, y), l = e1 - e0 + 2 * ue, t = s1 - s0 + 2 * ue; Q.box(F, 0, l, -dk, 0, 0, t, weiss); Q.quad(F, [0, -dk - .01, 0], [l, -dk - .01, 0], [l, -dk - .01, t], [0, -dk - .01, t], hell); D.quad(F, [.7, .03, t - .7], [l - .7, .03, t - .7], [l - .7, .03, .7], [.7, .03, .7], col); };
  // Nordteil und Kopfbau
  glas('w', 0, 57.9, 0, T, 103, 5.5); glas('n', 0, 41.4, 0, Y, 103, 5.3); glas('o', 0, 67.4, 41.4, Y, 103, 5.3); dach(0, 41.4, 0, 57.9, 104.1, 1.1, .5, gruen); dach(23.4, 41.4, 57.9, 67.4, 104.1, 1.1, .5, gruen);
  glas('w', 10.7, 57.9, .4, 104.1, 106.9, 3, .1); glas('o', 10.7, 66.9, 22.9, 104.1, 106.9, 3, .1); glas('n', .4, 22.9, 11.1, 104.1, 106.9, 3, .1); dach(0, 23.4, 10.7, 66.9, 108, 1.1, .7, gruen);
  // Eingang: hohe Glaswand unter neun Meter ausladendem Vordach, schlanke Stützen, breite Freitreppe aus Beton
  glas('s', 0, 23.4, 57.9, T + .6, 106.9, 9, .15); for (const e of [.5, 7.9, 15.4, 22.8]) { const p = W(e, 66.2), m = new THREE.Mesh(new THREE.CylinderGeometry(.16, .16, 107 - T, 16), new THREE.MeshStandardNodeMaterial({ color: 0xc9ced2, roughness: .22, metalness: .85 })); m.position.set(p[0], (107 + T) / 2, p[1]); m.castShadow = true; scene.add(m); }
  yield; { const [F] = rahmen('s', -.6, 24, 57.9, T); for (let k = 0; k < 5; k++) Q.box(F, -k * .4, k ? 14.4 : 24.6, -5.5, .6 - k * .13, 0, 8.6 + k * .4, beton); }
  // Südteil: Produktion mit braunen Lamellen, Solardach
  lamellen('w', 67.4, 122.4, 13.6, T - .5, 103); lamellen('s', 13.6, 55.1, 122.4, Y, 103); lamellen('o', 67.4, 122.4, 55.1, Y, 103); lamellen('n', 41.4, 55.1, 67.4, Y, 103); lamellen('w', 57.9, 67.4, 23.4, Y, 103); dach(13.6, 55.1, 67.4, 122.4, 104.1, 1.1, .5, [.20, .19, .17]);
  yield; { const [F] = rahmen('s', 13.6, 55.1, 67.4, 104.1); for (let u = 6.5; u < 39; u += 2.05) for (let w = 3; w < 52; w += 6.2) if (!(w > 32 && w < 38 && u < 12)) D.quad(F, [u, .3, w + 5.9], [u + 1.9, .5, w + 5.9], [u + 1.9, .5, w], [u, .3, w], pv); const [B] = rahmen('s', 3, 11, 22, 108); for (let u = 1; u < 11; u += 2.05) for (let w = 0; w < 36; w += 6.2) D.quad(B, [u, .3, w + 5.9], [u + 1.9, .5, w + 5.9], [u + 1.9, .5, w], [u, .3, w], pv); K.box(B, 13.5, 18, 0, 2.2, 8, 24, chrom); }
  Q.mesh(M.plaster); K.mesh(M.metal); H.mesh(M.wood); D.mesh(M.plaster); GL.mesh(M.glass, false);
}
