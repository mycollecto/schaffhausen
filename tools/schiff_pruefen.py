"""Prüft die Fahrlinie der MS Rhy City (data/schiff.json) rechnerisch: Rumpf 49.9 x 9.4 m alle 2 m gegen Ufer (Wasserflächen in data/world.json)
und gegen Brückenpfeiler, dazu Wasserhöhe entlang der Linie (data/water.bgz). Aufruf im Projektordner: python3 tools/schiff_pruefen.py [--schreiben]"""
import json, math, gzip, sys
import numpy as np
from shapely.geometry import Polygon, Point, box
from shapely.affinity import rotate, translate
from shapely.ops import unary_union
from shapely.prepared import prep
S = json.load(open('data/schiff.json')); w = json.load(open('data/world.json'))
def flaeche(p):
    r = [q for q in p if isinstance(q, list) and len(q) > 3]
    return Polygon(r[0], r[1:]).buffer(0) if r else None
# Massgebend ist das sichtbare Wasser (Dreiecke in water.bgz); world.json hat zwischen x 3040 und 4540 keine Rheinfläche
T = np.frombuffer(gzip.open('data/water.bgz').read(), '<f4').reshape(-1, 3, 3); K = [(x, z) for x, z in S['linie']]
def nah(t): c = t.mean(0); return min((c[0] - x) ** 2 + (c[2] - z) ** 2 for x, z in K) < 450 ** 2
T = [t for t in T if nah(t)]; W = unary_union([q for q in (Polygon(t[:, [0, 2]]) for t in T) if q.area > .01]).buffer(.05).buffer(-.05)
def cr(P, n=8):      # Catmull-Rom centripetal wie THREE.CatmullRomCurve3 (offen)
    P = [np.array(p, float) for p in P]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; O = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1:i + 3]; d = [max(1e-4, np.dot(b - a, b - a) ** .25) for a, b in ((p0, p1), (p1, p2), (p2, p3))]
        t1 = ((p1 - p0) / d[0] - (p2 - p0) / (d[0] + d[1]) + (p2 - p1) / d[1]) * d[1]; t2 = ((p2 - p1) / d[1] - (p3 - p1) / (d[1] + d[2]) + (p3 - p2) / d[2]) * d[1]
        m = max(4, int(np.linalg.norm(p2 - p1) / 2))
        for k in range(m): t = k / m; O.append(p1 + t1 * t + (-3 * p1 + 3 * p2 - 2 * t1 - t2) * t * t + (2 * p1 - 2 * p2 + t1 + t2) * t ** 3)
    O.append(P[-2]); return np.array(O)
L = cr(S['linie']); s = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]
# Pfeiler: Holzbrücke Diessenhofen (diessenhofen.js, HB und Felder), Bahn Hemishofen (stein.js), Strasse Hemishofen (world.json)
PF = []
def quer(a, b, u, lu, lw, n):
    d = np.subtract(b, a); l = np.hypot(*d); d = d / l; c = np.add(a, d * u); PF.append((n, translate(rotate(box(-lu, -lw, lu, lw), math.degrees(math.atan2(d[1], d[0])), origin=(0, 0)), *c)))
_l = math.hypot(30.8, 83.7); _u = (_l - 83.7) / 2 + 17.5; JO = [_u, _u + 17.6, _u + 34.8, _u + 50.0]
for u in JO: quer([9002, 474.9], [9032.8, 391.2], u, .9, 5.5, 'Holzbruecke %.0f' % u)
A, E = [15248.2, 2458.7], [15362.2, 2210.8]; dl = np.subtract(E, A) / np.hypot(*np.subtract(E, A))
for p in ([15277, 2399], [15306, 2335.5], [15334.5, 2272]): quer(A, E, float(np.dot(np.subtract(p, A), dl)), 3.8, 7, 'Bahn Hemishofen')
for b in w['bridges']:
    if b.get('pf') and 15000 < b['p'][0][0] < 15500:
        a = [b['p'][0][0], b['p'][0][2]]; e = [b['p'][-1][0], b['p'][-1][2]]
        for u, h, *_ in b['pf']: quer(a, e, u, 1.6, 4.5, 'Strasse Hemishofen')
R = W.boundary; mi = []; schlecht = []
for i in range(0, len(L), 1):
    a, b = L[max(0, i - 2)], L[min(len(L) - 1, i + 2)]; g = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); f = translate(rotate(box(-24.95, -4.7, 24.95, 4.7), g, origin=(0, 0)), *L[i])
    d = f.distance(R) if W.contains(f) else -f.difference(W).area; mi.append(d)
    for n, p in PF:
        q = f.distance(p)
        if q < 12: schlecht.append((round(s[i]), n, round(q, 2)))
mi = np.array(mi); C = np.array([t.mean(0) for t in T]); H = []
for m in range(0, int(s[-1]) + 100, 100): p = L[min(len(L) - 1, int(np.searchsorted(s, m)))]; k = np.argsort((C[:, 0] - p[0]) ** 2 + (C[:, 2] - p[1]) ** 2)[:3]; H.append(round(float(C[k, 1].mean()) + .35, 2))
print('Wasser je 100 m', H)
print('Länge m', round(s[-1]), '| kleinster Uferabstand des Rumpfs je 500 m (negativ = m² im Ufer):')
print([(int(k * 500), round(float(mi[(s >= k * 500) & (s < k * 500 + 500)].min()), 1)) for k in range(int(s[-1] // 500) + 1)])
B = {}
for m, n, q in schlecht: B[n] = min(B.get(n, (99, 0)), (q, m))
print('Pfeiler, kleinster Abstand m [bei m]:', B)
bad = [(round(float(s[i])), round(float(mi[i]), 1)) for i in range(len(L)) if mi[i] < 3]; print('unter 3 m Uferabstand:', bad[:6], '…', bad[-6:], len(bad))
for h in S['halte']:
    f = translate(rotate(box(-24.95, -4.7, 24.95, 4.7), math.degrees(math.atan2(h['r'][1], h['r'][0])), origin=(0, 0)), h['bx'], h['bz']); print('   Liegeplatz: Rumpf zu Ufer', round(f.distance(R), 2) if W.contains(f) else 'IM UFER %.1f m²' % f.difference(W).area)
    q = Point(h['x'], h['z']); k = int(np.argmin(np.hypot(*(L - [h['x'], h['z']]).T))); print('Halt', h['n'], 's', round(float(s[k])), 'Mitte zu Ufer', round(q.distance(R), 1), 'Rumpf zu Ufer', round(float(mi[k]), 1))
if '--schreiben' in sys.argv: S['wasser'] = H; json.dump(S, open('data/schiff.json', 'w'), ensure_ascii=False, separators=(',', ':'))
# Boote am Rheinfall (fahrt/boote.js): 14 x 3.3 m gegen Ufer und Felsblöcke
import re
q = open('fahrt/boote.js').read(); V = {k: (float(a), float(b)) for k, a, b in re.findall(r'(W|LAUF|FELS) = \{ x: (-?[\d.]+), z: ([\d.]+)', q)}
F = unary_union([Polygon(t[:, [0, 2]]).buffer(.05) for t in np.frombuffer(gzip.open('data/water.bgz').read(), '<f4').reshape(-1, 3, 3) if -1560 < t[0][0] < -1100 and 1900 < t[0][2] < 2300 and Polygon(t[:, [0, 2]]).area > .01] + [box(-1238, 1952, -1150, 2098)])
STEINE = [(-1177, 2007, 9, 13), (-1186, 2101, 17, 10.4), (-1214, 2122, 12, 8), (-1161, 1957, 15, 9)]
for n in ('ueber', 'runde', 'fels'):
    l = re.search(n + r': (\[\[.*?\]\])', q).group(1)
    for k, (x, z) in V.items(): l = l.replace(k + '.x + .3', str(x + .3)).replace(k + '.z + 6', str(z + 6)).replace(k + '.x', str(x)).replace(k + '.z', str(z))
    P = cr(json.loads(l)); m = (99, 0); st = (99, 0); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    for i in range(len(P)):
        a, b = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; f = translate(rotate(box(-7, -1.65, 7, 1.65), math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), origin=(0, 0)), *P[i]); m = min(m, (round(f.distance(F.boundary) if F.contains(f) else -f.difference(F).area, 1), round(d[i])))
        st = min(st, (round(min(f.distance(translate(rotate(Point(0, 0).buffer(1), 0), x, z).envelope.buffer(0)) - max(rx, rz) for x, z, rx, rz in STEINE), 1), round(d[i])))
    print('Rheinfall', n, 'Länge', round(d[-1]), 'kleinster Uferabstand [m, bei m]', m, 'zu Felsblöcken', st)
