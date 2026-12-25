// Strassenlaternen: Mit Tempo angefahren kippen sie um, langsam angefahren sind sie fest. Weit weg stehen sie wieder auf.
import * as THREE from 'three/webgpu';
const Z = 40, GIT = new Map(), key = (i, j) => i * 8192 + j;
// e = { x, y, z, t: [[Mesh, Nummer], …] }
export const lampeMerken = e => { const k = key(Math.floor(e.x / Z), Math.floor(e.z / Z)); (GIT.get(k) || GIT.set(k, []).get(k)).push(e); };
const lebt = e => e.t[0][0].parent;
export function baueLaternen({ knall }) {
  const um = new Set(), M = new THREE.Matrix4(), R = new THREE.Matrix4(), A = new THREE.Vector3();
  const zeig = e => { R.makeRotationAxis(A.set(e.dz, 0, -e.dx), e.w); for (const [i, [m, n]] of e.t.entries()) { M.copy(e.o[i]); const p = M.elements; p[12] -= e.x; p[13] -= e.y; p[14] -= e.z; M.premultiply(R); p[12] += e.x; p[13] += e.y; p[14] += e.z; m.setMatrixAt(n, M); m.instanceMatrix.needsUpdate = true; } };
  const steh = e => { for (const [i, [m, n]] of e.t.entries()) { m.setMatrixAt(n, e.o[i]); m.instanceMatrix.needsUpdate = true; } e.o = null; um.delete(e); };
  return { get alle() { return [...GIT.values()].flat(); }, um, GIT, tick(dt, C, aktiv) {
    const s = Math.sin(C.yaw), c = Math.cos(C.yaw), V = Math.hypot(C.vx, C.vz), HL = C.rad ? .8 : 2.35, HB = C.rad ? .42 : 1.08, ci = Math.floor(C.x / Z), cj = Math.floor(C.z / Z);
    if (aktiv) for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) { const L = GIT.get(key(ci + i, cj + j)); if (!L) continue; for (let n = L.length - 1; n >= 0; n--) { const e = L[n]; if (!lebt(e)) { L.splice(n, 1); continue; } if (e.o) continue; const X = e.x - C.x, D = e.z - C.z; if (X * X + D * D > 12 || Math.abs(e.y - C.y) > 2) continue; const l = X * s + D * c, q = X * c - D * s; if (Math.abs(l) > HL || Math.abs(q) > HB) continue;
      if (V > 5 && !C.rad) { e.o = e.t.map(([m, n]) => { const o = new THREE.Matrix4(); m.getMatrixAt(n, o); return o; }); e.dx = C.vx / V; e.dz = C.vz / V; e.w = .02; e.v = Math.min(3.2, .7 + V * .06); um.add(e); const k = V > 20 ? .9 : .8; C.vx *= k; C.vz *= k; C.sp *= k; knall?.(Math.min(1, V / 16), 3); }
      else { const vor = HL - Math.abs(l) < HB - Math.abs(q), w = vor ? (l < 0 ? 1 : -1) * (HL - Math.abs(l)) : (q < 0 ? 1 : -1) * (HB - Math.abs(q)); C.x += vor ? s * w : c * w; C.z += vor ? c * w : -s * w; if (vor) { C.vx = C.vz = C.sp = 0; } } } }
    for (const e of um) { if (!lebt(e)) { um.delete(e); continue; } if (Math.hypot(e.x - C.x, e.z - C.z) > 160) { steh(e); continue; } if (e.v === 0) continue; e.v += 2.4 * Math.sin(e.w) * dt; e.w += e.v * dt; if (e.w > 1.53) { e.w = 1.53; e.v = e.v > .9 ? -e.v * .16 : 0; } zeig(e); } } };
}
