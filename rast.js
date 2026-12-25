// Menschen, die verweilen: auf echten Sitzbänken (dinge.js) und zu zweit im Gespräch, nur wo auch sonst Leute sind (dichte).
// Kommt das Auto auf sie zu, stehen sie auf und gehen aus dem Weg wie alle anderen (weiche).
import { Mensch } from './menschen.js';
export function baueRast({ DI, dichte, weiche, groundAt, hAt, deck, inWater, fertig, crowd, camera, C, netz, leicht }) {
  const SITZ = leicht ? 5 : 10, PAAR = leicht ? 2 : 5, sitz = [], paar = [], zufall = (x, z, k) => { const s = Math.sin(x * 12.9898 + z * 78.233 + k * 37.719) * 43758.5453; return s - Math.floor(s); };
  let sd = 5; const r = () => (sd = (sd * 16807) % 2147483647) / 2147483647; for (let i = 0; i < SITZ; i++) sitz.push({ rig: new Mensch(r), b: null }); for (let i = 0; i < PAAR; i++) paar.push({ a: { rig: new Mensch(r) }, b: { rig: new Mensch(r) }, da: false });
  let warte = 0; const weg = (x, z) => Math.hypot(x - camera.position.x, z - camera.position.z);
  const wahl = () => { const L = []; for (const o of DI.nah) { if (o.k !== 2 && o.k !== 6 || o.f || Math.hypot(o.x - C.x, o.z - C.z) > 100) continue; o.voll ??= Math.max(.14, dichte(o.x, o.z) * .7); for (const s of [-1, 1]) if (zufall(o.x, o.z, s) < o.voll) L.push([o, s]); }
    for (const p of sitz) if (p.b && !L.some(q => q[0] === p.b && q[1] === p.s)) p.b = null;
    for (const [o, s] of L) { if (sitz.some(p => p.b === o && p.s === s)) continue; const p = sitz.find(p => !p.b); if (!p) break; p.b = o; p.s = s; p.ax = p.az = undefined; p.wT = 0; }
    for (const p of paar) { if (p.da && Math.hypot(p.x - C.x, p.z - C.z) < 125) continue; p.da = false; const w = Math.random() * 6.283, R = 40 + Math.random() * 60, h = netz().nah(C.x + Math.sin(w) * R, C.z + Math.cos(w) * R, 1, false); if (!h || h.d > 30 || h.e.l < 8 || h.e.n === 'N4' || !fertig(h.x, h.z) || dichte(h.x, h.z) < .5) continue;
      const P = netz().P, a = P[h.e.a], b = P[h.e.b], dx = (b[0] - a[0]) / h.e.l, dz = (b[1] - a[1]) / h.e.l, s = Math.random() < .5 ? 1 : -1, o = s * (h.e.w / 2 + 1.3), x = h.x - dz * o, z = h.z + dx * o; if ([-1, 0, 1].some(k => deck(x + dx * k, z + dz * k) > hAt(x + dx * k, z + dz * k) + 1.5) || inWater(x, z) || DI.nah.some(q => Math.hypot(q.x - x, q.z - z) < 1.6) || paar.some(q => q.da && Math.hypot(q.x - x, q.z - z) < 12)) continue;
      Object.assign(p, { da: true, x, z, dx, dz, t: Math.random() * 6, wer: 0 }); p.a.ax = p.b.ax = undefined; } };
  const zeige = (p, dt, x, z, yaw, h, unten) => { const m = { x, z }, y = groundAt(x, z, hAt(x, z) + 1), w = weiche(p, m, dt); if (w !== null || p.ax !== undefined) p.rig.update(dt, m.x, m.z, w ?? yaw, (_, a, b) => groundAt(a, b, y + .5) + .06, p, 0, true); else p.rig.ruhe(dt, x, y + unten, z, yaw, h); crowd.add(p.rig, weg(m.x, m.z)); };
  return { sitz, paar, tick(dt) { if ((warte -= dt) < 0) { warte = .5; wahl(); }
    for (const p of sitz) { const o = p.b; if (!o) continue; if (o.f) { p.b = null; continue; } const s = Math.sin(o.a), c = Math.cos(o.a), q = p.s * .42; if (o.k === 6) { zeige(p, dt, o.x + c * p.s * .6, o.z - s * p.s * .6, Math.atan2(-p.s * c, p.s * s), 4, HOCH); continue; } zeige(p, dt, o.x + c * q + s * VOR, o.z - s * q + c * VOR, o.a, 4, HOCH); }
    for (const p of paar) { if (!p.da) continue; if ((p.t -= dt) < 0) { p.t = 4 + Math.random() * 5; p.wer ^= 1; } const y = Math.atan2(p.dx, p.dz); zeige(p.a, dt, p.x - p.dx * .48, p.z - p.dz * .48, y, p.wer ? 2 : 3, .06); zeige(p.b, dt, p.x + p.dx * .48, p.z + p.dz * .48, y + Math.PI, p.wer ? 3 : 2, .06); } } };
}
const VOR = .06, HOCH = -.055;
