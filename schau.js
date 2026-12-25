// «Ansehen»: kurze Kamerafahrt an Orten, die man mit dem Auto nicht oder nur von einer Seite sieht. Je Bild: Start, Ende, Blickpunkte, Öffnungswinkel, Dauer, Text
export const SCHAU = {
};
const WO = {  };
const weich = u => u * u * (3 - 2 * u), mix = (p, q, u) => p.map((v, i) => v + (q[i] - v) * u);
export function baueSchau({ knopf, hint, setFov }) {
  let L = null, i = 0, t = 0, ort = ''; const ende = () => { L = null; document.body.classList.remove('schau'); knopf.textContent = 'Ansehen'; }; const start = () => { if (L) return ende(); if (!SCHAU[ort]) return; L = SCHAU[ort]; i = 0; t = 0; knopf.textContent = 'Weiterfahren'; document.body.classList.add('schau'); hint(L[0].text); }; knopf.onclick = start;
  return { get an() { return !!L; }, start, ende, nah(x, z) { if (L) return; const n = Object.keys(WO).find(k => Math.hypot(WO[k][0] - x, WO[k][1] - z) < WO[k][2]) || ''; if (n !== ort) { ort = n; knopf.hidden = !n; } }, tick(dt, cam) { const s = L[i], u = weich(Math.min(1, t / s.t)); cam.position.set(...mix(s.von, s.bis, u)); cam.lookAt(...mix(s.a, s.b, u)); setFov(s.f, 9); t += dt; if (t > s.t + .8) { t = 0; if (++i >= L.length) ende(); else hint(L[i].text); } } };
}
