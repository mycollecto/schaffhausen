// Fahrverbote der Altstadt (swissTLM3D, © swisstopo): Das Schild erscheint beim Tacho, gesperrt wird nichts.
const abst = (L, x, z) => { let b = 1e9; for (const [a, c, d, e] of L) { if (Math.min(a, d) - 30 > x || Math.max(a, d) + 30 < x || Math.min(c, e) - 30 > z || Math.max(c, e) + 30 < z) continue; const p = d - a, q = e - c, u = Math.max(0, Math.min(1, ((x - a) * p + (z - c) * q) / (p * p + q * q || 1))); b = Math.min(b, Math.hypot(a + p * u - x, c + q * u - z)); } return b; };
export function baueZonen(d) {
  const drin = (x, z, r = 9) => { if (x < -60 || x > 720 || z < -470 || z > 240) return false; const v = abst(d.v, x, z); return v < r && v < abst(d.f, x, z); };
  let an = false, draussen = 9; const tick = (dt, x, z) => { if (drin(x, z)) { an = true; draussen = 0; } else if ((draussen += dt) > 1.5) an = false; };
  return { drin, tick, get an() { return an; } };
}
