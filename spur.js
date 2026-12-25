// Routenband: liegt vor Abbiegungen, nach dem Start der Führung und vor dem Ziel auf der eigenen Fahrspur. Ein Netz, ein Material, ein Zeichenaufruf.
import * as THREE from 'three/webgpu';
import { attribute, uniform, vec3, smoothstep, mix, float } from 'three/tsl';
const N = 52, D = 2, B = .62;
export function baueSpur({ scene, boden, spur, mrt }) {
  const P = new Float32Array(N * 6), A = new Float32Array(N * 4), I = [], S = new Float64Array(N).fill(-1);
  for (let i = 0; i < N; i++) { A[i * 4] = A[i * 4 + 2] = 0; A[i * 4 + 1] = -1; A[i * 4 + 3] = 1; const j = (i + 1) % N; I.push(i * 2, i * 2 + 1, j * 2, i * 2 + 1, j * 2 + 1, j * 2); }
  const g = new THREE.BufferGeometry(), pa = new THREE.BufferAttribute(P, 3).setUsage(THREE.DynamicDrawUsage), aa = new THREE.BufferAttribute(A, 2).setUsage(THREE.DynamicDrawUsage);
  g.setAttribute('position', pa); g.setAttribute('sq', aa); g.setIndex(I);
  const m = new THREE.MeshBasicNodeMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -5, polygonOffsetUnits: -10 }), uS = uniform(0), uA = uniform(0);
  const q = attribute('sq', 'vec2'), s = q.x, r = q.y.abs(), d = s.sub(uS);
  // Pfeilmuster alle 6 m, Spitze in Fahrtrichtung; über die Nahtstelle des Rings hinweg ist das Band durchsichtig, weil die Naht auf dem fernen Ende liegt und weit hinter dem Auto zählt
  const f = s.add(r.mul(-.9)).div(6).fract(), pfeil = smoothstep(.0, .06, f).mul(smoothstep(.36, .3, f));
  m.colorNode = mix(vec3(.9, .07, .3), vec3(1, .62, .74), pfeil.max(smoothstep(.8, .9, r)));
  m.opacityNode = smoothstep(4, 14, d).mul(smoothstep(96, 60, d)).mul(smoothstep(1, .93, r)).mul(uA).mul(float(.82)); if (mrt) m.mrtNode = mrt;
  const netz = new THREE.Mesh(g, m); netz.frustumCulled = false; netz.renderOrder = 2; scene.add(netz);
  let L = null, z = 0, an = 0, sg = 0; const leer = () => { S.fill(-1); };
  return { netz, get an() { return an; }, tick(dt, l, s0, y0) {
    if (l !== L) { L = l; z = 0; leer(); } let soll = 0;
    if (l) { z += dt; const t = l.T.find(q => q.s > s0 - 20); if (z < 6 || t && t.s - s0 < 120 || l.L - s0 < 120) soll = 1; }
    an += Math.max(-dt * 1.6, Math.min(dt * 2.4, soll - an)); uA.value = an; sg = Math.abs(s0 - sg) > 12 ? s0 : sg + (s0 - sg) * Math.min(1, dt * 7); uS.value = sg; if (!l || an <= 0) return;
    let neu = false, y = y0; const k0 = Math.ceil(Math.max(0, s0) / D);
    for (let k = k0; k < k0 + N - 1; k++) { const i = k % N; if (S[i] === k) { y = P[i * 6 + 1]; continue; } S[i] = k; neu = true; const w = Math.min(l.L - .5, k * D), p = l.glatt(w), o = (spur(l.glatt(w - 5)[4]) + spur(p[4]) + spur(l.glatt(w + 5)[4])) / 3;
      for (const e of [0, 1]) { const b = o + (e ? B : -B), x = p[0] - p[3] * b, zz = p[1] + p[2] * b, j = i * 6 + e * 3; P[j] = x; P[j + 1] = boden(x, zz, y + 1.2) + .035; P[j + 2] = zz; A[i * 4 + e * 2] = k * D > l.L ? 1e5 : k * D; } y = P[i * 6 + 1]; }
    if (neu) { const i = (k0 + N - 1) % N, h = (k0 + N - 2) % N; S[i] = -1; for (let j = 0; j < 6; j++) P[i * 6 + j] = P[h * 6 + j]; A[i * 4] = A[i * 4 + 2] = -1e5; pa.needsUpdate = aa.needsUpdate = true; }
  } };
}
