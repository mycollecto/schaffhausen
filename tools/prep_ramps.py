"""Slip roads: swissTLM3D ties a ramp to the main road with a short square link. Replace every such link by a long
tangential curve and split the main road where it merges. work/tlm_orig.gpkg -> work/tlm_sh.gpkg (layer str) + bridges in world.json"""
import json, shutil, sqlite3, numpy as np, shapely
from pyogrio import raw
E0, N0 = json.load(open('out/data/index.json'))['origin']; H0 = 380
m, _, g, fl = raw.read('work/tlm_orig.gpkg', layer='str'); names = list(m['fields']); G = [shapely.from_wkb(x) for x in g]
K = {n: list(fl[i]) for i, n in enumerate(names)}; OA, KB, UU = K['objektart'], K['kunstbaute'], K['uuid']; C = [shapely.get_coordinates(x, include_z=True) for x in G]
area = shapely.from_wkt(open('work/area.wkt').read()).buffer(250); _, _, fg, _ = raw.read('work/tlm_orig.gpkg', layer='fp'); FP = shapely.STRtree(shapely.force_2d(shapely.from_wkb(fg)))
RAMP = {'Einfahrt', 'Ausfahrt', 'Autostrasse', 'Autobahn', 'Zufahrt'}; MAIN = RAMP | {'10m Strasse', '8m Strasse', '6m Strasse'}
key = lambda c: (round(c[0], 1), round(c[1], 1)); alive = [True] * len(C); P = {}
def link(i):
    for e in (0, 1): P.setdefault(key(C[i][-e]), set()).add((i, e))
for i in range(len(C)): link(i)
def cut(i):
    alive[i] = False
    for e in (0, 1): P[key(C[i][-e])].discard((i, e))
def new(c, src, kb=None, uu=None):
    for n in names: K[n].append(K[n][src])
    if kb is not None: KB[-1] = kb
    if uu: UU[-1] = uu
    C.append(c); alive.append(True); link(len(C) - 1); return len(C) - 1
S = lambda c: np.r_[0, np.cumsum(np.hypot(*np.diff(c[:, :2], axis=0).T))]
def at(c, s): q = S(c); return np.array([np.interp(s, q, c[:, k]) for k in range(3)])
def tang(c, s): L = S(c)[-1]; d = at(c, min(L, s + 3)) - at(c, max(0, s - 3)); return d[:2] / np.hypot(*d[:2])
def chain(i, e, L, ok, strict):      # polyline that starts at end e of line i, prolonged over nodes; [(line, end, from, to)]
    c = C[i] if e == 0 else C[i][::-1]; parts = [(i, e, 0., S(c)[-1])]
    while parts[-1][3] < L:
        n = P[key(c[-1])] - {(parts[-1][0], 1 - parts[-1][1])}; n = [x for x in n if alive[x[0]] and x[0] != parts[-1][0]]
        if strict and len(n) != 1: break
        best = None
        if not strict:                   # carriageways drawn a metre apart are tied by a tiny link: step across
            for j, f in list(n):
                if KB[j] == 'k_W' and S(C[j])[-1] < 1.8: n = set(n) | {x for x in P[key(C[j][-(1 - f)])] if x[0] != j and alive[x[0]]}
        for j, f in n:
            if OA[j] not in ok or KB[j] == 'k_W': continue
            d = C[j] if f == 0 else C[j][::-1]; a = tang(c, S(c)[-1]) @ tang(d, 0)
            if a > .9 and (best is None or a > best[0]): best = (a, j, f, d)
        if not best: break
        _, j, f, d = best; s0 = parts[-1][3]; c = np.vstack([c, d[1:]]); parts.append((j, f, s0, s0 + S(d)[-1]))
    return c, parts
def split(c, s): q = S(c); p = at(c, s); return np.vstack([c[q < s - .05], p]), np.vstack([p, c[q > s + .05]])
def bez(p0, p1, p2, p3): t = np.linspace(0, 1, 41)[:, None]; return (1 - t) ** 3 * p0 + 3 * t * (1 - t) ** 2 * p1 + 3 * t * t * (1 - t) * p2 + t ** 3 * p3
def radius(p): d1 = np.gradient(p, axis=0); d2 = np.gradient(d1, axis=0); return 1 / max(1e-6, (np.abs(d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]) / (np.hypot(*d1.T) ** 3 + 1e-9))[2:-2].max())
done = 0; log = []; TEST = []
for i in range(len(G)):
    if KB[i] != 'k_W' or not alive[i] or not 3.5 < S(C[i])[-1] < 16 or not area.intersects(shapely.force_2d(G[i])): continue
    n = [[x for x in P[key(C[i][-e])] if x[0] != i and KB[x[0]] != 'k_W'] for e in (0, 1)]; v = None
    for e in (0, 1):
        if len(n[e]) == 1 and OA[n[e][0][0]] in RAMP and len([x for x in n[1 - e] if OA[x[0]] in MAIN]) >= 2: v = e
    if v is None: continue
    ri, re = n[v][0]; rc, rp = chain(ri, re, 110, RAMP, True); u = -tang(rc, min(6, S(rc)[-1] / 2)); B = C[i][-(1 - v)]; best = None      # rc runs away from the merge
    Lr = S(rc)[-1]
    for mi, me in [x for x in n[1 - v] if OA[x[0]] in MAIN]:
        mc, mp = chain(mi, me, 135, MAIN, False); Lm = S(mc)[-1]
        if tang(mc, 0) @ u < .15: continue
        for a in range(6, int(min(95, Lr * .85)) + 1, 6):
            p0 = at(rc, a)[:2]; t0 = -tang(rc, a)
            for f in range(18, int(min(125, Lm - 8)) + 1, 6):
                p3 = at(mc, f)[:2]; t3 = tang(mc, f); D = np.hypot(*(p3 - p0))
                for h0 in (.33, .45, .58):
                    for h3 in (.33, .45, .58):
                        q = bez(p0, p0 + t0 * D * h0, p3 - t3 * D * h3, p3); r = radius(q); sc = min(r, 140) - .15 * (a + f)
                        if best is None or sc > best[0]:
                            L = shapely.LineString(q)
                            if KB[ri] != 'Tunnel' and len(FP.query(L.buffer(4), predicate='intersects')): continue
                            best = (sc, r, a, f, q, mc, mp)
    if not best: log.append(('keine Lösung', OA[ri], np.round([B[0] - E0, N0 - B[1]]).tolist())); continue
    sc, r, a, f, q, mc, mp = best; zs, ze = at(rc, a)[2], at(mc, f)[2]; sq = S(np.c_[q, q[:, :1]]); w = sq / sq[-1]; z0 = zs - (at(rc, min(Lr, a + 8))[2] - zs) / 8 * sq
    qz = np.c_[q, (1 - w * w * (3 - 2 * w)) * np.clip(z0, min(zs, ze) - .5, max(zs, ze) + .5) + w * w * (3 - 2 * w) * ze]; qz[0] = at(rc, a); qz[-1] = at(mc, f)
    kbs = [KB[x[0]] or '' for x in rp if x[2] < a] + [KB[x[0]] or '' for x in mp if x[2] < f]
    kb = 'Tunnel' if KB[ri] == 'Tunnel' else 'Bruecke' if any('Bruecke' in x for x in kbs) else 'Keine'
    ta, tb = at(rc, min(Lr - 1, a + 60)), at(mc, min(S(mc)[-1] - 1, f + 45)); TEST.append([OA[ri] + f' {B[0] - E0:.0f},{N0 - B[1]:.0f}', [round(ta[0] - E0, 1), round(N0 - ta[1], 1), round(ta[2] - H0, 1)], [round(tb[0] - E0, 1), round(N0 - tb[1], 1), round(tb[2] - H0, 1)], round(r)])
    cut(i)
    for j, e, s0, s1 in rp:             # shorten the ramp
        if s0 >= a: break
        c = C[j] if e == 0 else C[j][::-1]; cut(j)
        if s1 > a + .3: last = split(c, a - s0)[1]; last[0] = qz[0]; new(last if e == 1 else last[::-1], j, uu=UU[j])
    j, e, s0, s1 = next(x for x in mp if x[2] <= f <= x[3])      # split the main road at the merge
    if f - s0 > .5 and s1 - f > .5:
        c = C[j] if e == 0 else C[j][::-1]; c1, c2 = split(c, f - s0); cut(j); new(c1, j, uu=UU[j]); new(c2, j, uu=UU[j].split('|')[0] + f'|{done}')
    else: qz[-1] = at(mc, s0 if f - s0 <= .5 else s1)
    new(qz, ri, kb=kb, uu=UU[ri].split('|')[0] + f'|r{done}'); done += 1
    log.append((OA[ri], kb, np.round([B[0] - E0, N0 - B[1]]).astype(int).tolist(), 'Radius', round(r), 'zurueck', a, 'vor', f))
for x in log: print(*x)
print('merge curves', done)
ix = [i for i in range(len(C)) if alive[i]]; geo = np.array([shapely.to_wkb(shapely.LineString(C[i]), output_dimension=3) for i in ix], dtype=object)
shutil.copy('work/tlm_orig.gpkg', 'work/tlm_sh.gpkg')
raw.write('work/tlm_sh.gpkg', geo, [np.array([K[n][i] for i in ix], dtype=fl[k].dtype) for k, n in enumerate(names)], names, layer='str', driver='GPKG', geometry_type='LineString Z', crs=m['crs'], append=False)
# bridge decks again from the changed lines (same rule as prep_tlm.py)
W = {'10m Strasse': 10, '8m Strasse': 8, '6m Strasse': 6, '4m Strasse': 4.5, '3m Strasse': 3.5, '2m Weg': 2.2, '1m Weg': 1.4, 'Autostrasse': 11, 'Verbindung': 6, 'Einfahrt': 6, 'Ausfahrt': 6, 'Platz': 8}; br = []
aB = shapely.from_wkt(open('work/area.wkt').read()).buffer(250); OLD = json.load(open('out/data/world.json')); old = [b for b in OLD['bridges'] if b.get('k') != 'UF']
for i in ix:
    if not (KB[i] or '').startswith('Bruecke') or not aB.intersects(shapely.LineString(C[i][:, :2])): continue
    c = C[i]; q = S(c); n = max(2, int(q[-1] / 8) + 1); pts = [at(c, s) for s in np.linspace(0, q[-1], n)]; br.append({'w': W.get(OA[i], 5), 'p': [[round(p[0] - E0, 2), round(p[2] - H0, 2), round(N0 - p[1], 2)] for p in pts], 'k': KB[i]})
print('bridges', len(old), '->', len(br)); OLD['bridges'] = br + [b for b in OLD['bridges'] if b.get('k') == 'UF']
for f in ('out/data/world.json', 'schaffhausen/data/world.json'): json.dump(OLD, open(f, 'w'), separators=(',', ':'))
json.dump(TEST, open('work/ramp_test.json', 'w'))
