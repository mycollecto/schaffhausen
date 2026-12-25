"""Water mesh, bridge decks, quarter names from swissTLM3D (city extract)."""
import json, sys, numpy as np, shapely, pyogrio
from pyogrio import raw
from shapely import wkt

D = 'out/data'
idx = json.load(open(f'{D}/index.json'))
E0, N0 = idx['origin']; H0 = 380
area = wkt.loads(open('work/area.wkt').read())
areaB = area.buffer(250)
HT = {}
def hts(e, n):
    k = (e, n)
    if k not in HT:
        try: HT[k] = np.fromfile(f'{D}/h_{e}_{n}.bin', '<u2').reshape(251, 251) / 50 + 300
        except FileNotFoundError: HT[k] = None
    return HT[k]
def H(E, N):
    e, n = int(E // 1000), int(N // 1000); a = hts(e, n)
    if a is None: return None
    x = (E - e * 1000) / 4; z = (n * 1000 + 1000 - N) / 4
    c, r = min(249, int(x)), min(249, int(z)); u, v = x - c, z - r
    return (a[r, c] * (1 - u) * (1 - v) + a[r, c + 1] * u * (1 - v) + a[r + 1, c] * (1 - u) * v + a[r + 1, c + 1] * u * v)

def read(layer, where=None):
    m, f, g, flds = raw.read('work/tlm_sh.gpkg', layer=layer, where=where)
    names = list(m['fields'])
    return [(shapely.force_2d(shapely.from_wkb(gg)), {n: flds[i][j] for i, n in enumerate(names)}) for j, gg in enumerate(g)]

W = lambda E, N: [round(E - E0, 2), round(N0 - N, 2)]

# --- water ---
water = [g for g, a in read('bb', "objektart in ('Fliessgewaesser','Stehende Gewaesser')")]
wu = shapely.union_all(water).intersection(areaB)
pos, tris, polys = [], [], []
shapely.prepare(wu)
_off = np.array([(dx, dy) for dx in range(-14, 15, 4) for dy in range(-14, 15, 4)], 'f8')
_hc = {}
def HW(E, N):  # robust water level: low percentile of DTM inside the water body within ~14 m
    k = (round(E, 1), round(N, 1))
    if k in _hc: return _hc[k]
    pts = _off + (E, N)
    inside = shapely.contains_xy(wu, pts[:, 0], pts[:, 1])
    hs = [H(x, y) for (x, y), ok in zip(pts, inside) if ok]
    hs = [h for h in hs if h is not None]
    v = float(np.percentile(hs, 65)) if len(hs) >= 4 else H(E, N)
    _hc[k] = v; return v
CELL = 20
x0, y0, x1, y1 = wu.bounds
for gx in np.arange(np.floor(x0 / CELL) * CELL, x1, CELL):
    for gy in np.arange(np.floor(y0 / CELL) * CELL, y1, CELL):
        piece = wu.intersection(shapely.box(gx, gy, gx + CELL, gy + CELL))
        if piece.is_empty: continue
        for tri in shapely.constrained_delaunay_triangles(piece).geoms if hasattr(shapely, 'constrained_delaunay_triangles') else shapely.delaunay_triangles(piece).geoms:
            if not piece.buffer(1e-6).contains(tri.centroid): continue
            cs = list(tri.exterior.coords)[:3]
            hh = [HW(E, N) for E, N in cs]
            if any(v is None for v in hh): continue
            for (E, N), hv in zip(cs, hh): pos.append([E - E0, hv - H0, N0 - N])
# smooth water level: use median height per 20 m cell neighbourhood to avoid DTM bumps
P = np.array(pos, 'f4').reshape(-1, 3)
print('water tris', len(P) // 3)
wpolys = []
for g in (wu.geoms if hasattr(wu, 'geoms') else [wu]):
    g = g.simplify(1.5)
    if g.area < 200: continue
    wpolys.append([[W(*c) for c in g.exterior.coords]] + [[W(*c) for c in r.coords] for r in g.interiors])

# --- bridges ---
WID = {'10m Strasse': 10, '8m Strasse': 8, '6m Strasse': 6, '4m Strasse': 4.5, '3m Strasse': 3.5, '2m Weg': 2.2, '1m Weg': 1.4, 'Autostrasse': 11, 'Verbindung': 6, 'Einfahrt': 6, 'Ausfahrt': 6, 'Platz': 8}
m, f, g, flds = raw.read('work/tlm_sh.gpkg', layer='str', where="kunstbaute like 'Bruecke%'")
names = list(m['fields'])
bridges = []
for j, gg in enumerate(g):
    a = {n: flds[i][j] for i, n in enumerate(names)}
    geom = shapely.from_wkb(gg)
    if not areaB.intersects(geom): continue
    lines = geom.geoms if hasattr(geom, 'geoms') else [geom]
    for ln in lines:
        cs = np.array(ln.coords)
        if cs.shape[1] < 3: continue
        # densify to ~8 m
        L = shapely.LineString(cs)
        n = max(2, int(L.length / 8) + 1)
        pts = [L.interpolate(t, normalized=True) for t in np.linspace(0, 1, n)]
        pts = [[p.x - E0, p.z - H0 if p.has_z else 0, N0 - p.y] for p in pts]
        bridges.append({'w': WID.get(a['objektart'], 5), 'p': [[round(v, 2) for v in q] for q in pts], 'k': a['kunstbaute']})
print('bridges', len(bridges))

# --- names ---
areas = []
for gpoly, a in read('sied'):
    if a['objektart'] not in ('Quartier', 'Quartierteil', 'Ort'): continue
    if not areaB.intersects(gpoly): continue
    nm = a['name'].split(' | ')[0]
    for gg in (gpoly.geoms if hasattr(gpoly, 'geoms') else [gpoly]):
        gg = gg.simplify(4)
        areas.append({'n': nm, 'k': a['objektart'], 'a': round(gg.area), 'p': [W(*c) for c in gg.exterior.coords]})
areas.sort(key=lambda r: r['a'])
print('areas', len(areas))

# spawn: a 6-8 m road point closest to Fronwagplatz-ish altstadt centre that is in the city
roads = read('str', "objektart in ('8m Strasse','10m Strasse')")
alt = next(gp for gp, a in read('sied', "name='Altstadt'"))
target = alt.centroid
best = None
for gl, a in roads:
    if a['kunstbaute'] and 'Bruecke' in a['kunstbaute'] or (a['kunstbaute'] or '').startswith(('Tunnel','Gedeckt','Galerie')): continue
    d = gl.distance(target)
    if best is None or d < best[0]: best = (d, gl)
gl = best[1]
p = gl.interpolate(gl.project(target)); q = gl.interpolate(min(gl.length, gl.project(target) + 5))
yaw = float(np.arctan2(q.x - p.x, -(q.y - p.y)))  # forward = (sin yaw, cos yaw) in (x east, z south)
print('spawn', p, yaw)

# --- landmarks ---
rb = shapely.union_all([g for g, a in read('frei', "name='Rhybadi'")])
rb = rb.geoms[0] if hasattr(rb, 'geoms') else rb
rb = rb.simplify(.5)
lm = {'rhybadi': [W(*c) for c in rb.exterior.coords], 'rhybadiY': round(H(rb.centroid.x, rb.centroid.y) - H0, 2),
      'mohren': W(2689694, 1283598) + [round(H(2689694, 1283598) - H0, 2)]}
open(f'{D}/water.bin', 'wb').write(P.astype('<f4').tobytes())
json.dump({'water': wpolys, 'bridges': bridges, 'areas': areas, 'lm': lm}, open(f'{D}/world.json', 'w'), separators=(',', ':'))
idx['spawn'] = [round(p.x, 1), round(p.y, 1)]; idx['spawnYaw'] = round(yaw, 3)
json.dump(idx, open(f'{D}/index.json', 'w'))
