"""Fits terrain, vegetation and walls to the roads and writes the web files.
1. terrain nodes along car roads take the surveyed road height (swissTLM3D z), so no bump covers the asphalt
2. trees / shrubs on carriageways, pavements, bridges or inside houses are moved to the verge or dropped
3. every wall that touches the ground gets a collision segment"""
import json, os, struct, gzip, sys, numpy as np, shapely
from pyogrio import raw
D, OUT = 'out/data', sys.argv[1]
T = [t['id'] for t in json.load(open(f'{D}/index.json'))['tiles']]
W = {'10m Strasse': 10, '8m Strasse': 8, '6m Strasse': 6.5, '4m Strasse': 4.6, '3m Strasse': 3.4, 'Autostrasse': 11, 'Verbindung': 6.5, 'Einfahrt': 6, 'Ausfahrt': 6, 'Zufahrt': 4.5, 'Dienstzufahrt': 4.5, 'Platz': 9, 'Raststaette': 6}
def read(l):
    m, f, g, fl = raw.read('work/tlm_sh.gpkg', layer=l); n = list(m['fields'])
    return [(shapely.from_wkb(x), {k: fl[i][j] for i, k in enumerate(n)}) for j, x in enumerate(g)]
rows = read('str'); COVER = set(json.load(open('work/cover.json'))) if os.path.exists('work/cover.json') else set()
road, wid, paths, bridges, bw = [], [], [], [], []
under = []
for g, a in rows:
    kb = a['kunstbaute'] or ''; oa = a['objektart']
    if 'Bruecke' in kb:
        bridges.append(shapely.force_2d(g)); bw.append(W.get(oa, 2)); continue
    if a['uuid'] in COVER or kb.startswith('Tunnel') or 'Treppe' in kb or kb == 'Steg': continue
    if oa in W:
        w = 6.0 if oa == '4m Strasse' and a['verkehrsbedeutung'] in ('Durchgangsstrasse', 'Verbindungsstrasse') else W[oa]
        road.append(g); wid.append(w); under.append('Unterfuehrung' in kb)
    elif oa == '2m Weg': paths.append(shapely.force_2d(g))
TG = [(g, W[a['objektart']]) for g, a in rows if a['objektart'] in W and (a['uuid'] in COVER or (a['kunstbaute'] or '').startswith('Tunnel'))]; TF = [shapely.force_2d(g) for g, _ in TG]; TT = shapely.STRtree(TF)
wid = np.array(wid); flat = [shapely.force_2d(g) for g in road]; tree = shapely.STRtree(flat)
U = json.load(open('work/under.json'))   # upper roads are on a deck there: they must not hold the ground up
ids = [a['uuid'] for g, a in rows if a['uuid'] not in COVER and not ('Bruecke' in (a['kunstbaute'] or '') or (a['kunstbaute'] or '').startswith('Tunnel') or 'Treppe' in (a['kunstbaute'] or '') or a['kunstbaute'] == 'Steg') and a['objektart'] in W]
SPAN = {k: U['deck'][u] for k, u in enumerate(ids) if u in U['deck']}
XYZ = []
for g in road:
    c = shapely.get_coordinates(g, include_z=True); s = np.r_[0, np.cumsum(np.hypot(*np.diff(c[:, :2], axis=0).T))]; XYZ.append((s, c[:, 2]))
water = shapely.union_all([shapely.force_2d(g) for g, a in read('bb') if a['objektart'] in ('Fliessgewaesser', 'Stehende Gewaesser')]); shapely.prepare(water)
fps = [shapely.force_2d(g) for g, a in read('fp')]; ftree = shapely.STRtree(fps)
def tz(j, p):
    c = shapely.get_coordinates(TG[j][0], include_z=True); s = np.r_[0, np.cumsum(np.hypot(*np.diff(c[:, :2], axis=0).T))]; return np.interp(TF[j].project(p), s, c[:, 2])
def cover(P, r, F):      # at least a metre of ground above every tunnel vault, except where an open road leads in
    r = r.copy()
    for i, j in zip(*TT.query(P, predicate='dwithin', distance=11.)):
        w = TG[j][1]; d = TF[j].distance(P[i]); lim = w / 2 + 4.8
        if d > lim: continue
        s = TF[j].project(P[i]); e = min(s, TF[j].length - s)
        if e < 5: continue      # terrain triangles are 4 m wide: stay clear of the portal
        t = tz(j, P[i]) + (4.6 if w < 5 else 6.3); r[i] += max(0., t - r[i]) * (1 - F[i]) ** 3 * min(1., (e - 4) / 5)
    return r
def carve(tid, h):
    e, n = map(int, tid.split('_')); rr, cc = np.mgrid[0:251, 0:251]; X = e * 1000 + cc.ravel() * 4.; Y = n * 1000 + 1000 - rr.ravel() * 4.
    P = shapely.points(X, Y); pi, li = tree.query(P, predicate='dwithin', distance=wid.max() / 2 + 7.5)
    if not len(pi): return cover(P, h.ravel(), np.zeros(len(P))).reshape(251, 251)
    L = np.array(flat, dtype=object)[li]; d = shapely.distance(P[pi], L); e0 = np.maximum(0, d - wid[li] / 2); k = e0 < 7.5; pi, li, L, e0 = pi[k], li[k], L[k], e0[k]
    s = shapely.line_locate_point(L, P[pi]); k = np.array([not any(a0 - .5 <= a <= a1 + .5 for a0, a1 in SPAN.get(j, [])) for a, j in zip(s, li)]); pi, li, L, e0, s = pi[k], li[k], L[k], e0[k], s[k]
    z = np.array([np.interp(a, *XYZ[j]) for a, j in zip(s, li)])
    t = np.clip((7.5 - e0) / 4, 0, 1); f = t * t * (3 - 2 * t)
    wet = shapely.intersects_xy(water, X[pi], Y[pi]) & (e0 > .5); f[wet] = 0
    q = 1 / (e0 + .3) ** 4; Q = np.bincount(pi, q, len(P)); Zt = np.bincount(pi, q * z, len(P)) / np.maximum(Q, 1e-12); F = np.zeros(len(P)); np.maximum.at(F, pi, f)
    o = h.ravel(); r = o + (Zt - o) * F
    return cover(P, r, F).reshape(251, 251)
def mesh(h, x, y):   # height of the rendered triangles; x,y metres from the north-west corner
    fx, fy = np.clip(x / 4, 0, 249.999), np.clip(y / 4, 0, 249.999); c, r = fx.astype(int), fy.astype(int); u, v = fx - c, fy - r
    a, b, d, e = h[r, c], h[r, c + 1], h[r + 1, c], h[r + 1, c + 1]
    return np.where(u + v < 1, a + (b - a) * u + (d - a) * v, e + (d - e) * (1 - u) + (b - e) * (1 - v))
RJ = json.load(open(f'{D}/roads.json'))
def poke(tid, h):   # share of the carriageway that lies under the terrain
    tot = bad = 0; worst = 0
    for ty, w, sd, f, *_ in RJ.get(tid, []):
        if ty == 2: continue
        c = np.array(f, float).reshape(-1, 2) / 10; L = shapely.LineString(c); w /= 10; m = max(2, int(L.length / 3.5) + 1); s = np.linspace(0, L.length, m)
        p = shapely.get_coordinates(shapely.line_interpolate_point(L, s)); t = np.gradient(p, axis=0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9; nn = np.c_[-t[:, 1], t[:, 0]]
        E = [mesh(h, *(p + nn * w / 2 * k + 500).T) for k in (-1, 0, 1)]
        for k in (-.75, -.5, -.25, 0, .25, .5, .75):
            g = mesh(h, *(p + nn * w / 2 * k + 500).T); r = E[0] * (1 - k) / 2 + E[2] * (1 + k) / 2 + .1; q = g - r; tot += len(q); bad += (q > 0).sum(); worst = max(worst, q.max())
    return tot, bad, worst
rt = shapely.STRtree(flat); bt = shapely.STRtree(bridges); pt = shapely.STRtree(paths); bw = np.array(bw)
side = np.where(wid >= 4, 2.2, 0)
def clear(P, veg):   # returns new positions and keep mask
    n = len(P); keep = np.ones(n, bool); XY = shapely.get_coordinates(P)
    for it in range(4):
        g = shapely.points(XY); move = np.zeros((n, 2)); need = np.zeros(n)
        for tr, L, half in ((rt, flat, wid / 2 + side + (.5 if veg == 't' else 1.6)), (pt, paths, np.full(len(paths), 1.5 if veg == 't' else 2.2))):
            pi, li = tr.query(g, predicate='dwithin', distance=float(half.max()))
            if not len(pi): continue
            A = np.array(L, dtype=object)[li]; d = shapely.distance(g[pi], A); q = half[li] - d; k = q > .02
            for i, a, dd, qq in zip(pi[k], A[k], d[k], q[k]):
                if qq <= need[i]: continue
                c = shapely.get_coordinates(shapely.line_interpolate_point(a, shapely.line_locate_point(a, g[i])))[0]; v = XY[i] - c; l = np.hypot(*v)
                need[i] = qq; move[i] = v / l * (qq + .05) if l > .05 else (99, 99)
        if not need.any(): break
        lim = 3.2 if veg == 't' else 1.4; far = (need > lim) | (it == 3) & (need > .05); keep &= ~far; XY = XY + np.where(np.hypot(*move.T)[:, None] < 90, move, 0)
    g = shapely.points(XY); pi, li = bt.query(g, predicate='dwithin', distance=7.); 
    if len(pi): k = shapely.distance(g[pi], np.array(bridges, dtype=object)[li]) < bw[li] / 2 + 1.5; keep[pi[k]] = False
    pi, _ = ftree.query(g, predicate='within'); keep[pi] = False
    pi, lj = TT.query(g, predicate='dwithin', distance=6.5)
    for i, j in zip(pi, lj):
        if TF[j].distance(g[i]) < TG[j][1] / 2 + 1.2 and GH(XY[i]) < tz(j, g[i]) + 9: keep[i] = False
    return XY, keep
LANE = shapely.union_all([shapely.buffer(f, min(w / 2, 1.75), cap_style='round') for f, w in zip(flat, wid)]); shapely.prepare(LANE); wc = 0
def GH(q):
    t = f'{int(q[0]//1000)}_{int(q[1]//1000)}'; return mesh(H[t][1], np.array([q[0] % 1000]), np.array([1000 - q[1] % 1000]))[0] if t in H else 1e9
S = np.zeros(4); H = {}
for tid in T:
    h0 = np.fromfile(f'{D}/h_{tid}.bin', '<u2').reshape(251, 251) / 50 + 300; H[tid] = (h0, carve(tid, h0))
B0 = np.zeros(3); B1 = np.zeros(3); cnt = np.zeros(6, int); wl = 0
for tid in T:
    h0, h = H[tid]; e, n = map(int, tid.split('_'))
    a, b = poke(tid, h0), poke(tid, h); B0 += a[0], a[1], 0; B1 += b[0], b[1], 0; B0[2] = max(B0[2], a[2]); B1[2] = max(B1[2], b[2])
    g = open(f'{D}/g_{tid}.bin', 'rb').read(); o = 251 * 251 * 2; assert g[o:o + 4] == b'VEG2'; nT, nS = struct.unpack('<2I', g[o + 4:o + 12])
    Tr = np.frombuffer(g, '<u2', nT * 4, o + 12).reshape(-1, 4).copy(); Sh = np.frombuffer(g, '<u2', nS * 3, o + 12 + nT * 8).reshape(-1, 3).copy(); out = []
    for V, k in ((Tr, 't'), (Sh, 's')):
        if len(V):
            XY, keep = clear(shapely.points(V[:, 0] / 10 + e * 1000, n * 1000 + 1000 - V[:, 1] / 10), k)
            nx = np.round(np.c_[XY[:, 0] - e * 1000, n * 1000 + 1000 - XY[:, 1]] * 10); keep &= (nx >= 0).all(1) & (nx <= 10000).all(1)
            mv = (np.abs(nx - V[:, :2]).max(1) > 1) & keep; i = 0 if k == 't' else 3; cnt[i] += len(V); cnt[i + 1] += mv.sum(); cnt[i + 2] += (~keep).sum()
            V[:, :2] = np.clip(nx, 0, 10000); V = V[keep]
        out.append(V.astype('<u2'))
    buf = np.round((h - 300) * 50).astype('<u2').tobytes() + b'VEG2' + struct.pack('<2I', len(out[0]), len(out[1])) + out[0].tobytes() + out[1].tobytes()
    open(f'{OUT}/g_{tid}.bgz', 'wb').write(gzip.compress(buf, 9, mtime=0))
    p = f'{D}/b_{tid}.bin'
    if not os.path.exists(p): continue
    b = open(p, 'rb').read(); nv, ni, ns, x = struct.unpack('<4I', b[:16]); q = 16; P = np.frombuffer(b, '<i2', nv * 3, q).reshape(-1, 3); q += nv * 14; q0 = q
    Sg = np.frombuffer(b, '<i2', ns * 4, q).reshape(-1, 4); q += ns * 8; I = np.frombuffer(b, '<u2' if nv < 65536 else '<u4', ni, q).reshape(-1, 3)
    M = P[I] / 20.; nr = np.cross(M[:, 1] - M[:, 0], M[:, 2] - M[:, 0]); l = np.linalg.norm(nr, axis=1) + 1e-9; M = M[(np.abs(nr[:, 2]) / l < .3) & (l > .6)]
    od = M[:, :, 2].argsort(1); r = np.arange(len(M)); A, Bq = M[r, od[:, 0]], M[r, od[:, 1]]; Lh = np.hypot(*(A - Bq)[:, :2].T); mid = (A + Bq) / 2
    k = (np.abs(A[:, 2] - Bq[:, 2]) < .6) & (Lh > .8) & (mid[:, 2] + 300 - mesh(np.minimum(h, h0), mid[:, 0] + 500, 500 - mid[:, 1]) < 1.6); A, Bq = A[k], Bq[k]
    if len(A):
        ok = np.zeros(len(A), bool)
        if ns:
            st = shapely.STRtree(shapely.linestrings(np.stack([Sg[:, :2], Sg[:, 2:]], 1) / 20.)); hit = []
            for fr in (.15, .5, .85): z = np.zeros(len(A), bool); z[st.query(shapely.points((A + (Bq - A) * fr)[:, :2]), predicate='dwithin', distance=.6)[0]] = True; hit.append(z)
            ok = hit[0] & hit[1] & hit[2]
        add = np.unique(np.round(np.c_[A[~ok][:, :2], Bq[~ok][:, :2]] * 20).astype('<i2'), axis=0); wl += len(add); Sg = np.vstack([Sg, add]).astype('<i2')
    c0 = np.array([e * 1000 + 500, n * 1000 + 500]); G = shapely.linestrings(np.stack([Sg[:, :2], Sg[:, 2:]], 1) / 20. + c0); hit = shapely.intersects(LANE, G)
    if hit.any():
        new = []
        for dr in shapely.difference(G[hit], LANE):
            for dq in (dr.geoms if hasattr(dr, "geoms") else [dr]):
                if dq.length > .4: dc = (shapely.get_coordinates(dq) - c0) * 20; new.append([*dc[0], *dc[-1]])
        wc += hit.sum(); Sg = np.vstack([Sg[~hit], np.round(np.array(new).reshape(-1, 4)).astype('<i2')]).astype('<i2')
    buf = struct.pack('<4I', nv, ni, len(Sg), x) + b[16:q0] + Sg.tobytes() + b[q:]
    open(f'{OUT}/b_{tid}.bgz', 'wb').write(gzip.compress(buf, 9, mtime=0))
print('carriageway under terrain: before %.2f%% (max %.2f m)  after %.2f%% (max %.2f m)' % (100 * B0[1] / B0[0], B0[2], 100 * B1[1] / B1[0], B1[2]))
print('trees', cnt[0], 'moved', cnt[1], 'dropped', cnt[2], '| shrubs', cnt[3], 'moved', cnt[4], 'dropped', cnt[5], '| wall segments added', wl, 'cleared for lanes', wc)
