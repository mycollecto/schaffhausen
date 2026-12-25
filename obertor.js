// Kreisel am Obertor: durchgehende Platte über den Gleisen mit geschwungenen Rändern. Daten: tools/prep_obertor.py (Luftbild, swissALTI3D).
import * as THREE from 'three/webgpu';
export const baueObertor = ({ G, scene, RM, conc, inPoly, platten }) => fetch('data/obertor.json').then(r => r.json()).then(d => {
  const hoch = (x, z) => { const u = Math.min(d.n - 1.001, Math.max(0, x - d.x0)), v = Math.min(d.m - 1.001, Math.max(0, z - d.z0)), c = u | 0, r = v | 0, a = u - c, b = v - r, y = d.y, i = r * d.n + c; return (y[i] * (1 - a) + y[i + 1] * a) * (1 - b) + (y[i + d.n] * (1 - a) + y[i + d.n + 1] * a) * b; };
  platten.push({ x0: d.x0, z0: d.z0, x1: d.x0 + d.n, z1: d.z0 + d.m, hoch, drin: (x, z) => inPoly(x, z, d.um) });
  const [kx, kz, R, ky] = d.k, P = [], rd = [], cut = [], N = []; for (const p of d.p) { P.push(p[0], p[1], p[2]); rd.push(p[0] / 4, p[2], 0, 8); cut.push(2); N.push(0, 1, 0); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('rd', new THREE.Float32BufferAttribute(rd, 4)); g.setAttribute('cut', new THREE.Float32BufferAttribute(cut, 1)); g.setIndex(d.i); const m = new THREE.Mesh(g, RM); m.name = 'Obertor'; m.receiveShadow = true; scene.add(m);
  const B = new G(), L_ = new G(), I = { x: 0, y: 0, z: 0, tx: 1, tz: 0 }, BET = [.50, .48, .44], KIES = [.47, .43, .37], WEISS = [.80, .79, .76], GELB = [.80, .56, .06], DUNKEL = [.22, .21, .20], q = (a, b, c, e, f) => B.quad(I, a, b, c, e, f), strich = (a, b, c, e, f) => L_.quad(I, a, b, c, e, f), auf = (x, z, h) => [x, hoch(x, z) + h, z];
  // Insel: heller Rand, Kiesfläche
  const n = 40, K = (i, r, h) => { const w = i / n * 6.2832, x = kx + Math.cos(w) * r, z = kz + Math.sin(w) * r; return [x, hoch(x, z) + h, z]; };
  for (let i = 0; i < n; i++) { q(K(i, R + .45, 0), K(i + 1, R + .45, 0), K(i + 1, R + .4, .14), K(i, R + .4, .14), WEISS); q(K(i, R + .4, .14), K(i + 1, R + .4, .14), K(i + 1, R, .17), K(i, R, .17), WEISS); const M = [kx, ky + .34, kz]; q(K(i, R, .17), K(i + 1, R, .17), M, M, KIES); }
  // Fussgängerstreifen an den beiden Armen nach Norden, Wartelinien an den Einfahrten
  const streifen = (x0, z0, x1, z1, b) => { const l = Math.hypot(x1 - x0, z1 - z0), tx = (x1 - x0) / l, tz = (z1 - z0) / l, k = Math.round(l / 1); for (let i = 0; i < k; i++) { const s = (i + .25) * l / k, e = s + .5, p = (u, v) => auf(x0 + tx * u - tz * v, z0 + tz * u + tx * v, .035); strich(p(s, -b), p(e, -b), p(e, b), p(s, b), GELB); } };
  streifen(17.6, -84.2, 28, -84.2, 2); streifen(52.6, -83.2, 60.4, -80.6, 2);
  for (const [w0, w1] of [[-2.05, -1.45], [-.62, -.12], [.22, .72], [1.62, 2.2]]) for (let w = w0; w < w1; w += .075) { const f = (a, r) => auf(kx + Math.cos(a) * r, kz + Math.sin(a) * r, .035); strich(f(w, 14.9), f(w + .04, 14.9), f(w + .04, 15.4), f(w, 15.4), WEISS); }
  // Stirnseite der Platte, Untersicht und Widerlager
  for (const L of d.rand) for (let i = 1; i < L.length; i++) { const a = L[i - 1], b = L[i], t = (p, h) => [p[0], p[1] + h, p[2]]; q(t(a, -1.35), t(b, -1.35), t(b, .2), t(a, .2), BET); }
  const [NR, SR] = d.rand, tief = (x, z) => [x, hoch(x, z) - 1.3, z]; for (let x = 31; x < 50; x += 2) for (let z = -80; z < -49; z += 2) { const c = [[x, z], [x + 2, z], [x + 2, z + 2], [x, z + 2]]; if (c.every(p => inPoly(p[0], p[1], d.um))) q(...c.map(p => tief(...p)), DUNKEL); }
  for (const x of [31.2, 49.6]) for (let z = -88; z < -42; z += 2) { if (!inPoly(x, z, d.um) || !inPoly(x, z + 2, d.um)) continue; const y = Math.min(hoch(x, z), hoch(x, z + 2)) - .25; q([x, 21, z], [x, 21, z + 2], [x, y, z + 2], [x, y, z], [.36, .35, .33]); }
  B.mesh(conc); const farbe = conc.clone(); farbe.polygonOffset = true; farbe.polygonOffsetFactor = -4; farbe.polygonOffsetUnits = -14; L_.mesh(farbe).castShadow = false;
});
