// Schifffahrt mit der MS Rhy City: Schaffhausen – Büsingen – Diessenhofen – Stein am Rhein und zurück, dazu die Boote am Rheinfall (boote.js).
// Wird erst nach dem Start geholt (main.js: fahrtLaden). Während der Fahrt folgt C (das Auto, unsichtbar) dem Schiff: So laden Kacheln, Karte und Orte ohne eigenen Weg nach.
import { baueSchiffsmodell, D, leiste as scheuer, innenbreite } from './schiff.js';
import { anleger } from './anleger.js';
import { leute } from './leute.js';
import { boote } from './boote.js';
const weich = u => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); }, norm = a => Math.atan2(Math.sin(a), Math.cos(a));
// Linie als dichte Punktfolge alle 2 m
export function bahn(K, P, zu = false) {
  const c = new K.THREE.CatmullRomCurve3(P.map(p => new K.THREE.Vector3(p[0], 0, p[1])), zu, 'centripetal'), X = [], Z = []; let l = null, rest = 0; const n = (P.length - (zu ? 0 : 1)) * 60, v = new K.THREE.Vector3();
  for (let i = 0; i <= n; i++) { c.getPoint(i / n, v); if (!l) { X.push(v.x); Z.push(v.z); l = v.clone(); continue; } let d = Math.hypot(v.x - l.x, v.z - l.z); while (rest + d >= 2) { const t = (2 - rest) / d; l.set(l.x + (v.x - l.x) * t, 0, l.z + (v.z - l.z) * t); X.push(l.x); Z.push(l.z); d = Math.hypot(v.x - l.x, v.z - l.z); rest = 0; } rest += d; l.copy(v); }
  const L = (X.length - 1) * 2, at = s => { if (zu) s = (s % L + L) % L; s = Math.max(0, Math.min(L - .001, s)) / 2; const i = s | 0, t = s - i; return [X[i] + (X[i + 1] - X[i]) * t, Z[i] + (Z[i + 1] - Z[i]) * t]; };
  return { L, at, kurs(s, d = 9) { const a = at(s - d), b = at(s + d); return [b[0] - a[0], b[1] - a[1]]; }, naechst(x, z, a = 0, b = L) { let m = 1e18, q = 0; for (let i = a / 2 | 0; i < Math.min(X.length, b / 2 + 1); i++) { const d = (X[i] - x) ** 2 + (Z[i] - z) ** 2; if (d < m) { m = d; q = i; } } return [q * 2, Math.sqrt(m)]; } };
}
export async function baueFahrt(K) {
  const { THREE, scene, C, car, camera, $, TU, cv } = K, S = await fetch('data/schiff.json?v=1').then(r => r.json()), B = bahn(K, S.linie);
  const wasser = s => { const q = Math.max(0, Math.min(S.wasser.length - 1.001, s / 100)), i = q | 0; return S.wasser[i] + (S.wasser[i + 1] - S.wasser[i]) * (q - i); };
  const H = S.halte.map(h => { const l = Math.hypot(...h.r), r = [h.r[0] / l, h.r[1] / l]; return { ...h, r, s: B.naechst(h.x, h.z)[0], tor: [h.bx + r[0] * D.einstieg, h.bz + r[1] * D.einstieg] }; });
  for (const p of S.punkte) p.s = B.naechst(p.x, p.z)[0];
  // Landseitige Standorte: Ufer beim Einstieg (nach dem Aussteigen) und Umkreis, in dem der Knopf im Auto erscheint
  const LAND = [[788, 63.2, 45], [4685.6, -31, 75], [8827, 478, 55], [17029.5, 3727, 60]];
  const M = baueSchiffsmodell(K), g = M.g; scene.add(g); const passagiere = leute(K, g, D); K.alteSchiffe(false);
  const A = anleger(K), welle = K.LEICHT ? null : heckwelle(K); if (welle) scene.add(welle.m);
  // ---- Bedienung: ein Streifen mit vier Knöpfen, ein Satz Text ----
  const css = document.createElement('style'); css.textContent = `#bord{display:none;position:fixed;z-index:3;right:max(14px,env(safe-area-inset-right));top:max(14px,env(safe-area-inset-top));gap:8px;flex-wrap:wrap;justify-content:flex-end;max-width:calc(100vw - 28px)}.bord #bord{display:flex}.bord #turm,.bord #hoch,.bord #tm,.bord #hud,.bord #schau,.bord #place{display:none!important}#bord [hidden]{display:none}#bord button[aria-pressed=true]{background:#ff3d8b;color:#1b1024}#bordtext{position:fixed;z-index:2;left:max(18px,env(safe-area-inset-left));bottom:max(22px,env(safe-area-inset-bottom));max-width:min(430px,calc(100vw - 36px));font:500 15px/1.4 system-ui,sans-serif;text-shadow:0 1px 3px #000d,0 0 12px #000a;opacity:0;transition:opacity .6s;pointer-events:none;text-wrap:pretty}#bordtext.an{opacity:1}#bordtext.rechts{left:auto;right:max(18px,env(safe-area-inset-right));text-align:right}#bordtext.voraus{left:0;right:0;margin:auto;text-align:center}#bordtext b{display:block;font-size:17px}#blende{position:fixed;inset:0;z-index:5;background:#140c1a;opacity:0;pointer-events:none;display:grid;place-items:center;font:600 18px system-ui,sans-serif}@media(max-width:480px){#bord button{padding:0 13px;font-size:14px}}`; document.head.append(css);
  const el = (t, id, eltern = document.body) => { const e = document.createElement(t); if (id) e.id = id; eltern.append(e); return e; }, leiste = el('div', 'bord'), text = el('div', 'bordtext'), blende = el('div', 'blende'), knopf = (t, f) => { const b = el('button', '', leiste); b.textContent = t; b.onclick = f; return b; }; text.setAttribute('role', 'status');
  const ANSICHT = ['Sonnendeck', 'Vordeck', 'Von aussen'], platz = n => { F.ort = n; F.aussen = n === 2; if (n < 2) [F.u, F.w] = n ? [20.2, 1.9] : [-14.7, 3.5]; F.dreh = n === 0 ? -.22 : 0; F.neig = -.05; kSicht.textContent = F.was === kurs ? ANSICHT[(n + 1) % 3] : n ? 'An Bord' : 'Von aussen'; },
    kSicht = knopf('', () => platz(F.was === kurs ? (F.ort + 1) % 3 : F.ort ? 0 : 2)), kSchnell = knopf('Schneller', () => { F.schnell = !F.schnell; kSchnell.setAttribute('aria-pressed', F.schnell); }), kWeiter = knopf('Weiter', () => F.was.weiter()), kAus = knopf('Aussteigen', () => F.was.aus()); kSchnell.setAttribute('aria-pressed', 'false');
  const satz = (n, t, seite = 'voraus', dauer = 8) => { text.className = 'an ' + seite; text.replaceChildren(...(n ? [Object.assign(el('b'), { textContent: (seite === 'links' ? '‹ ' : '') + n + (seite === 'rechts' ? ' ›' : '') })] : []), t); F.textT = dauer; };
  // Blende: erst dunkel, dann tun(), warten bis bereit() oder höchstens max Sekunden, dann hell
  let bl = null; const blenden = (t, tun, bereit = () => true, max = 7) => { if (bl) return; bl = { t: 0, tun, bereit, max, auf: 0 }; blende.textContent = t; }, blendTick = dt => { if (!bl) return; bl.t += dt; if (bl.tun) { blende.style.opacity = Math.min(1, bl.t / .4); if (bl.t >= .45) { bl.tun(); bl.tun = null; bl.t = 0; } } else if (!bl.auf) { if (bl.t > .6 && bl.bereit() || bl.t > bl.max) { bl.auf = 1; bl.t = 0; } } else { blende.style.opacity = Math.max(0, 1 - bl.t / .6); if (bl.t > .6) { blende.style.opacity = 0; bl = null; } } };
  // F: laufende Mitfahrt, was: wer gerade fährt (Kursschiff oder Boot am Rheinfall)
  const F = { an: false, was: null, u: 0, w: 0, dreh: 0, neig: -.05, aussen: false, schnell: false, textT: 0 };
  // Schiff: Lage auf der Linie. seite 0 = Fahrlinie, 1 = am Steg; dir 1 = rheinaufwärts
  const Z = { s: H[0].s, v: 0, dir: 1, seite: 1, h: 0, phase: 'liegt', t: 0, dreh: 0 };
  const lage = { x: 0, y: 0, z: 0, yaw: 0, roll: 0, nick: 0 };
  const stelle = (dt, uhr) => {
    const p = B.at(Z.s), k = B.kurs(Z.s, 14), h = H[Z.h], a = Z.seite, e = weich(a); let hx = k[0] * Z.dir, hz = k[1] * Z.dir; let x = p[0], z = p[1], w = Math.atan2(hx, hz);
    if (a > 0) { const q = Z.dir < 0 ? 2 * D.einstieg : 0, bx = h.bx + h.r[0] * q, bz = h.bz + h.r[1] * q, z1 = Math.atan2(h.r[0] * Z.dir, h.r[1] * Z.dir); x += (bx - x) * e; z += (bz - z) * e; w += norm(z1 - w) * e; }
    w += Z.dreh; lage.x = x; lage.z = z; lage.y = wasser(Z.s) + (K.ruhe() ? 0 : Math.sin(uhr * .9) * .02); const kr = dt > 0 ? norm(w - lage.yaw) / Math.max(dt, .001) : 0; lage.yaw = w; lage.roll += ((K.ruhe() ? 0 : Math.sin(uhr * .7) * .004 + Math.max(-.02, Math.min(.02, kr * .18 * Math.min(1, Z.v / 10)))) - lage.roll) * Math.min(1, dt * 1.5);
    g.position.set(lage.x, lage.y, lage.z); g.rotation.set(lage.roll, lage.yaw - Math.PI / 2, 0, 'YXZ');
    const br = Math.abs(Z.s - BR), sen = weich((150 - br) / 70); if (Math.abs(sen - M.ab) > .001) M.senke(sen);
  };
  const BR = S.punkte.find(p => p.voraus && /Holz/.test(p.n)).s;
  const ruhig = s => { let r = 0; for (const [a, b] of S.ruhig) r = Math.max(r, Math.min(weich((s - a + 260) / 260), weich((b + 260 - s) / 260))); return r; };
  const VMAX = 41, VRUHIG = 19, BESCHL = 1, BREMS = .7;
  // ---- Kurs: Fahrt von Halt zu Halt ----
  const naechster = () => Z.phase === 'fahrt' ? Z.ziel : Z.h + Z.dir, bereit = () => K.fertig(C.x, C.z), gemeldet = new Set();
  const knoepfe = () => { const am = Z.phase === 'halt' || Z.phase === 'liegt', n = H[am ? Z.h + Z.dir : Z.ziel ?? Z.h + Z.dir]; kWeiter.hidden = !n || Z.phase === 'an' || Z.phase === 'ab' && false; if (n) kWeiter.textContent = am ? 'Weiterfahren' : 'Weiter bis ' + n.n; kAus.textContent = 'Aussteigen'; kSchnell.hidden = false; };
  const kurs = {
    auge: () => [F.u, F.u > 0 ? scheuer(F.u) + 1.75 - .1 * M.ab : D.deck + 1.6 - .66 * M.ab, F.w], lage, boden: 0,
    weiter() { if (Z.phase === 'halt' || Z.phase === 'liegt') { if (H[Z.h + Z.dir]) ablegen(); return; } if (Z.phase !== 'fahrt') return; const z = Z.ziel; blenden('Weiter nach ' + H[z].n, () => { Z.s = H[z].s - Z.dir * 330; Z.v = 11; folge(); for (const p of S.punkte) if ((p.s - Z.s) * Z.dir < 0) gemeldet.add(p); }, bereit); },
    aus() { const z = Z.phase === 'halt' || Z.phase === 'liegt' || Z.phase === 'an' ? Z.h : Z.phase === 'ab' && Z.seite > .5 ? Z.h : Z.ziel ?? Z.h + Z.dir; blenden(H[z].n, () => { Z.h = z; Z.s = H[z].s; Z.v = 0; Z.seite = 1; Z.phase = 'liegt'; Z.t = 0; Z.dir = z === H.length - 1 ? -1 : Z.dir; if (z === 0) Z.dir = 1; anLand(z); }, () => K.fertig(LAND[z][0], LAND[z][1])); },
    tick(dt) { if (Z.phase === 'halt' && (Z.t += dt) > 15 && H[Z.h + Z.dir]) ablegen(); fahre(dt, F.schnell ? 1.7 : 1); if (Z.phase === 'fahrt') hinweise(); knoepfe(); }
  };
  const ablegen = () => { Z.phase = 'ab'; Z.t = 0; Z.ziel = Z.h + Z.dir; if (F.an && F.was === kurs) satz('', 'Nächster Halt: ' + H[Z.ziel].n, 'voraus', 5); };
  const fahre = (dt, f) => {
    if (Z.phase === 'ab') { Z.seite = Math.max(0, Z.seite - dt / 5.5); Z.v = Math.min(3, Z.v + dt * .5); if (Z.seite < .45) Z.s += Z.dir * Z.v * dt; if (Z.seite <= 0) Z.phase = 'fahrt'; }
    else if (Z.phase === 'fahrt') { const z = H[Z.ziel], rest = Math.max(0, (z.s - Z.s) * Z.dir); let v = (VMAX + (VRUHIG - VMAX) * ruhig(Z.s)) * f; const q = B.at(Z.s + Z.dir * 420), da = K.bekannt(q[0], q[1]) && !K.fertig(q[0], q[1]); if (da && F.an) v = Math.min(v, 13); if (F.an && K.bekannt(lage.x, lage.z) && !K.fertig(lage.x, lage.z)) v = Math.min(v, 6);
      v = Math.min(v, Math.sqrt(2 * BREMS * f * rest) + .35); Z.v += Math.max(-1.6 * f * dt, Math.min(BESCHL * f * dt, v - Z.v)); Z.s += Z.dir * Z.v * dt; if (rest < 1) { Z.phase = 'an'; Z.h = Z.ziel; Z.s = z.s; Z.v = 0; Z.t = 0; } }
    else if (Z.phase === 'an') { Z.seite = Math.min(1, Z.seite + dt / 6); if (Z.seite >= 1) { Z.phase = 'halt'; Z.t = 0; const ende = !H[Z.h + Z.dir]; if (F.an && F.was === kurs) satz(H[Z.h].n, ende ? 'Endstation. Dein Auto steht bereit.' : 'Aussteigen oder sitzen bleiben: Bald geht es weiter.', 'voraus', 9); } }
  };
  const hinweise = () => { for (const p of S.punkte) { if (gemeldet.has(p)) continue; const d = (p.s - Z.s) * Z.dir; if (d < -40) { gemeldet.add(p); continue; } if (d > Math.max(120, Z.v * 8.5) || F.textT > 1.2) continue; gemeldet.add(p); const s = Math.sin(lage.yaw), c = Math.cos(lage.yaw), q = B.at(p.s), k = B.kurs(p.s), l = Math.hypot(...k), r = ((p.x - q[0]) * -k[1] + (p.z - q[1]) * k[0]) / l * Z.dir; satz(p.n, p.t, p.voraus && Z.dir > 0 || p.voraus && Math.abs(r) < 30 ? 'voraus' : r > 0 ? 'rechts' : 'links', 8.5); break; } };
  // ---- Ein- und Aussteigen ----
  const folge = () => { stelle(0, 0); C.x = C.ox = lage.x; C.z = C.oz = lage.z; C.y = lage.y + 1; C.yaw = lage.yaw; };
  const anBord = (was, vor) => { K.beginn(); if (TU.an) TU.ende(); F.an = true; F.was = was; F.schnell = false; F.textT = 0; platz(0); kSchnell.setAttribute('aria-pressed', 'false'); car.visible = false; C.vx = C.vz = C.vy = C.sp = 0; document.body.classList.add('schau', 'bord'); $('fuss').hidden = true; vor(); };
  const vonBord = () => { F.an = false; F.was = null; text.className = ''; car.visible = true; C.vx = C.vz = C.sp = 0; document.body.classList.remove('schau', 'bord'); $('fuss').hidden = false; };
  // Auto auf die nächste Strasse beim Anleger stellen, der Spieler steht daneben am Ufer
  const parke = (x, z) => { const h = K.netz()?.nah(x, z, 6, true) || K.netz()?.nah(x, z, 12); C.vx = C.vz = C.vy = C.sp = 0; if (h) { const o = Math.min(2.4, h.e.w / 4); C.x = h.x - h.dz * o; C.z = h.z + h.dx * o; C.yaw = Math.atan2(h.dx, h.dz); } else { C.x = x; C.z = z; } C.ox = C.x; C.oz = C.z; C.y = K.groundAt(C.x, C.z, K.hAt(C.x, C.z) + 3) + .1; };
  const anLand = z => { const [x, y, ] = LAND[z]; vonBord(); parke(x, y); TU.aus(); TU.stelle(x, y); TU.dreh(Math.atan2(C.x - x, C.z - y)); K.hint('Dein Auto steht bereit'); };
  const einsteigen = h => blenden('MS Rhy City', () => { Object.assign(Z, { h, s: H[h].s, v: 0, seite: 1, phase: 'halt', t: 9, dreh: 0, dir: h === H.length - 1 ? -1 : h === 0 ? 1 : Z.h === h ? Z.dir : 1 }); gemeldet.clear(); anBord(kurs, () => {  folge(); satz('MS Rhy City', 'Nächster Halt: ' + H[h + Z.dir].n + '. Ziehen zum Umschauen, mit dem Steuerknüppel gehst du übers Deck.', 'voraus', 8); }); });
  const RF = boote({ K, F, bahn, blenden, satz, anBord, vonBord, parke, leiste, knopf: { kWeiter, kAus, kSchnell } });
  // Wo stehe ich? Liefert, was der Knopf anbietet
  let nahe = null, naheT = 0; const suche = () => { if (!K.frei) return;      // Mitfahrt erst nach geprüfter Fahrt für alle offen, bis dahin mit ?schiff
    const w = TU.wo, x = w ? w.x : C.x, z = w ? w.z : C.z; for (let i = 0; i < H.length; i++) { const [a, b, r] = LAND[i]; if (Math.min(Math.hypot(a - x, b - z), Math.hypot(H[i].tor[0] - x, H[i].tor[1] - z)) < (w ? 26 : r)) return { name: 'Aufs Schiff', los: () => einsteigen(i) }; } return RF.suche(x, z, !!w); };
  const zeigeKnopf = () => { const n = F.an || K.titel() || TU.innen ? null : suche(), f = $('fuss'), h = $('heim'); if (n?.name !== nahe?.name || n && nahe && n.los !== nahe.los) { nahe = n; } f.textContent = nahe ? nahe.name : 'Aussteigen'; h.textContent = nahe && TU.wo ? nahe.name : 'Zum Auto'; };
  const los = e => { if (F.an || bl || K.titel() || !nahe || TU.innen) return false; if (!TU.an && Math.abs(C.sp) > 1.5) { K.hint('Zuerst anhalten, dann einsteigen'); e.stopImmediatePropagation(); return true; } e.stopImmediatePropagation(); e.preventDefault(); nahe.los(); return true; };
  document.addEventListener('click', e => { const t = e.target.closest?.('button'); if (t && (t.id === 'fuss' || t.id === 'heim')) los(e); }, true);
  addEventListener('keydown', e => { if (e.target.tagName === 'INPUT') return; if (!F.an) { if (e.code === 'KeyE' && !e.repeat) los(e); return; } if (e.code === 'KeyE' || e.key === 'Escape') { if (!e.repeat) F.was.aus(); } else if (e.code === 'KeyC') { if (!e.repeat) kSicht.click(); } else if (!/^Key[RTHJ]$/.test(e.code)) return; e.stopImmediatePropagation(); }, true);
  // Umschauen: Maus überall, Finger rechts; links bleibt der Steuerknüppel zum Gehen an Deck
  let dr = null; cv.addEventListener('pointerdown', e => { if (!F.an || dr || e.pointerType !== 'mouse' && e.clientX < innerWidth * .4 && !F.aussen && F.was.geh !== false) return; e.stopImmediatePropagation(); try { cv.setPointerCapture(e.pointerId); } catch { } dr = { i: e.pointerId, x: e.clientX, y: e.clientY }; }, true);
  cv.addEventListener('pointermove', e => { if (dr?.i !== e.pointerId) return; e.stopImmediatePropagation(); F.dreh += (e.clientX - dr.x) * .0042; F.neig = Math.max(-1.1, Math.min(1.1, F.neig + (e.clientY - dr.y) * .0042)); dr.x = e.clientX; dr.y = e.clientY; }, true);
  for (const n of ['pointerup', 'pointercancel']) cv.addEventListener(n, e => { if (dr?.i === e.pointerId) { dr = null; e.stopImmediatePropagation(); } }, true);
  // An Deck gehen: Geländer, Bankreihen und Treppe halten auf
  const frei = (u, w) => { if (F.u > 0) return u > 8.6 && u < 22 && Math.abs(w) < innenbreite(u) - .6 && !(u > 9.6 && u < 19.3 && Math.abs(w) > .75 && Math.abs(w) < 2.95) && !(u > 21.4 && Math.abs(w) < .35); if (u > D.vorn - .1 || u < D.hinten + .5 || Math.abs(w) > 3.72) return false; if (u > D.bank[0] && u < D.bank[1] && Math.abs(w) > .8 && Math.abs(w) < 3.3) return false; return true; };
  const gehe = (dt, inp) => { if (F.was !== kurs || F.aussen) return; const l = Math.max(1, Math.hypot(inp.x, inp.y)), s = Math.sin(F.dreh), c = Math.cos(F.dreh), v = 1.9 * dt / l, du = (c * inp.y + s * inp.x) * v, dw = (-s * inp.y + c * inp.x) * v; if (frei(F.u + du, F.w + dw)) { F.u += du; F.w += dw; } else if (frei(F.u + du, F.w)) F.u += du; else if (frei(F.u, F.w + dw)) F.w += dw; };
  // ---- Leerlauf: Das Schiff liegt in Schaffhausen, fährt ab und zu bis unterhalb Büsingen, dreht und kommt zurück ----
  const runde = dt => {      // Phasen: liegt, ab, hin, drehen1, rück, drehen2, treiben, an
    const S1 = 1480, S2 = 150, w = TU.wo || C, nah = Math.hypot(w.x - LAND[0][0], w.z - LAND[0][1]) < 130; Z.t += dt;
    const zu = (ziel, vm) => { const r = Math.abs(ziel - Z.s), v = Math.min(vm, Math.sqrt(2 * .12 * r) + .15); Z.v += Math.max(-.6 * dt, Math.min(.35 * dt, v - Z.v)); Z.s += Math.sign(ziel - Z.s) * Math.min(r, Z.v * dt); return r < .4; };
    if (Z.phase === 'liegt' || Z.phase === 'halt') { Z.phase = 'liegt'; if (nah) Z.t = Math.min(Z.t, 45); if (Z.t > 75) { Z.phase = 'rab'; Z.t = 0; Z.dir = 1; Z.v = 0; } }
    else if (Z.phase === 'rab') { Z.seite = Math.max(0, Z.seite - dt / 12); if (!Z.seite) Z.phase = 'hin'; }
    else if (Z.phase === 'hin') { if (zu(S1, 5.5)) { Z.phase = 'dreh1'; Z.t = 0; Z.v = 0; } }
    else if (Z.phase === 'dreh1') { Z.dreh = Math.PI * weich(Z.t / 45); if (Z.t > 45) { Z.dreh = 0; Z.dir = -1; Z.phase = 'rueck'; } }
    else if (Z.phase === 'rueck') { if (zu(S2, 5.5)) { Z.phase = 'dreh2'; Z.t = 0; Z.v = 0; } }
    else if (Z.phase === 'dreh2') { Z.dreh = Math.PI * weich(Z.t / 45); if (Z.t > 45) { Z.dreh = 0; Z.dir = 1; Z.phase = 'treib'; } }
    else if (Z.phase === 'treib') { if (zu(H[0].s, 1.6)) { Z.phase = 'ran'; Z.h = 0; Z.v = 0; } }
    else if (Z.phase === 'ran') { Z.seite = Math.min(1, Z.seite + dt / 12); if (Z.seite >= 1) { Z.phase = 'liegt'; Z.t = 0; } }
  };
  // Steht der Spieler bei einem anderen Halt, liegt das Schiff dort schon bereit (Wechsel nur, wenn es niemand sieht)
  let ortT = 0; const bereitstellen = dt => { if ((ortT -= dt) > 0) return; ortT = 1; const w = TU.wo || C; let b = 0, bd = 1e9; H.forEach((h, i) => { const d = Math.hypot(h.bx - w.x, h.bz - w.z); if (d < bd) { bd = d; b = i; } }); for (const a of A) if (!a.da && Math.hypot(a.x - w.x, a.z - w.z) < 1500 && K.fertig(a.x, a.z)) { a.da = 1; a.bau(); break; }
    if (bd > 1400 || b === Z.h && Z.phase === 'liegt' || Math.hypot(lage.x - w.x, lage.z - w.z) < 900 && b) return; if (b === 0 && !['liegt', 'halt'].includes(Z.phase)) return; if (bd < 420) return; if (b !== Z.h) Object.assign(Z, { h: b, s: H[b].s, v: 0, seite: 1, phase: 'liegt', t: 0, dreh: 0, dir: b === H.length - 1 ? -1 : 1 }); };
  const v0 = new THREE.Vector3(), v1 = new THREE.Vector3(), eul = new THREE.Euler(); let uhr = 0;
  const api = {
    get an() { return F.an; }, K, F, Z, H, B, M, A, RF, LAND, lage, S, einsteigen, get nahe() { return nahe; }, blendet: () => !!bl, hell() { bl = null; blende.style.opacity = 0; },
    setze(s, dir = 1) { const i = dir > 0 ? H.findIndex(h => h.s > s + 5) : H.findLastIndex(h => h.s < s - 5); if (!F.an) anBord(kurs, () => {  }); Object.assign(Z, { s, dir, ziel: i, h: i - dir, phase: 'fahrt', seite: 0, v: 14, dreh: 0 }); folge(); },      // Prüfbilder: an Bord bei Meter s
    tick(dt, t, inp) {
      uhr = t; blendTick(dt); if (F.textT > 0 && (F.textT -= dt) <= 0) text.classList.remove('an');
      if (F.an) { F.was.tick(dt); if (F.an) gehe(dt, inp); } if (!(F.an && F.was === kurs)) { if (Z.h === 0 || !['liegt', 'halt'].includes(Z.phase)) runde(dt); bereitstellen(dt); } stelle(dt, t); RF.tick(dt, t);
      if (F.an) { const L = F.was.lage, vx = dt > 0 ? (L.x - C.x) / dt : 0, vz = dt > 0 ? (L.z - C.z) / dt : 0; C.x = C.ox = L.x; C.z = C.oz = L.z; C.y = L.y + 1; C.yaw = L.yaw; const q = Math.hypot(vx, vz) > 70 ? 0 : 1; C.vx = vx * q; C.vz = vz * q; C.sp = 0; car.visible = false; }
      const d = Math.hypot(lage.x - camera.position.x, lage.z - camera.position.z); g.visible = d < 2600; passagiere.zeige(d < (K.LEICHT ? 160 : 420) && !(F.an && F.was !== kurs)); welle?.tick(dt, lage, Z, d);
      if ((naheT -= dt) < 0) { naheT = .3; zeigeKnopf(); }
    },
    kamera(dt) {
      const L = F.was.lage; eul.set(L.roll, L.yaw - Math.PI / 2, 0, 'YXZ');
      if (F.aussen) { const r = F.was === kurs ? 46 : 15, a = L.yaw + Math.PI - .55 + F.dreh, n = Math.max(-.02, Math.min(.9, .2 - F.neig)), x = L.x + Math.sin(a) * r * Math.cos(n), z = L.z + Math.cos(a) * r * Math.cos(n); v0.set(x, Math.max(L.y + 2 + Math.sin(n) * r, K.groundAt(x, z, L.y + 4) + 1.8), z); camera.position.copy(v0); camera.lookAt(L.x, L.y + (F.was === kurs ? 3.2 : 1.4), L.z); K.setFov(camera.aspect < 1 ? 66 : 50, dt); return; }
      const e = F.was.auge(); v0.set(...e).applyEuler(eul); camera.position.set(L.x + v0.x, L.y + v0.y, L.z + v0.z); const a = L.yaw + F.dreh, c = Math.cos(F.neig); camera.lookAt(camera.position.x + Math.sin(a) * c, camera.position.y + Math.sin(F.neig), camera.position.z + Math.cos(a) * c); K.setFov(camera.aspect < 1 ? 72 : 60, dt);
    }
  };
  stelle(0, 0); return api;
}
// Heckwelle: V am Bug und Schaumbahn hinter dem Schiff, ein durchsichtiges Netz knapp über dem Wasser
function heckwelle(K) {
  const { THREE, tsl } = K, { attribute, uniform, positionWorld, float, vec2, vec3, smoothstep, mix, uTime } = tsl, p = [], a = [], ix = [], N = 26; let n = 0; const streif = (P, W, S) => { const o = n; P.forEach(([x, z], i) => { const w = W(i / (P.length - 1)); for (const s of [-1, 1]) { p.push(x, 0, z + s * w); a.push(s, i / (P.length - 1), S); n++; } if (i) { const k = o + i * 2; ix.push(k - 2, k - 1, k, k, k - 1, k + 1); } }); };
  streif(Array.from({ length: N }, (_, i) => [-23 - i / (N - 1) * 95, 0]), t => 3 + t * 5, 0); for (const s of [-1, 1]) streif(Array.from({ length: N }, (_, i) => { const t = i / (N - 1); return [19.8 - t * 95, s * (.7 + Math.min(t * 95, 18) * .22 + Math.max(0, t * 95 - 18) * .3)]; }), t => .5 + t * 2.2, 1);
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); geo.setAttribute('normal', new THREE.Float32BufferAttribute(p.map((_, i) => i % 3 === 1 ? 1 : 0), 3)); geo.setAttribute('wl', new THREE.Float32BufferAttribute(a, 3)); geo.setIndex(ix);
  const kraft = uniform(0), m = new THREE.MeshBasicNodeMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide }), w = attribute('wl', 'vec3'), q = positionWorld.xz, r = K.noise(q.mul(.9).add(vec2(uTime.mul(.35), 0))).mul(.55).add(K.noise(q.mul(2.7).sub(vec2(0, uTime.mul(.6)))).mul(.45)), rand = smoothstep(1, .25, w.x.abs()), lang = mix(smoothstep(1, .05, w.y), smoothstep(1, .0, w.y).mul(smoothstep(0, .06, w.y)), w.z);
  m.colorNode = mix(vec3(.30, .42, .40), vec3(.80, .85, .86), smoothstep(.42, .72, r)).mul(K.tag()); m.opacityNode = smoothstep(mix(float(.35), .5, w.z), .82, r).mul(rand).mul(lang).mul(kraft).mul(mix(float(.85), .55, w.z)); m.mrtNode = K.DURCH; const me = new THREE.Mesh(geo, m); me.renderOrder = 3; me.frustumCulled = false; me.userData.nie = 1;
  return { m: me, tick(dt, L, Z, d) { const v = Math.min(1, Z.v / 12); me.visible = d < 900 && v > .04; kraft.value = v; me.position.set(L.x, L.y + .06, L.z); me.rotation.set(0, L.yaw - Math.PI / 2, 0); } };
}
