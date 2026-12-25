// Prüft jedes anwählbare Ziel ohne Browser: node tools/bau/ziele_pruefen.mjs [--alle] [--json datei]
// Gleiches Netz wie im Spiel (nav.js, zonen.js, Daten); Start ist die Rheinbrücke. Ende 1 = es gibt Fehler.
// Netz: 2-m-Wege sind schon in nav.js ausgeschlossen; ty2 = Altstadtgasse (langsam, fahrbar), ty1 = unter 4,6 m breit
// Lage und Schreibweise: Vergleich mit tools/bau/ziele_soll.json (OpenStreetMap und swisstopo, von Hand gesichtet; neu holen: ziele_soll.py)
import { readFileSync, writeFileSync } from 'node:fs';
import { baueNetz, linie } from '../../nav.js';
import { baueZonen } from '../../zonen.js';
import { SEHENSWERT, TOP, anfahrt, kartenorte } from '../../ziele.js';
const W = new URL('../../', import.meta.url), txt = f => readFileSync(new URL(f, W), 'utf8'), js = f => JSON.parse(txt(f)), E0 = 2689500, N0 = 1283500, START = [747, 165, -2.356], NAH = 40;
const main = txt('main.js'), aus = (t, re, was) => { const m = t.match(re); if (!m) throw new Error(was + ' nicht gefunden: Suchmuster anpassen'); return Function('return ' + m[1])(); };
const PL = [...aus(main, /const PL = (\[\[.*?\]\]);/, 'Kartenorte in main.js'), ...aus(main, /orte: \[\.\.\.PL, (\[.*?\])\]/, 'Zusatzort in main.js') && [aus(main, /orte: \[\.\.\.PL, (\[.*?\])\]/, 'Zusatzort')]], TUERME = Object.values(aus(txt('randen.js'), /export const TUERME = (\{[\s\S]*?\n\});/, 'Türme in randen.js'));
const world = js('data/world.json'), limiten = js('data/limiten.json'), { route } = js('strecke.json'), ZO = baueZonen(js('data/zonen.json')), A = js('data/roads_a.json'), B = { ...A, ...js('data/roads_b.json') };
const netz = roads => baueNetz({ verbot: (x, z) => ZO.drin(x, z, 3.5), roads, limiten, route, bridges: world.bridges, E0, N0, tiles: Object.keys(roads).filter(k => k.length === 9) }), kachel = (x, z) => Math.floor((x + E0) / 1000) + '_' + Math.floor((N0 - z) / 1000);
const NA = netz(A), NB = netz(B), soll = js('tools/bau/ziele_soll.json');

const Z = new Map(), nimm = (q, n, x, z) => { const k = n + '|' + Math.round(x) + '|' + Math.round(z), o = Z.get(k); o ? o.q.add(q) : Z.set(k, { n, x, z, q: new Set([q]) }); };
for (const [g, l] of SEHENSWERT) for (const z of l) nimm('Liste', ...z); const da = (x, z) => !!B[kachel(x, z)], KO = kartenorte(PL, da); for (const z of KO) nimm('Karte', ...z); for (const t of TUERME) nimm('Turm', t.n, t.x, t.z);
for (const [id, t] of Object.entries(js('data/tank.json'))) t.s.forEach((s, i) => { if (s.zapf) nimm('Tankstelle', `Tankstelle ${id}/${i}`, s.m[0] / 10, s.m[1] / 10); });

const fehler = [], hinweis = [], zeilen = [], namen = new Map(); for (const o of kartenorte(PL, () => true)) if (!da(o[1], o[2])) hinweis.push(`${o[0]} (${o[1]}, ${o[2]}): liegt ausserhalb der Karte und wird nicht angezeigt`);
for (const o of PL) { const k = kartenorte([o], () => true)[0], d = Math.hypot(k[1] - o[1], k[2] - o[2]); if (d > 20) hinweis.push(`main.js PL ${o[0]} (${o[1]}, ${o[2]}): ${d.toFixed(0)} m neben der Lage der Karte (${k[1]}, ${k[2]})`); }
for (const g of TOP) for (const n of g[1]) if (!SEHENSWERT.some(q => q[1].some(z => z[0] === n))) fehler.push(`${n}: steht in TOP, fehlt in SEHENSWERT (Auswahl liefe ins Leere)`);
for (const z of Z.values()) {
  const w0 = Z.size && namen.get(z.n); if (w0 && Math.hypot(w0.x - z.x, w0.z - z.z) > 1.5) fehler.push(`${z.n}: zwei Lagen, (${w0.x}, ${w0.z}) ${[...w0.q]} und (${z.x}, ${z.z}) ${[...z.q]}`); namen.set(z.n, z);
  const p = `${z.n} (${z.x}, ${z.z})`; if (!B[kachel(z.x, z.z)]) { fehler.push(`${p}: ausserhalb der Karte`); continue; }
  const an = z.q.has('Tankstelle') || z.q.has('Turm') ? z : anfahrt(z), wie = (N, name) => { const w = N.weg(START[0], START[1], an.x, an.z, START[2]); if (!w) return { f: 'keine Route ' + name }; const e = w.p.at(-1), k = w.ziel.e, l = linie(w.p); let sprung = 0, fv = 0; for (let i = 1; i < w.p.length; i++) { const d = Math.hypot(w.p[i][0] - w.p[i - 1][0], w.p[i][1] - w.p[i - 1][1]); if (w.p[i][2]?.fv) fv += d; if (!isFinite(d)) sprung = 1; } return { d: Math.hypot(e[0] - z.x, e[1] - z.z), L: l.L, x: e[0], z: e[1], k, fv, luft: Math.hypot(z.x - START[0], z.z - START[1]), krumm: sprung || !isFinite(l.L) }; };
  const r = wie(NB, 'mit Region'), a = A[kachel(z.x, z.z)] ? wie(NA, 'vor dem Nachladen der Region') : null; if (r.f) { fehler.push(`${p}: ${r.f}`); continue; }
  const s = soll[z.n], turm = z.q.has('Turm'), zugang = s?.zugang;
  if (r.krumm) fehler.push(`${p}: Route enthält ungültige Punkte`);
  if (r.d > NAH && !turm) (zugang ? hinweis : fehler).push(`${p}: Route endet ${r.d.toFixed(0)} m entfernt bei (${r.x.toFixed(0)}, ${r.z.toFixed(0)}), ${r.k.n || 'ohne Namen'}${zugang ? '; zulässig: ' + zugang : ''}`);
  if (an !== z && Math.hypot(r.x - an.x, r.z - an.z) > NAH) fehler.push(`${p}: Parkplatz (${an.x}, ${an.z}) hat keine Strasse im Netz, die nächste endet ${Math.hypot(r.x - an.x, r.z - an.z).toFixed(0)} m davor bei (${r.x.toFixed(0)}, ${r.z.toFixed(0)})`);
  if (r.k.w < 3) fehler.push(`${p}: Ende auf einem Weg von nur ${r.k.w} m Breite (${r.k.n}) bei (${r.x.toFixed(0)}, ${r.z.toFixed(0)})`);
  if (r.L > 2.2 * r.luft + 900) hinweis.push(`${p}: Umweg, ${(r.L / 1000).toFixed(1)} km bei ${(r.luft / 1000).toFixed(1)} km Luftlinie`);
  if (a && (a.f || a.d > r.d + 15)) hinweis.push(`${p}: ${a.f || `vor dem Nachladen der Region endet die Route ${a.d.toFixed(0)} m entfernt`}`);
  let ds = null; if (s) { ds = Math.hypot(s.x - z.x, s.z - z.z); if (ds > (s.tol ?? 40)) fehler.push(`${p}: liegt ${ds.toFixed(0)} m neben ${s.quelle} (${s.x}, ${s.z})`); } else if (!z.q.has('Tankstelle')) fehler.push(`${p}: kein Vergleichswert in ziele_soll.json`);
  zeilen.push({ n: z.n, x: z.x, z: z.z, q: [...z.q].join('+'), rest: +r.d.toFixed(1), ex: +r.x.toFixed(1), ez: +r.z.toFixed(1), strasse: r.k.n, breite: r.k.w, ty: r.k.ty, fv: Math.round(r.fv), km: +(r.L / 1000).toFixed(2), lage: ds === null ? null : Math.round(ds) });
}
const arg = process.argv, i = arg.indexOf('--json'); if (i > 0) writeFileSync(arg[i + 1], JSON.stringify(zeilen));
if (arg.includes('--alle')) for (const r of zeilen.sort((a, b) => b.rest - a.rest)) console.log(`${String(r.rest).padStart(6)} m  ${r.km.toFixed(2).padStart(6)} km  ${r.n} [${r.q}] (${r.x}, ${r.z}) -> (${r.ex}, ${r.ez}) ${r.strasse || '–'} b${r.breite} ty${r.ty}${r.fv ? ' Fahrverbot ' + r.fv + ' m' : ''}${r.lage === null ? '' : ' Lage ±' + r.lage + ' m'}`);
console.log(`\n${Z.size} Ziele, ${zeilen.length} mit Route; ${fehler.length} Fehler, ${hinweis.length} Hinweise`); for (const f of fehler) console.log('FEHLER  ' + f); for (const h of hinweis) console.log('Hinweis ' + h); process.exitCode = fehler.length ? 1 : 0;
