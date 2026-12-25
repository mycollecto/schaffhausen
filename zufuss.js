// Zu Fuss: überall aussteigen und herumgehen; dazu Aussichtspunkte, die man auch in echt betreten darf.
// m = Mitte, geh = Radius, in dem man sich bewegt, y = Augenhöhe (sonst Boden + 1,7), nah = Umkreis, in dem der Knopf erscheint
import { INNEN, INNEN_X, betrete, verlasse } from './innen.js';
import { TURMSICHT } from './randen.js';
import { munotTick } from './burg.js';
const AUGE = 1.7;
export const AUSSICHT = [
  { n: 'Munot', knopf: 'Auf die Zinne', m: [672.6, -109.1], nah: 95, y: 64.2, yaw: -.62, geh: 19.5, start: 19.3, zinne: 1, hoch: 24, weiter: 14, ort: 'Zinne', zur: 1, text: 'Munot-Zinne: Schau dich um. Durch den Turm führt die Reitschnecke hinunter in die Kasematte' },
  { n: 'Säckelamtshüsli', knopf: 'Aussicht', m: [-764, -1538], nah: 150, yaw: .6, geh: 16, hoch: 4, text: 'Säckelamtshüsli: Blick über Schaffhausen, im Süden die Alpen' },
  { n: 'Schloss Laufen', knopf: 'Zum Belvedere', m: [-1165, 2109.8], bei: [-1190, 2165], nah: 130, y: 16.65, poly: [[-1172, 2110.2], [-1164, 2108.8], [-1157.8, 2109.3], [-1157.3, 2111.2], [-1164, 2111.3], [-1172.2, 2112]], yaw: 3.35, pitch: -.3, hoch: 8, weiter: 3, ort: 'Belvedere', text: 'Belvedere: der Rheinfall in seiner ganzen Breite' },
  { m: [-1167.5, 2091.4], y: 7.4, poly: [[-1168.9, 2088.9], [-1165.7, 2090.6], [-1162.8, 2092.8], [-1160.9, 2094.5], [-1158.6, 2097], [-1159.2, 2098.2], [-1163, 2096.8], [-1168.4, 2095.2], [-1172.9, 2095.7], [-1174.2, 2094], [-1171, 2090.8]], yaw: 3.1, pitch: -.12, hoch: 6, weiter: 15, ort: 'Fischetz', text: 'Fischetz: direkt über dem tosenden Wasser' },
  { n: 'Kirche St. Johann', knopf: 'Hineingehen', m: [403, -40], bei: [390, -55], nah: 45, innen: 'johann', text: 'Stadtkirche St. Johann: weisse Hallen, Stuckdecke von 1733 und die grosse Kuhn-Orgel' },
  { n: 'Kloster Allerheiligen', knopf: 'Hineingehen', m: [372, 78], bei: [362, 76], nah: 48, innen: 'muenster', weiter: 6, ort: 'Münster', text: 'Münster zu Allerheiligen: romanische Säulenbasilika' },
  { m: [400, 110], innen: 'kreuzgang', weiter: 7, ort: 'Kreuzgang', text: 'Kreuzgang mit dem Junkernfriedhof, dem alten Friedhof der Schaffhauser Oberschicht' },
  { m: [428, 93], innen: 'glocke', weiter: 5, ort: 'Schillerglocke', text: 'Schillerglocke von 1486: Ihre Inschrift steht über Schillers «Lied von der Glocke»' },
  ...TURMSICHT,
  { n: 'Bergkirche St. Moritz', knopf: 'Hineingehen', m: [-12750, -535], bei: [-12750, -532], nah: 45, innen: 'hallau', text: 'Bergkirche St. Moritz, Hallau: gebaut 1491, die roten Arkaden sind von 1598' },
  { n: 'Burg Hohenklingen', knopf: 'Auf den Turm', m: [17130.3, 2957.2], bei: [17160, 2970], nah: 70, y: 231.6, poly: [[17128.2, 2951.7], [17135.7, 2952.9], [17134.2, 2960.2], [17126.8, 2959.2]], loch: [17128.9, 2957.1, 1.0], yaw: .02, pitch: -.12, hoch: 18, bogen: 13, turm: 'klingen', raum: 1, text: 'Burg Hohenklingen: Unter dir liegt Stein am Rhein, dahinter beginnt der Untersee' },
  { m: [672.6, -109.1], wo: [669.3, -101.6, 49.4], yaw: 2.6, pitch: .04, weiter: 0, ort: 'Kasematte', zur: 1, munot: 1, text: 'Kasematte des Munot: Licht fällt nur durch vier Schächte. Durch den Turm geht es zu Fuss hinauf auf die Zinne' },
  { m: [-1191.4, 2084.6], y: -16.35, poly: [[-1191.5, 2080.6], [-1189.9, 2083.7], [-1189.1, 2088.7], [-1193.2, 2088.9], [-1193.7, 2084.4]], yaw: 2.3, pitch: .05, hoch: 5, weiter: 2, ort: 'Känzeli', text: 'Känzeli: zwei Meter über dem Becken, seitlich vor dem stürzenden Wasser' },
];
// Ferne Gipfel, vom Turm aus sichtbar (Sichtlinien mit DHM25/200m gerechnet)
const FERN = [['Säntis', 54668, 48586], ['Glärnisch', 29138, 76883], ['Tödi', 23153, 98003], ['Titlis', -13202, 102901], ['Eiger, Mönch und Jungfrau', -46661, 126990], ['Feldberg', -47162, -19267, 'beringer'], ['Hohentwiel', 13956, -7836, 'klingen'], ['Hohenstoffeln', 8894, -10996], ['Hohenhewen', 8659, -15630], ['Stein am Rhein', 17230, 3740], ['Insel Werd', 17816, 4243]];
const weich = u => u * u * (3 - 2 * u);
export function baueZuFuss({ cv, $, hint, setFov, ziele, beginn, boden, stoss, nass, auto }) {
  const hoch = $('hoch'), weiter = $('weiter'), rohr = $('rohr'), heim = $('heim'), fuss = $('fuss');
  let L = null, ort = null, t = 0, yaw = 0, pitch = 0, x = 0, z = 0, y = 0, fern = false, R = null, dr = null, dreh = 0, weg = 0, MU = null, muY = null;
  const box = document.createElement('div'); box.id = 'schilder'; box.hidden = true; document.body.append(box);
  const S = [...ziele.map(q => [...q.slice(0, 3), 0]), ...FERN.map(q => [q[0], q[1], q[2], 1, q[3]])].map(([n, x, z, f, nicht]) => { const e = document.createElement('div'); box.append(e); return { n, x, z, e, f, nicht, d: 0, w: 0, sx: 0 }; }); let zu = null;
  let zoom = 13; const glas = document.createElement('div'); glas.id = 'glas'; glas.hidden = true; document.body.append(glas);      // Fernrohr: runder Ausschnitt, stufenlos mit Mausrad oder zwei Fingern
  const setzeFern = v => { fern = v; zoom = 13; glas.hidden = !v; document.body.classList.toggle('fern', v); box.style.opacity = v ? 0 : 1; rohr.textContent = v ? 'Absetzen' : 'Fernrohr'; rohr.setAttribute('aria-pressed', v); };
  const auf = q => { muY = null; if (!L) beginn(); L = q; if (q.innen) { const I = INNEN[q.innen]; R = betrete(q.innen); t = 9; yaw = I.yaw; pitch = I.pitch ?? .06; x = INNEN_X + I.start[0]; z = R.z0 + I.start[1]; y = R.boden(...I.start) + AUGE; } else { if (R) { verlasse(); R = null; } t = 0; yaw = q.yaw; pitch = q.pitch ?? -.06; x = q.m[0] + Math.sin(yaw) * (q.start || 0); z = q.m[1] + Math.cos(yaw) * (q.start || 0); y = q.y ?? boden(x, z, 0) + AUGE; if (q.wo) { [x, z, muY] = q.wo; y = muY + AUGE; t = 9; } } setzeFern(false); document.body.classList.add('schau', 'oben'); fuss.hidden = true; hoch.hidden = true; weiter.hidden = q.weiter == null; if (q.weiter != null) weiter.textContent = (q.weiter === 7 || AUSSICHT[q.weiter].zur ? 'Zur ' : 'Zum ') + AUSSICHT[q.weiter].ort; hint(q.text); };
  const aus = () => { muY = null; const a = auto(); if (Math.abs(a.sp) > 1.5) return hint('Zuerst anhalten, dann aussteigen'); beginn(); const s = Math.sin(a.yaw), c = Math.cos(a.yaw), q = { x: a.x + c * 1.7, z: a.z - s * 1.7 }; stoss(q, .4, a.y); if (nass(q.x, q.z, a.y)) { q.x = a.x - c * 1.7; q.z = a.z + s * 1.7; } L = { frei: 1 }; t = 9; x = q.x; z = q.z; y = boden(x, z, a.y) + AUGE; yaw = a.yaw; pitch = -.05; setzeFern(false); document.body.classList.add('schau', 'oben'); fuss.hidden = true; weiter.hidden = true; ort = null; hint('Zu Fuss: links gehen, rechts umschauen'); };
  const ende = () => { muY = null; setzeFern(false); L = null; if (R) { verlasse(); R = null; } dr = null; dreh = 0; box.hidden = true; fuss.hidden = false; hoch.hidden = true; ort = null; document.body.classList.remove('schau', 'oben'); };
  hoch.onclick = () => ort && auf(ort); fuss.onclick = aus; heim.onclick = ende; weiter.onclick = () => auf(AUSSICHT[L.weiter]); rohr.onclick = () => setzeFern(!fern);
  // Umschauen: Maus überall, Finger rechts; links bleibt der Steuerknüppel zum Gehen
  cv.addEventListener('pointerdown', e => { if (!L || dr || e.pointerType !== 'mouse' && e.clientX < innerWidth * .4) return; e.stopImmediatePropagation(); try { cv.setPointerCapture(e.pointerId); } catch {} dr = { i: e.pointerId, x: e.clientX, y: e.clientY }; if (t < 4) t = 4; }, true);
  cv.addEventListener('pointermove', e => { if (!L || dr?.i !== e.pointerId) return; e.stopImmediatePropagation(); const k = fern ? zoom * .00007 : .0042; yaw += (e.clientX - dr.x) * k; pitch = Math.max(-1.2, Math.min(1.2, pitch + (e.clientY - dr.y) * k)); dr.x = e.clientX; dr.y = e.clientY; }, true);
  for (const n of ['pointerup', 'pointercancel']) cv.addEventListener(n, e => { if (dr?.i === e.pointerId) { dr = null; e.stopImmediatePropagation(); } }, true);
  const zoome = k => { zoom = Math.max(5, Math.min(26, zoom * k)); }; cv.addEventListener('wheel', e => { if (!L || !L.hoch && !fern) return; e.preventDefault(); if (!fern && e.deltaY < 0) return setzeFern(true); if (fern) { if (e.deltaY > 0 && zoom > 25.5) return setzeFern(false); zoome(e.deltaY < 0 ? .88 : 1.14); } }, { passive: false });
  const Z = new Map(); let zd = 0; const zf = () => { const [a, b] = [...Z.values()]; return Math.hypot(a[0] - b[0], a[1] - b[1]); }; cv.addEventListener('pointerdown', e => { if (fern) { Z.set(e.pointerId, [e.clientX, e.clientY]); if (Z.size === 2) zd = zf(); } }, true); addEventListener('pointermove', e => { if (Z.has(e.pointerId)) { Z.set(e.pointerId, [e.clientX, e.clientY]); if (Z.size === 2) { const d = zf(); zoome(zd / Math.max(20, d)); zd = d; } } }, true); for (const n of ['pointerup', 'pointercancel']) addEventListener(n, e => Z.delete(e.pointerId), true);
  addEventListener('keydown', e => { if (e.target.tagName === 'INPUT') return; if (!L) { if (e.code === 'KeyE' && !document.body.classList.contains('intro')) aus(); return; } if (e.key === 'Escape' || e.code === 'KeyE') ende(); if (e.code === 'ArrowLeft') dreh = 1; if (e.code === 'ArrowRight') dreh = -1; });
  addEventListener('keyup', e => { if (e.code === 'ArrowLeft' || e.code === 'ArrowRight') dreh = 0; });
  const drin = (a, b) => { let c = false; const p = L.poly; for (let i = 0, j = p.length - 1; i < p.length; j = i++) if ((p[i][1] > b) !== (p[j][1] > b) && a < (p[j][0] - p[i][0]) * (b - p[i][1]) / (p[j][1] - p[i][1]) + p[i][0]) c = !c; return c && !(L.loch && Math.hypot(a - L.loch[0], b - L.loch[1]) < L.loch[2]); };
  const geh = (nx, nz) => {      // ein Schritt; Mauern, Wasser und Brüstungen halten auf
    if (!R && MU) { const q = MU.schritt(x, z, nx, nz, muY ?? y - AUGE); if (q) { [x, z, muY] = q; return; } if (muY != null) { L = { frei: 1 }; weiter.hidden = true; } muY = null; }
    if (R) { const q = R.geh(nx - INNEN_X, nz - R.z0); x = INNEN_X + q[0]; z = R.z0 + q[1]; return; }
    if (L.wo) return;
    if (L.poly) { const dx = nx - x, dz = nz - z; for (const w of [0, .4, -.4, .8, -.8, 1.2, -1.2, 1.5, -1.5]) { const k = Math.max(.35, Math.cos(w)), a = x + (dx * Math.cos(w) - dz * Math.sin(w)) * k, b = z + (dx * Math.sin(w) + dz * Math.cos(w)) * k; if (drin(a, b)) { x = a; z = b; return; } } return; }
    if (L.frei) { const q = { x: nx, z: nz }; stoss(q, .4, y - AUGE); if (nass(q.x, q.z, y - AUGE) || Math.abs(boden(q.x, q.z, y - AUGE) - y + AUGE) > 1.6) return; x = q.x; z = q.z; return; }
    let ax = nx - L.m[0], az = nz - L.m[1]; const rr = Math.hypot(ax, az); if (rr > L.geh) { ax *= L.geh / rr; az *= L.geh / rr; }
    if (L.kern) { const d = Math.hypot(ax, az) || 1; if (d < L.kern) { ax *= L.kern / d; az *= L.kern / d; } }
    x = L.m[0] + ax; z = L.m[1] + az;
  };
  const schilder = cam => {      // Was sehe ich dort? Höchstens fünf Namen, ohne Überlappung
    box.hidden = !!(L.frei && !zu || R || L.raum || muY != null && MU?.innen(x, z, muY)); if (box.hidden) return; const f = innerHeight / 2 / Math.tan(cam.fov * Math.PI / 360), da = [], sy = Math.max(118, innerHeight / 2 + Math.tan(pitch) * f - 14);
    for (const s of S) { const ex = s.x - x, ez = s.z - z, a = Math.atan2(ex, ez) - yaw; s.d = Math.hypot(ex, ez); s.w = Math.atan2(Math.sin(a), Math.cos(a)); s.sx = innerWidth / 2 - Math.tan(s.w) * f; }
    S.sort((a, b) => Math.abs(a.w) - Math.abs(b.w));
    for (const s of S) { const ok = (L.frei ? s.n === zu : L.turm ? s.nicht !== L.turm : !s.f && !/turm$/.test(s.n.replace('Obertorturm', '').replace('Fronwagturm', ''))) && Math.abs(s.w) < 1.1 && s.d > (L.frei ? 25 : 130) && s.sx > 80 && s.sx < innerWidth - 80 && da.length < 5 && !da.some(q => Math.abs(q.sx - s.sx) < 165); s.e.hidden = !ok; if (!ok) continue; da.push(s); const k = s.d > 950 ? (s.d > 9950 ? Math.round(s.d / 1000) : (s.d / 1000).toFixed(1).replace('.', ',')) + ' km' : Math.round(s.d / 10) * 10 + ' m'; if (s.k !== k) { s.k = k; s.e.replaceChildren(s.n, Object.assign(document.createElement('span'), { textContent: k })); } s.e.style.transform = `translate(${s.sx | 0}px,${sy | 0}px) translate(-50%,-100%)`; }
  };
  return {
    get an() { return !!L; }, get fern() { return fern; }, get innen() { return !!R; }, get turm() { return L?.turm || ''; }, set zu(n) { zu = n; }, get wo() { return L && !R ? { x, z, yaw } : null; }, auf: n => auf(AUSSICHT.find(q => q.n === n || q.ort === n)), aus, ende,
    dreh(a, p = -.06) { yaw = a; pitch = p; t = 9; }, get mu() { return [x, z, muY, y, yaw, !!MU]; }, schritt: (a, b) => geh(x + a, z + b), stelle(a, b, c) { if (c != null) { x = a; z = b; muY = c; y = c + AUGE; t = 9; } else if (R) { x = INNEN_X + a; z = R.z0 + b; y = R.boden(a, b) + AUGE; } else { x = a; z = b; y = boden(x, z, 999) + AUGE; } },
    nah(ax, az) { if (!L) munotTick(ax, az, false); if (L && !L.frei) return; const p = L ? [x, z] : [ax, az], n = AUSSICHT.find(q => q.nah && Math.hypot((q.bei || q.m)[0] - p[0], (q.bei || q.m)[1] - p[1]) < q.nah) || null; if (n !== ort) { ort = n; hoch.hidden = !n; if (n) hoch.textContent = n.knopf; } },
    tick(dt, cam, inp) {
      t += dt; MU = R ? null : munotTick(x, z, true); yaw += dreh * 1.7 * dt; const dx = Math.sin(yaw), dz = Math.cos(yaw), sx = dreh ? 0 : inp.x;
      if (t > 4) { const v = 3.4 * dt, l = Math.max(1, Math.hypot(sx, inp.y)), a = (dx * inp.y - dz * sx) / l, b = (dz * inp.y + dx * sx) / l; if (a || b) { geh(x + a * v, z + b * v); weg += v * Math.hypot(a, b); } }
      let h = muY != null ? muY + AUGE : R ? R.boden(x - INNEN_X, z - R.z0) + AUGE : L.y ?? boden(x, z, y - AUGE) + AUGE; if (L.wo && !MU) h = y;
      y += (h - y) * Math.min(1, dt * 9); const u = weich(Math.min(1, t / 3.6)), au = (1 - u) * L.hoch || 0, cy = y + (L.zinne ? (1 - u) * 14 : -au) + (L.frei || R ? Math.sin(weg * 4.2) * .025 : 0);
      if (t < 3.6 && L.hoch && !R) { const a = yaw + (1 - u) * 3.4, R = (1 - u) * (L.zinne ? 34 : L.bogen || 9); cam.position.set(x + Math.sin(a) * R, Math.max(cy, boden(x + Math.sin(a) * R, z + Math.cos(a) * R, y) + 1.5), z + Math.cos(a) * R); const f = u * u; cam.lookAt(x + dx * 40 * f, y + Math.tan(pitch) * 40 * f, z + dz * 40 * f); setFov(62, 9); box.hidden = true; return; }
      cam.position.set(x, cy, z); cam.lookAt(x + dx * Math.cos(pitch), cy + Math.sin(pitch), z + dz * Math.cos(pitch)); setFov(fern ? zoom : 62, fern ? 5 : 6); schilder(cam);
    },
  };
}
