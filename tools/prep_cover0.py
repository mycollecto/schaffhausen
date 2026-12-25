"""Short link roads whose two ends both lie on tunnel ends belong to the tunnel -> work/cover.json (seed)."""
import json, numpy as np, shapely
from pyogrio import raw
m, _, g, fl = raw.read('work/tlm_sh.gpkg', layer='str'); n = list(m['fields']); G = shapely.from_wkb(g); kb, uu, oa = fl[n.index('kunstbaute')], fl[n.index('uuid')], fl[n.index('objektart')]
ends = {tuple(np.round(shapely.get_coordinates(x)[i]).astype(int)) for x, k in zip(G, kb) if (k or '').startswith('Tunnel') for i in (0, -1)}
out = [u for x, k, u, o in zip(G, kb, uu, oa) if not (k or '').startswith('Tunnel') and 'Weg' not in o and x.length < 60 and all(tuple(np.round(shapely.get_coordinates(x)[i]).astype(int)) in ends for i in (0, -1))]
print('tunnel links', out); json.dump(out, open('work/cover.json', 'w'))
