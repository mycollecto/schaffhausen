"""Schliesst die Lücken der Rheinfläche zwischen Paradies und Büsingen (x 3163 bis 3500 und 4131 bis 4500) mit swissTLM3D: python3 tools/prep_schiff_wasser.py <SWISSTLM3D.gpkg>
Einmal ausführen (hängt an data/water.bgz und data/world.json an). Spiegel: linear zwischen den vorhandenen Flächen, damit keine Stufe entsteht."""
import sys, json, gzip, numpy as np, shapely
from pyogrio import raw
E0, N0 = 2689500, 1283500; X0, X1 = 3100, 4620
m, _, g, f = raw.read(sys.argv[1], layer='tlm_bb_bodenbedeckung', bbox=(E0 + X0, N0 - 1500, E0 + X1, N0 + 300), columns=['objektart'])
G = shapely.from_wkb(g); print({str(k): int(n) for k, n in zip(*np.unique(f[0].astype(str), return_counts=True))})
R = max((shapely.force_2d(q) for q, a in zip(G, f[0]) if str(a) in ('5', '10', 'Fliessgewaesser', 'Stehende Gewaesser')), key=lambda q: q.area); R = shapely.make_valid(R)
w0 = np.frombuffer(gzip.open('data/water.bgz').read(), '<f4').reshape(-1, 3, 3); k = (w0[:, :, 0].max(1) > X0 - 100) & (w0[:, :, 0].min(1) < X1 + 200) & (w0[:, :, 2].min(1) > -300) & (w0[:, :, 2].max(1) < 1500)
alt = shapely.union_all([shapely.Polygon([(p[0] + E0, N0 - p[2]) for p in t]).buffer(.02) for t in w0[k]]); c = R.intersection(shapely.box(E0 + X0, N0 - 1500, E0 + X1, N0 + 300)).difference(alt.buffer(.1))
c = shapely.union_all([q for q in getattr(c, 'geoms', [c]) if q.area > 400]); print('Fehlende Fläche', round(c.area), 'm²', [tuple(round(v) for v in (q.bounds[0] - E0, N0 - q.bounds[3], q.bounds[2] - E0, N0 - q.bounds[1])) for q in getattr(c, 'geoms', [c])])
# Stützstellen des Spiegels aus dem Bestand: Mittel nahe der Ränder
def lage(a, b): q = (w0[k][:, :, 0].mean(1) > a) & (w0[k][:, :, 0].mean(1) < b); return float(np.median(w0[k][q][:, :, 1]))
XS = [3163, 3500, 4131, 4500]; YS = [lage(3000, 3163), lage(3500, 3600), lage(3950, 4131), lage(4500, 4620)]; print('Spiegel', YS)
P = []; neu = []
for q in getattr(c, 'geoms', [c]):
    ring = lambda r: [[round(a - E0, 2), round(N0 - b, 2)] for a, b in list(r.coords)[:-1]]; s = q.buffer(.4, join_style='mitre').simplify(.4); neu.append([ring(s.exterior)] + [ring(i) for i in s.interiors if shapely.Polygon(i).area > 40])
    x0, y0, x1, y1 = q.bounds
    for a in np.arange(np.floor(x0 / 100) * 100, x1, 100):
        for d in np.arange(np.floor(y0 / 100) * 100, y1, 100):
            z = q.intersection(shapely.box(a, d, a + 100, d + 100))
            for u in getattr(z, 'geoms', [z]):
                if u.geom_type != 'Polygon' or u.area < .5: continue
                for t in shapely.constrained_delaunay_triangles(u.buffer(.15).simplify(.2)).geoms:
                    v = np.array(t.exterior.coords)[:3]
                    if (v[1][0] - v[0][0]) * (v[2][1] - v[0][1]) - (v[2][0] - v[0][0]) * (v[1][1] - v[0][1]) < 0: v = v[::-1]
                    P += [[p[0] - E0, float(np.interp(p[0] - E0, XS, YS)), N0 - p[1]] for p in v]
P = np.array(P, '<f4'); print('Dreiecke neu', len(P) // 3)
if '--schreiben' in sys.argv:
    W = json.load(open('data/world.json')); W['water'] += neu; json.dump(W, open('data/world.json', 'w'), separators=(',', ':'), ensure_ascii=False); open('data/water.bgz', 'wb').write(gzip.compress(np.concatenate([w0.reshape(-1, 3), P]).astype('<f4').tobytes(), 9, mtime=0))
