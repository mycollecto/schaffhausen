"""Road tunnels (swissTLM3D, with surveyed heights) and bridge parapets with openings where ramps join -> world.json: tun, port, rail."""
import json, sys, numpy as np, shapely
from pyogrio import raw
F = sys.argv[1]; WJ = json.load(open(F)); E0, N0 = json.load(open('out/data/index.json'))['origin']; H0 = 380
U = json.load(open('work/under.json')); WJ['bridges'] = [b for b in WJ['bridges'] if b.get('k') != 'UF'] + U['decks']
W = {'10m Strasse': 10, '8m Strasse': 8, '6m Strasse': 6.5, '4m Strasse': 4.6, '3m Strasse': 3.4, 'Autostrasse': 11, 'Verbindung': 6.5, 'Einfahrt': 6, 'Ausfahrt': 6, 'Zufahrt': 6, 'Dienstzufahrt': 4.5, 'Platz': 9}
T = {t['id'] for t in json.load(open('out/data/index.json'))['tiles']}
m, _, g, fl = raw.read('work/tlm_sh.gpkg', layer='str'); n = list(m['fields']); oa, kb, uu = fl[n.index('objektart')], fl[n.index('kunstbaute')], fl[n.index('uuid')]
import os
COVER = set(json.load(open('work/cover.json'))) if os.path.exists('work/cover.json') else set(); under = []
lines = []; tun = []
def loc(c): return np.c_[c[:, 0] - E0, N0 - c[:, 1], c[:, 2] - H0]          # x, z, y
for i in range(len(g)):
    if oa[i] not in W: continue
    c = shapely.get_coordinates(shapely.from_wkb(g[i]), include_z=True)
    if not any(f'{int(p[0]//1000)}_{int(p[1]//1000)}' in T for p in c): continue
    k = kb[i] or ''; p = loc(c)
    if k.startswith('Tunnel') or uu[i] in COVER: tun.append((W[oa[i]], p))
    elif 'Bruecke' not in k and 'Treppe' not in k and k != 'Steg': lines.append((W[oa[i]], p, None)); under.append(uu[i] if 'Unterf' in k else None)
import gzip
HG = {}
def ground(x, z):
    E, N = x + E0, N0 - z; t = f'{int(E//1000)}_{int(N//1000)}'
    if t not in HG:
        try: HG[t] = np.frombuffer(gzip.decompress(open(F.replace('world.json', f'g_{t}.bgz'), 'rb').read()), '<u2', 251 * 251).reshape(251, 251) / 50 - 80
        except FileNotFoundError: HG[t] = None
    a = HG[t]
    if a is None: return None
    fx, fy = (E % 1000) / 4, (1000 - N % 1000) / 4; c, r = min(249, int(fx)), min(249, int(fy)); u, v = fx - c, fy - r
    return float(a[r, c] + (a[r, c + 1] - a[r, c]) * u + (a[r + 1, c] - a[r, c]) * v if u + v < 1 else a[r + 1, c + 1] + (a[r + 1, c] - a[r + 1, c + 1]) * (1 - u) + (a[r, c + 1] - a[r + 1, c + 1]) * (1 - v))
def dens(p, st):
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))]; k = max(1, int(np.ceil(s[-1] / st))); q = np.linspace(0, s[-1], k + 1); return np.c_[[np.interp(q, s, p[:, j]) for j in range(3)]].T
# survey against finished terrain: sags get a deck, underpasses still under ground are reported as covered
auto = 0; cov = set()
for (w, p, _), u in list(zip(lines, under)):
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))]; T_ = np.arange(0, s[-1] + .5, 1.); Q = np.c_[[np.interp(T_, s, p[:, k]) for k in range(3)]].T; e = np.array([(ground(x, z) if ground(x, z) is not None else y) - y for x, z, y in Q])
    if u and (e > 1.).sum() >= 3: cov.add(u); continue
    idx_ = np.nonzero(e < -.45)[0]
    if not len(idx_): continue
    for r in np.split(idx_, np.nonzero(np.diff(idx_) > 8)[0] + 1):
        ia, ib = r[0], r[-1]
        while ia > 0 and r[0] - ia < 16 and e[ia] < -.05: ia -= 1
        while ib < len(e) - 1 and ib - r[-1] < 16 and e[ib] < -.05: ib += 1
        a, b = max(0, T_[ia] - 1), min(s[-1], T_[ib] + 1)
        if b - a < 3: continue
        k = max(2, int((b - a) / 4) + 1); WJ['bridges'].append({'w': w, 'p': [[round(float(np.interp(t, s, p[:, c])), 2) for c in (0, 2, 1)] for t in np.linspace(a, b, k)], 'k': 'UF'}); auto += 1
print('sags decked', auto, 'covered underpasses', len(cov)); json.dump(sorted(cov | COVER), open('work/cover.json', 'w'))
for j, b in enumerate(WJ['bridges']):
    if b['w'] >= 3: lines.append((b['w'], np.array([[q[0], q[2], q[1]] for q in b['p']]), ('b', j)))
# exits that split off inside a wider tube: lead them onto its centre line
joined = []
for j, (w, p) in enumerate(tun):
    for end in (0, -1):
        e = p[end]; nb = p[1] if end == 0 else p[-2]; d = e[:2] - nb[:2]; d = d / np.hypot(*d)
        if any(k != j and min(np.hypot(*(o[1][x][:2] - e[:2])) for x in (0, -1)) < 1.5 for k, o in enumerate(tun)): continue
        best = None
        for k, (W2, o) in enumerate(tun):
            if k == j or W2 <= w: continue
            L = shapely.LineString(o[:, :2]); P = shapely.Point(e[:2])
            if L.distance(P) > 12: continue
            s = L.project(P); S2 = np.r_[0, np.cumsum(np.hypot(*np.diff(o[:, :2], axis=0).T))]; q = np.array(L.interpolate(min(L.length, s + 1)).coords[0]) - np.array(L.interpolate(max(0, s - 1)).coords[0]); sg = 1 if q @ d > 0 else -1; t = s + sg * 32
            if 0 <= t <= L.length: best = (L.interpolate(t), np.interp(t, S2, o[:, 2]))
        if best: add = np.array([[best[0].x, best[0].y, best[1]]]); tun[j] = (w, np.vstack([add, p]) if end == 0 else np.vstack([p, add])); p = tun[j][1]; joined.append((best[0].x, best[0].y)); print('exit joined', j, add)
for j, (w, p) in enumerate(tun): lines.append((w, p, ('t', j)))
G = [shapely.LineString(p[:, :2]) for _, p, _ in lines]; tr = shapely.STRtree(G); S = [np.r_[0, np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))] for _, p, _ in lines]
HWT = lambda w: max(w / 2 + .8, 4.9 if w >= 6 else 0)
def blocked(x, z, y, me, pad=.35, only=None):
    P = shapely.Point(x, z)
    for i in tr.query(P.buffer(8)):
        w, p, tag = lines[i]
        if tag == me or (only and (tag is None or tag[0] != only)): continue
        if G[i].distance(P) < (HWT(w) + .15 if only == 't' else w / 2 + pad) and abs(np.interp(G[i].project(P), S[i], p[:, 2]) - y) < 2.2: return True
    return False
def sides(p, hw, me, pad, only=None):       # edge pieces left and right, joined to runs of up to 8 m, holes where something joins
    out = []; q = dens(p, 2.); t = np.gradient(q[:, :2], axis=0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9
    for sd in (-1, 1):
        e = np.c_[q[:, 0] - t[:, 1] * hw * sd, q[:, 1] + t[:, 0] * hw * sd, q[:, 2]]; run = None
        for a, b in zip(e[:-1], e[1:]):
            mid = (a + b) / 2; ok = not blocked(*mid, me, pad, only)
            if ok and run is not None and np.hypot(*(b - run[0])[:2]) < 8.2: run[1] = b
            else:
                if run is not None: out.append(run)
                run = [a, b] if ok else None
        if run is not None: out.append(run)
    return [[round(float(v), 2) for v in (a[0], a[2], a[1], b[0], b[2], b[1])] for a, b in out]
rail = []
for j, b in enumerate(WJ['bridges']):
    if b['w'] >= 4 or b.get('k') == 'UF': rail += sides(np.array([[q[0], q[2], q[1]] for q in b['p']]), b['w'] / 2 + .6, ('b', j), .35)
TU = []; port = []
for j, (w, p) in enumerate(tun):
    hw = max(w / 2 + .8, 4.9 if w >= 6 else 0); q = dens(p, 6.); TU.append({'w': w, 'hw': hw, 'p': np.round(q[:, [0, 2, 1]], 2).tolist(), 'side': sides(p, hw, ('t', j), 1.95 if w >= 6 and w < 9 else .9, 't')})
    for e, i in ((q[0], q[1]), (q[-1], q[-2])):
        if any(k != j and min(np.hypot(*(o[1][x][:2] - e[:2])) for x in (0, -1)) < 1.5 for k, o in enumerate(tun)) or any(np.hypot(e[0] - a, e[1] - b) < 1 for a, b in joined): continue
        front = 0 if blocked(*e, ('t', j), .3, 't') else 1
        d = (i - e)[:2]; d = d / np.hypot(*d); port.append([round(float(v), 2) for v in (e[0], e[2], e[1], d[0], d[1], hw)] + [front])
for t in TU:      # floor outside the portal follows the open road
    for key, i, k in (('x0', 0, 1), ('x1', -1, -2)):
        a, b = np.array(t['p'][i]), np.array(t['p'][k]); d = (a - b)[[0, 2]]; d = d / (np.hypot(*d) + 1e-9)
        if any(np.hypot(q[0] - a[0], q[2] - a[2]) < .5 for q in port): t[key] = [[round(a[0] + d[0] * m, 2), round(min((ground(a[0] + d[0] * m - d[1] * o, a[2] + d[1] * m + d[0] * o) or a[1]) for o in (-2.4, 0, 2.4)) + .01, 2), round(a[2] + d[1] * m, 2)] for m in (3, 6)]
roads = [l for l in lines if l[2] is None]; RG = [shapely.LineString(l[1][:, :2]) for l in roads]; RT = shapely.STRtree(RG); nx = 0
for b in WJ['bridges']:
    b.pop('x', None)
    if b['w'] < 3.4: continue
    b['x'] = [None, None]
    for m, (i, k) in enumerate(((0, 1), (-1, -2))):
        e, q = np.array(b['p'][i]), np.array(b['p'][k]); d = (e - q)[[0, 2]]; d = d / (np.hypot(*d) + 1e-9); best = None
        for r in RT.query(shapely.Point(e[0], e[2]).buffer(1.6)):
            w, p, _ = roads[r]; s = np.r_[0, np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))]
            for s0, sg in ((0, 1), (s[-1], -1)):
                o = np.array([np.interp(s0, s, p[:, c]) for c in range(3)])
                if np.hypot(o[0] - e[0], o[1] - e[2]) > 1.6 or abs(o[2] - e[1]) > 1.2: continue
                t = s0 + sg * min(9, s[-1]); f = np.array([np.interp(t, s, p[:, c]) for c in range(3)]); v = f[:2] - o[:2]; c = v @ d / (np.hypot(*v) + 1e-9)
                if c > .8 and (best is None or c > best[0]): best = (c, f)
        if best: b['x'][m] = [round(float(best[1][0]), 2), round(float(best[1][2]), 2), round(float(best[1][1]), 2)]; nx += 1
for b in WJ['bridges']:     # ramp from the end of every deck down to the finished ground
    b.pop('r', None)
    if b['w'] < 3: continue
    P = [q for q in [(b.get('x') or [None, None])[0], *b['p'], (b.get('x') or [None, None])[1]] if q]; b['r'] = [None, None]
    for m, (i, k) in enumerate(((0, 1), (-1, -2))):
        a, c = np.array(P[i]), np.array(P[k]); d = (a - c)[[0, 2]]; d = d / (np.hypot(*d) + 1e-9)
        if any(o is not b and o['w'] >= 3 and min(np.hypot(q[0] - a[0], q[2] - a[2]) for q in o['p']) < 1.5 for o in WJ['bridges']): continue
        y = ground(a[0] + d[0] * 5, a[2] + d[1] * 5)
        if y is not None and abs(y - a[1]) < .8: b['r'][m] = [round(float(a[0] + d[0] * 5), 2), round(y - .02, 2), round(float(a[2] + d[1] * 5), 2)]
print('bridge run-outs', nx)
WJ.update(tun=TU, port=port, rail=rail); json.dump(WJ, open(F, 'w'), separators=(',', ':'))
print('tunnels', len(TU), 'portals', len(port), 'rail pieces', len(rail)); print(port)
# passages: roads that run through a building (gates, arcades) -> opening in the wall
import struct, glob, os
RJ = json.load(open('out/data/roads.json')); ps = []
for f in glob.glob('out/data/b_*.bin'):
    t = os.path.basename(f)[2:-4]; b = open(f, 'rb').read(); nv, ni, ns, _ = struct.unpack('<4I', b[:16])
    if not ns or t not in RJ: continue
    S2 = np.frombuffer(b, '<i2', ns * 4, 16 + nv * 14).reshape(-1, 4) / 20. * [1, -1, 1, -1]; te, tn = map(int, t.split('_')); ox = te * 1000 + 500 - E0; oz = N0 - (tn * 1000 + 500)
    seg = shapely.linestrings(np.stack([S2[:, :2], S2[:, 2:]], 1)); st = shapely.STRtree(seg)
    for r in RJ[t]:
        if r[0] == 2: continue
        L = shapely.LineString(np.array(r[3], float).reshape(-1, 2) / 10)
        for i in st.query(L, predicate='intersects'):
            q = seg[i].intersection(L).representative_point(); s = L.project(q); a = np.array(L.interpolate(max(0, s - 2)).coords[0]); c = np.array(L.interpolate(min(L.length, s + 2)).coords[0]); d = (c - a) / (np.hypot(*(c - a)) + 1e-9)
            x, z = q.x + ox, q.y + oz
            if any(np.hypot(x - o[0], z - o[2]) < 1.5 for o in ps): continue
            ps.append([round(x, 2), round(ground(x, z) or 0, 2), round(z, 2), round(float(d[0]), 3), round(float(d[1]), 3), round(min(r[1] / 20, 2.3), 2)])
WJ['pas'] = ps; json.dump(WJ, open(F, 'w'), separators=(',', ':')); print('passages', len(ps), ps[:6])
