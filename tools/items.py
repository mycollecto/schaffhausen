import json, sys, urllib.request, shapely
from pyproj import Transformer
from shapely import wkt

area = wkt.loads(open(sys.argv[1] if len(sys.argv)>1 else 'work/area.wkt').read())
tr = Transformer.from_crs(2056, 4326, always_xy=True)
x0, y0, x1, y1 = area.bounds
lo0, la0 = tr.transform(x0, y0); lo1, la1 = tr.transform(x1, y1)
B = "https://data.geo.admin.ch/api/stac/v0.9/collections"

def items(c):
    url = f"{B}/{c}/items?bbox={lo0},{la0},{lo1},{la1}&limit=100"
    out = []
    while url:
        d = json.load(urllib.request.urlopen(url))
        out += d['features']
        url = next((l['href'] for l in d.get('links', []) if l['rel'] == 'next'), None)
    return out

res = {}
for c in ['ch.swisstopo.swissbuildings3d_3_0', 'ch.swisstopo.swissalti3d', 'ch.swisstopo.swissimage-dop10']:
    fs = items(c)
    latest = {}
    for f in fs:
        key = f['id'].split('_')[-1]
        if key not in latest or f['properties']['datetime'] > latest[key]['properties']['datetime']:
            latest[key] = f
    sel = []
    for k, f in sorted(latest.items()):
        g = shapely.geometry.shape(f['geometry'])
        sel.append({'id': f['id'], 'key': k, 'bbox': f['bbox'], 'assets': {a: v['href'] for a, v in f['assets'].items()}})
    res[c] = sel
    print(c, len(fs), 'items ->', len(sel), 'tiles', file=sys.stderr)
json.dump(res, open('work/items.json', 'w'), indent=1)
