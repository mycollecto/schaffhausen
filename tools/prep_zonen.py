"""Gassen der Altstadt mit Verkehrsbeschränkung -> data/zonen.json. Quelle: swissTLM3D (© swisstopo), Attribut verkehrsbeschraenkung.
v = Strecken mit Beschränkung, f = frei befahrbare Strecken im selben Gebiet (zur Abgrenzung), je [x0,z0,x1,z1] in Metern.
Aufruf: python3 tools/prep_zonen.py /pfad/tlm.gpkg"""
import json, sys, shapely
from pyogrio import raw
B = (2689480, 1283280, 2690200, 1283950); m, _, g, fl = raw.read(sys.argv[1], layer='str', bbox=B); N = list(m['fields']); V, F = [], []
for i, w in enumerate(g):
    a = {x: fl[j][i] for j, x in enumerate(N)}; art = str(a['objektart']); zu = a['verkehrsbeschraenkung'] == 'Allgemeine Verkehrsbeschraenkung'
    if art in ('1m Weg', 'Verbindung', 'Autostrasse') or 'nterf' in str(a['strassenname']) or art == '2m Weg' and not a['strassenname']: continue
    if str(a['kunstbaute']).lower().startswith(('tunnel', 'unterf', 'treppe')) or not zu and art == '2m Weg': continue
    l = shapely.force_2d(shapely.from_wkb(w)).simplify(.4)
    for q in getattr(l, 'geoms', [l]):
        p = [(round(x - 2689500, 1), round(1283500 - y, 1)) for x, y in q.coords]
        for s, t in zip(p, p[1:]): (V if zu else F).append([*s, *t])
json.dump({'v': V, 'f': F}, open('data/zonen.json', 'w'), separators=(',', ':')); print(len(V), len(F))
