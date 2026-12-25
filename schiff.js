// Kursschiff: liegt an der Schifflände beim Güterhof, fährt rheinaufwärts bis unterhalb Büsingen und wieder zurück.
// Es bleibt immer oberhalb der Strassenbrücke nach Feuerthalen.
import * as THREE from 'three/webgpu';
const W = [[815, 70], [790, 78], [777, 103], [789, 128], [818, 138], [870, 134], [925, 142], [1000, 160], [1150, 226], [1300, 345], [1450, 443], [1600, 562], [1750, 703], [1900, 826], [2050, 920], [2120, 965], [2150, 962], [2140, 935], [2100, 912], [1975, 838], [1900, 790], [1750, 652], [1600, 495], [1450, 368], [1300, 280], [1150, 196], [1000, 126], [925, 100], [870, 82]];
const HALT = 60, V = 5;
export function baueSchiff(g, hoehe) {
  const k = new THREE.CatmullRomCurve3(W.map(([x, z]) => new THREE.Vector3(x, 0, z)), true, 'centripetal'); k.arcLengthDivisions = 600;
  const L = k.getLength(), p = new THREE.Vector3(), t = new THREE.Vector3(); let s = 0, warte = HALT, v = 0;
  const tick = (dt, uhr) => {
    if (warte > 0) { warte -= dt; v = 0; } else { const rest = L - s; v = Math.min(V, v + dt * .35, Math.sqrt(2 * .12 * rest) + .15); s += v * dt; if (s >= L) { s = 0; warte = HALT; } }
    const u = s / L; k.getPointAt(u, p); k.getTangentAt(u, t); g.position.set(p.x, (hoehe(p.x, p.z) ?? 10.95) + .1 + Math.sin(uhr * .9) * .03, p.z); g.rotation.set(Math.sin(uhr * .7) * .008, Math.atan2(-t.z, t.x), 0);
  };
  return { tick, setz: m => { s = m; warte = 0; }, L };
}
