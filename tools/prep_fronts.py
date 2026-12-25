"""Old-town house fronts that face a street -> world.json 'fr': [x, z, tx, tz, y, cell width, storey height, axes, storeys, style, hash] ."""
import json, sys, numpy as np, shapely
E0, N0 = json.load(open('out/data/index.json'))['origin']; F = json.load(open('work/fronts_raw.json')); RJ = json.load(open('out/data/roads.json')); L = []
for t in ('2689_1283', '2690_1283', '2689_1284', '2690_1284'):
    te, tn = map(int, t.split('_')); ox = te * 1000 + 500 - E0; oz = N0 - (tn * 1000 + 500)
    for r in RJ.get(t, []): L.append(shapely.LineString(np.array(r[3], float).reshape(-1, 2) / 10 + [ox, oz]))
RT = shapely.STRtree(L); W = []
for f in F: x, z = f[0] - E0, N0 - f[1]; W.append(shapely.LineString([(x, z), (x + f[2] * f[4] * f[7], z - f[3] * f[4] * f[7])]))
WT = shapely.STRtree(W); out = []
for i, f in enumerate(F):
    x, z, tx, tz = f[0] - E0, N0 - f[1], f[2], -f[3]; w = f[4] * f[7]; n = np.array([-tz, tx]); c = np.array([x + tx * w / 2, z + tz * w / 2]) + n * .6; P = shapely.Point(c)
    if w < 4: continue
    r = L[RT.nearest(P)]; q = np.array(r.interpolate(r.project(P)).coords[0]); d = q - c; l = np.hypot(*d)
    if l > 11 or (l > .5 and d @ n / l < .3): continue
    if any(j != i and W[j].crosses(shapely.LineString([c, q])) for j in WT.query(shapely.LineString([c, q]))): continue
    out.append([round(x, 2), round(z, 2), tx, round(tz, 2), round(f[6] - 380, 2), f[4], f[5], f[7], f[8], f[9], f[10]])
D = json.load(open(sys.argv[1])); D['fr'] = out
from pyogrio import raw
m, _, g, fl = raw.read('work/tlm_sh.gpkg', layer='nutz'); oa = fl[list(m['fields']).index('objektart')]     # vineyards
D['vin'] = [[[round(x - E0, 1), round(N0 - y, 1)] for x, y in shapely.get_coordinates(q.simplify(1.))] for a, w in zip(oa, g) if a == 'Reben' for q in shapely.get_parts(shapely.force_2d(shapely.from_wkb(w)))]
print('vineyards', len(D['vin'])); json.dump(D, open(sys.argv[1], 'w'), separators=(',', ':')); print('street fronts', len(out), 'of', len(F))
