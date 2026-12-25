"""Building meshes per 1-km tile from swissBUILDINGS3D Building_solid (WKT TIN CSV)."""
import csv, glob, json, math, os, re, sys, zlib
import numpy as np, shapely
from shapely import wkt
from shapely.ops import unary_union

csv.field_size_limit(10**9)
OUT = 'out/data'
area = wkt.loads(open(sys.argv[1]).read()).buffer(250)
prep = shapely.prepared.prep(area)
Q = 20.0  # 1/0.05 m

FACADE = [(236, 214, 170), (240, 196, 160), (246, 232, 200), (232, 222, 150), (214, 226, 196), (250, 244, 232),
          (226, 188, 150), (240, 210, 200), (210, 222, 232), (248, 226, 180), (236, 236, 228), (222, 200, 172)]
OLD = [(222, 164, 146), (196, 190, 178), (236, 232, 222), (226, 206, 168), (180, 198, 164), (216, 170, 96), (236, 206, 130), (176, 194, 206), (204, 134, 104), (232, 192, 182), (240, 224, 188), (206, 196, 158), (212, 150, 132), (228, 222, 206)]
CELL = {1: (3.1, 3.0), 4: (2.7, 3.35), 2: (2.2, 3.7), 5: (2.7, 3.35), 6: (3.0, 2.9), 10: (4.2, 4.6), 11: (2.35, 3.7), 13: (2.7, 3.35)}   # window grid of the facade shader
MODERN = [(236, 236, 232), (210, 210, 206), (190, 196, 200), (226, 220, 208), (180, 186, 190)]
ROOF_TILE = [(160, 78, 52), (142, 70, 50), (176, 96, 64), (128, 64, 48), (150, 90, 70), (110, 80, 70)]
ROOF_FLAT = [(118, 116, 112), (96, 96, 98), (134, 130, 122), (86, 90, 92)]

num = re.compile(r'[-\d.]+')

def tris_of(w):
    body = w[w.index('(((') + 3: w.rindex(')))')]
    out = []
    for part in body.split(')),(('):
        v = [float(x) for x in num.findall(part)]
        pts = np.array(v).reshape(-1, 3)
        if len(pts) >= 4:
            out.append(pts[:3])
    return np.array(out)

def h(s):
    return zlib.crc32(s.encode()) & 0xffffffff

from pyogrio import raw as _raw
def _poly(layer, where):
    m, f, g, fl = _raw.read('work/tlm_sh.gpkg', layer=layer, where=where)
    return shapely.union_all([shapely.force_2d(shapely.from_wkb(x)) for x in g])
ALT = _poly('sied', "name='Altstadt'").buffer(15)
if os.path.exists('work/altstadt.json'): ALT = ALT.union(unary_union([shapely.Polygon([(2689500 + x, 1283500 - z) for x, z in p]) for p in json.load(open('work/altstadt.json')).values()]))      # weitere Altstädte
ALT = shapely.prepared.prep(ALT)
MUNOT = shapely.prepared.prep(_poly('nutz', "name='Festung Munot'").buffer(3))
ALLER = shapely.prepared.prep(_poly('nutz', "name like '%Allerheiligen%'").union(_poly('frei', "name like '%Allerheiligen%'")).buffer(2))
BAHNHOF = {'1610833', '1610834'}
IWC = {'2028236'}
GUETERHOF = {'190161293'}
TOWERS = {'191746756'}  # Schwabentor
FRONWAG = shapely.Point(2689681.0, 1283551.6)
FRESCO = [shapely.Point(2689797, 1283526), shapely.Point(2689722, 1283732)]  # Haus zum Ritter, Zum Goldenen Ochsen (KGS)
BBC = shapely.prepared.prep(_poly('bbc', None).buffer(3))
import gzip
HG = {}
def ground_at(E, N):      # finished game terrain
    t = f'{int(E//1000)}_{int(N//1000)}'
    if t not in HG:
        f = f'schaffhausen/data/g_{t}.bgz'; HG[t] = np.frombuffer(gzip.decompress(open(f, 'rb').read()), '<u2', 251 * 251).reshape(251, 251) / 50 + 300 if os.path.exists(f) else None
    a = HG[t]
    if a is None: return None
    fx, fy = (E % 1000) / 4, (1000 - N % 1000) / 4; c, r = min(249, int(fx)), min(249, int(fy)); u, v = fx - c, fy - r
    return float(a[r, c] * (1 - u) * (1 - v) + a[r, c + 1] * u * (1 - v) + a[r + 1, c] * (1 - u) * v + a[r + 1, c + 1] * u * v)
tiles = {}
seen = set()
nb = 0
for f in sorted(glob.glob('work/bld/*.csv')):
    for r in csv.DictReader(open(f)):
        w = r['SHAPE']
        if not w.startswith('TIN'):
            continue
        T = tris_of(w)
        if len(T) == 0:
            continue
        c = T.reshape(-1, 3).mean(0)
        key = (round(c[0], 1), round(c[1], 1), round(c[2], 1))
        if key in seen:
            continue
        seen.add(key)
        if not prep.contains(shapely.Point(c[0], c[1])):
            continue
        tk = (int(c[0] // 1000), int(c[1] // 1000))
        tiles.setdefault(tk, []).append((r, T))
        nb += 1
print('buildings', nb, 'tiles', len(tiles), flush=True)

stats = {}; FRONT = []
for (te, tn), blds in sorted(tiles.items()):
    cx, cy = te * 1000 + 500, tn * 1000 + 500
    verts = {}
    P, U, C, I = [], [], [], []
    segs = []

    def vid(p, uv, col):
        k = (int(round((p[0] - cx) * Q)), int(round((p[1] - cy) * Q)), int(round((p[2] - 300) * Q)),
             int(round(uv[0] * Q)), int(round(uv[1] * Q)), col)
        i = verts.get(k)
        if i is None:
            i = len(P); verts[k] = i
            P.append(k[:3]); U.append(k[3:5]); C.append(col)
        return i

    for r, T in blds:
        hid = h(r['EGID'] or str(T[0, 0, 0]))
        art = r['OBJEKTART']
        e1 = T[:, 1] - T[:, 0]; e2 = T[:, 2] - T[:, 0]
        nrm = np.cross(e1, e2)
        ln = np.linalg.norm(nrm, axis=1)
        ok = ln > 1e-6
        T, nrm, ln = T[ok], nrm[ok], ln[ok]
        nrm = -nrm / ln[:, None]  # source winding faces inward
        T = T[:, ::-1].copy()
        if len(T) == 0:
            continue
        ground = T[:, :, 2].min()
        top = T[:, :, 2].max()
        height = top - ground
        flat2d = [shapely.Polygon(t[:, :2]) for t in T if abs((t[1,0]-t[0,0])*(t[2,1]-t[0,1])-(t[1,1]-t[0,1])*(t[2,0]-t[0,0])) > 1e-4]
        foot = unary_union(flat2d).buffer(0) if flat2d else None
        farea = foot.area if foot is not None else 0
        roofs = nrm[:, 2] > 0.3
        flatroof = roofs.any() and np.mean(nrm[roofs, 2] > 0.97) > 0.7
        # style: 0 plain wall, 1 residential windows, 2 office glass, 3 industrial bands
        if art in ('Lagertank', 'Mauer gross', 'Mauer gross gedeckt', 'Flugdach', 'Hochkamin', 'Lueftungsschacht') or height < 3.2:
            style = 0; fac = (214, 212, 206) if art == 'Lagertank' else FACADE[hid % len(FACADE)]
        elif art == 'Treibhaus':
            style = 2; fac = (200, 220, 220)
        elif art == 'Hochhaus' or (flatroof and height > 14):
            style = 2; fac = MODERN[hid % len(MODERN)]
        elif flatroof and farea > 1200:
            style = 3; fac = MODERN[hid % len(MODERN)]
        else:
            style = 1; fac = FACADE[hid % len(FACADE)]
        if style == 2 and art != 'Hochhaus' and height <= 35 and farea < 2500:
            style = 6; fac = MODERN[hid % len(MODERN)]
        cpt = shapely.Point(T[:, :, 0].mean(), T[:, :, 1].mean())
        if style == 1 and ALT.contains(cpt):
            style = 5 if (hid >> 5) % 20 < 13 else 4      # 5 with shops on the ground floor, 4 without
        if style in (4, 5): fac = OLD[(hid >> 3) % len(OLD)]
        if MUNOT.contains(cpt):
            style = 7; fac = (206, 186, 150)
        elif art in ('Sakrales Gebaeude', 'Sakraler Turm') or ALLER.contains(cpt):
            style = 8; fac = (226, 212, 186)
        elif art == 'Turm':
            style = 9; fac = (222, 206, 178)
        if r['EGID'] in BAHNHOF:
            style = 10; fac = (232, 222, 198)
        if r['EGID'] in TOWERS or (foot is not None and not foot.is_empty and foot.buffer(.8).contains(FRONWAG)):
            style = 9; fac = (226, 208, 176)
        if foot is not None and not foot.is_empty and any(foot.buffer(1.5).contains(fp) for fp in FRESCO):
            style = 13; fac = (226, 196, 150)
        if r['EGID'] in GUETERHOF:
            style = 10; fac = (236, 214, 176)
        if BBC.contains(cpt):
            style = 12; fac = (205, 212, 220)
        if r['EGID'] in IWC:
            style = 11; fac = (244, 241, 234)
        roofc = ROOF_FLAT[hid % len(ROOF_FLAT)] if flatroof else ROOF_TILE[(hid >> 4) % len(ROOF_TILE)]
        jit = ((hid >> 8) % 21) - 10
        fac = tuple(max(0, min(255, v + jit + (((hid >> (13 + 3 * i)) % 7) - 3 if style in (4, 5) else 0))) for i, v in enumerate(fac))
        # window grid fitted to every wall: whole number of axes between the corners, whole storeys up to the eaves
        walls = {}; out_ = {}
        if style in CELL:
            for t, n in zip(T, nrm):
                if abs(n[2]) > .3: continue
                hl = math.hypot(n[0], n[1]); hx, hy = n[0] / hl, n[1] / hl; k = (round(math.atan2(hy, hx) / .06), round(((t[0, 0] - cx) * hx + (t[0, 1] - cy) * hy) / .4))
                out_[k] = (hx, hy); L = walls.setdefault(k, []); L += [((p[0] - cx) * -hy + (p[1] - cy) * hx, p[2] - ground) for p in t]
            sx, sy = CELL[style]
            for k, L in walls.items():
                a = np.array(L); u0, u1 = a[:, 0].min(), a[:, 0].max(); W = u1 - u0; m = max(.3, W * .06)
                hx, hy = out_[k]; d = k[1] * .4 + .8; gs = [ground_at(cx + hx * d - hy * u, cy + hy * d + hx * u) for u in (u0 + W * .15, (u0 + u1) / 2, u1 - W * .15)]
                gz = min(max(0., sorted(gs)[1] - ground), a[:, 1].max() - 2.) if None not in gs and style != 6 else 0.; gz = max(0., gz); a[:, 1] -= gz      # storeys start at the pavement, not at the cellar floor
                top = min(a[a[:, 0] < u0 + m][:, 1].max(), a[a[:, 0] > u1 - m][:, 1].max()); nx = int(round(W / sx)) if W > .72 * sx else 0; ny = max(1, round((top - .2) / sy)) if top > 2.6 else 0
                fy = ny * sy / (top - .2) if ny else 1.; walls[k] = (u0, nx * sx / W if nx else .1, sx * (hid % 23 + k[0] % 7), min(1.28, max(.78, fy)), gz)
                if style in (4, 5, 13) and nx and ny: FRONT.append([round(v, 2) for v in (cx + hx * k[1] * .4 - hy * u0, cy + hy * k[1] * .4 + hx * u0, -hy, hx, W / nx, sy / walls[k][3], ground + gz)] + [nx, ny, style, hid % 1024])
        for t, n in zip(T, nrm):
            if n[2] < -0.5:
                continue
            if n[2] > 0.3:  # roof
                col = (*roofc, 255)
                uvs = [((p[0] - cx), (p[1] - cy)) for p in t]
            else:
                hn = np.array([n[0], n[1]]); hl = np.linalg.norm(hn)
                tg = np.array([-hn[1], hn[0]]) / hl if hl > 1e-6 else np.array([1.0, 0])
                col = (*fac, style)
                uvs = [(float((p[0] - cx) * tg[0] + (p[1] - cy) * tg[1]), float(p[2] - ground)) for p in t]
                w_ = walls.get((round(math.atan2(tg[0] * -1, tg[1]) / .06), round(((t[0, 0] - cx) * tg[1] - (t[0, 1] - cy) * tg[0]) / .4))) if walls else None
                if w_: uvs = [((u - w_[0]) * w_[1] + w_[2], (v - w_[4]) * w_[3]) for u, v in uvs]
            for p, uv in zip(t, uvs):
                I.append(vid(p, uv, col))
        if foot is not None and not foot.is_empty:
            geoms = foot.geoms if hasattr(foot, 'geoms') else [foot]
            for g in geoms:
                g = g.simplify(0.25)
                for ring in [g.exterior] + list(g.interiors):
                    cs = list(ring.coords)
                    for a, b in zip(cs[:-1], cs[1:]):
                        segs.append([(a[0] - cx) * Q, (a[1] - cy) * Q, (b[0] - cx) * Q, (b[1] - cy) * Q])
    P = np.array(P, '<i2'); U = np.array(U, '<i2'); C = np.array(C, 'u1'); I = np.array(I)
    nv, ni = len(P), len(I)
    idx = I.astype('<u2' if nv < 65536 else '<u4')
    S = np.round(np.array(segs, 'f8')).astype('<i2') if segs else np.zeros((0, 4), '<i2')
    name = f'{te}_{tn}'
    with open(f'{OUT}/b_{name}.bin', 'wb') as fo:
        fo.write(np.array([nv, ni, len(S), 0], '<u4').tobytes())
        fo.write(P.tobytes()); fo.write(U.tobytes()); fo.write(C.tobytes()); fo.write(S.tobytes())
        fo.write(idx.tobytes())
    stats[name] = {'b': len(blds), 'v': nv, 't': ni // 3}
    print(name, stats[name], flush=True)
json.dump(stats, open(f'{OUT}/building_tiles.json', 'w'))

json.dump(FRONT, open('work/fronts_raw.json', 'w')); print('fronts', len(FRONT))
