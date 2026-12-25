"""Road polylines per 1-km tile from swissTLM3D for ribbon rendering."""
import os, json, numpy as np, shapely
from pyogrio import raw
from shapely import wkt

D = 'out/data'
idx = json.load(open(f'{D}/index.json'))
tiles = {t['id'] for t in idx['tiles']}
area = wkt.loads(open('work/area.wkt').read()).buffer(250)

def read(layer, where=None):
    m, f, g, flds = raw.read('work/tlm_sh.gpkg', layer=layer, where=where)
    names = list(m['fields'])
    return [(shapely.from_wkb(gg), {n: flds[i][j] for i, n in enumerate(names)}) for j, gg in enumerate(g)]

alt = shapely.union_all([g for g, a in read('sied', "name='Altstadt'")] + ([shapely.Polygon([(2689500 + x, 1283500 - z) for x, z in p]) for p in json.load(open('work/altstadt.json')).values()] if os.path.exists('work/altstadt.json') else [])).buffer(10)
_fp=raw.read('work/tlm_sh.gpkg',layer='fp',columns=[])[2]; _G=shapely.force_2d(shapely.from_wkb(_fp)); BT=shapely.STRtree(_G)

W = {'10m Strasse': 10, '8m Strasse': 8, '6m Strasse': 6.5, '4m Strasse': 4.6, '3m Strasse': 3.4, '2m Weg': 2.0,
     'Autostrasse': 11, 'Verbindung': 6.5, 'Einfahrt': 6, 'Ausfahrt': 6, 'Zufahrt': 4.5, 'Dienstzufahrt': 4.5, 'Platz': 9, 'Raststaette': 6}
def tab(l):
    m, f, g, fl = raw.read('work/tlm_sh.gpkg', layer=l, read_geometry=False)
    nn = list(m['fields']); return [{k: fl[i][j] for i, k in enumerate(nn)} for j in range(len(fl[0]))]
_Z=np.load('work/namen.npz'); _names=dict(zip(_Z['u'].tolist(),_Z['v'].tolist())); LINK={x:_names[y] for x,y in zip(_Z['a'].tolist(),_Z['b'].tolist()) if y in _names}
NAMES = []; NIDX = {}
def nid(nm):
    if not nm: return -1
    if nm not in NIDX: NIDX[nm] = len(NAMES); NAMES.append(nm)
    return NIDX[nm]
# where a road passes under another road, the upper one needs a real deck
S_ = [(g, a) for g, a in read('str') if a['objektart'] in W and a['objektart'] != '2m Weg']; F_ = [shapely.force_2d(g) for g, _ in S_]; TR = shapely.STRtree(F_)
def carw(a): return 6.0 if a['objektart'] == '4m Strasse' and a['verkehrsbedeutung'] in ('Durchgangsstrasse', 'Verbindungsstrasse') else W[a['objektart']]
DECK = {}; decks = []
for i, (g, a) in enumerate(S_):
    if 'Unterfuehrung' not in (a['kunstbaute'] or ''): continue
    for j in TR.query(F_[i], predicate='crosses'):
        kb = S_[j][1]['kunstbaute'] or ''
        if j == i or 'Bruecke' in kb or 'Unterf' in kb or kb.startswith('Tunnel'): continue
        q = F_[i].intersection(F_[j]); q = q if q.geom_type == 'Point' else q.representative_point(); s0 = F_[j].project(q); r = 7 + carw(a) / 2; a0, a1 = max(0, s0 - r), min(F_[j].length, s0 + r)
        DECK.setdefault(S_[j][1]['uuid'], []).append((a0, a1)); c = shapely.get_coordinates(S_[j][0], include_z=True); cs = np.r_[0, np.cumsum(np.hypot(*np.diff(c[:, :2], axis=0).T))]
        k = max(2, int((a1 - a0) / 5) + 1); pts = [[float(np.interp(t, cs, c[:, m])) for m in range(3)] for t in np.linspace(a0, a1, k)]
        E0, N0 = idx['origin']; decks.append({'w': carw(S_[j][1]), 'p': [[round(x - E0, 2), round(z - 380, 2), round(N0 - y, 2)] for x, y, z in pts], 'k': 'UF'})
import os
COVER = set(json.load(open('work/cover.json'))) if os.path.exists('work/cover.json') else set()
json.dump({'deck': DECK, 'decks': decks}, open('work/under.json', 'w')); print('decks over underpasses', len(decks))
def zat(geom, x, y):
    c = shapely.get_coordinates(geom, include_z=True); cs = np.r_[0, np.cumsum(np.hypot(*np.diff(c[:, :2], axis=0).T))]; return float(np.interp(shapely.force_2d(geom).project(shapely.Point(x, y)), cs, c[:, 2]))
out = {}
n = 0
for geom, a in read('str'):
    oa = a['objektart']
    if oa not in W: continue
    kb = a['kunstbaute'] or ''
    if a['uuid'] in COVER: continue
    if 'Bruecke' in kb or kb.startswith('Tunnel') or kb == 'Steg' or 'Treppe' in kb: continue
    g2 = shapely.force_2d(geom)
    from shapely.ops import substring
    for a0, a1 in DECK.get(a['uuid'], []): g2 = g2.difference(substring(shapely.force_2d(geom), a0, a1).buffer(.05, cap_style='flat'))
    if g2.is_empty: continue
    if not area.intersects(g2): continue
    w = W[oa]
    if oa == '4m Strasse' and a['verkehrsbedeutung'] in ('Durchgangsstrasse', 'Verbindungsstrasse'): w = 6.0   # main routes always get a marked two-lane road
    if oa == '2m Weg': typ = 2
    elif oa == 'Autostrasse': typ = 3
    elif oa == 'Platz': typ = 1
    elif alt.contains(g2.centroid): typ = 4                       # Altstadt street: asphalt with cobbled edges
    else: typ = 0
    side = 1 if typ == 0 and w >= 4 and len(BT.query(g2, predicate='dwithin', distance=28)) > 0 else 0
    for te in range(int(g2.bounds[0] // 1000), int(g2.bounds[2] // 1000) + 1):
        for tn in range(int(g2.bounds[1] // 1000), int(g2.bounds[3] // 1000) + 1):
            tid = f'{te}_{tn}'
            if tid not in tiles: continue
            part = g2.intersection(shapely.box(te * 1000, tn * 1000, te * 1000 + 1000, tn * 1000 + 1000))
            if part.is_empty: continue
            cx, cy = te * 1000 + 500, tn * 1000 + 500
            for ln in (part.geoms if hasattr(part, 'geoms') else [part]):
                if ln.geom_type != 'LineString' or ln.length < 1: continue
                ln = ln.simplify(0.3)
                cs = np.array(ln.coords)
                # x east, z south (dm) relative tile centre
                flat = np.round(np.column_stack([(cs[:, 0] - cx) * 10, -(cs[:, 1] - cy) * 10])).astype(int).ravel().tolist()
                out.setdefault(tid, []).append([typ, int(w * 10), side, flat, nid(LINK.get(a['uuid'].split('|')[0])), [round(zat(geom, *cs[0]) - 380, 1), round(zat(geom, *cs[-1]) - 380, 1)]]); n += 1
out['_names'] = NAMES
json.dump(out, open(f'{D}/roads.json', 'w'), separators=(',', ':'))
print('road pieces', n)
