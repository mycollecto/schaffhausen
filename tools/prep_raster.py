"""Per 1-km tile: terrain heights (4 m grid, uint16), ortho JPEG, tree points from VHM."""
import json, os, sys, numpy as np, rasterio, shapely
from rasterio.enums import Resampling
from rasterio.windows import from_bounds
from shapely import wkt
from PIL import Image

os.environ.setdefault('CURL_CA_BUNDLE', '/root/.ccr/ca-bundle.crt')
OUT = 'out/data'
os.makedirs(OUT, exist_ok=True)
area = wkt.loads(open(sys.argv[1]).read()).buffer(250)
items = json.load(open('work/items.json'))
ORTHO_PX = int(sys.argv[2]) if len(sys.argv) > 2 else 1024
GRID = 251  # 4 m spacing incl. shared edge

def tiles():
    x0, y0, x1, y1 = area.bounds
    for e in range(int(x0 // 1000), int(x1 // 1000) + 1):
        for n in range(int(y0 // 1000), int(y1 // 1000) + 1):
            if area.intersects(shapely.box(e * 1000, n * 1000, e * 1000 + 1000, n * 1000 + 1000)):
                yield e, n

alti = {f['key']: f for f in items['ch.swisstopo.swissalti3d']}
orth = {f['key']: f for f in items['ch.swisstopo.swissimage-dop10']}
VHM = '/vsicurl/https://data.geo.admin.ch/ch.bafu.landesforstinventar-vegetationshoehenmodell_lidar/landesforstinventar-vegetationshoehenmodell_lidar_2025/landesforstinventar-vegetationshoehenmodell_lidar_2025_2056.tif'

def href(f, part):
    return '/vsicurl/' + next(v for k, v in f['assets'].items() if part in k)

done = []
env = rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR', GDAL_HTTP_MULTIRANGE='YES', VSI_CACHE='TRUE')
with env, rasterio.open(VHM) as vhm:
    for e, n in tiles():
        key = f'{e}-{n}'
        name = f'{e}_{n}'
        if key not in alti or key not in orth:
            print('skip', key); continue
        b = (e * 1000, n * 1000, e * 1000 + 1000, n * 1000 + 1000)
        hp = f'{OUT}/h_{name}.bin'
        if not os.path.exists(hp):
            with rasterio.open(href(alti[key], '_2_2056')) as src:
                # sample point grid at 4 m incl. both edges: pixel centres are at 1,3,...; read 2 m raster padded
                a = src.read(1, window=from_bounds(*b, src.transform), boundless=True, fill_value=np.nan, out_shape=(500, 500)).astype('f8')
            # node grid: average of neighbouring pixels -> nodes at multiples of 4 m
            pad = np.pad(a, 1, mode='edge')
            nodes = 0.25 * (pad[:-1, :-1] + pad[1:, :-1] + pad[:-1, 1:] + pad[1:, 1:])  # 501x501 nodes at 2 m (row0 = north)
            g = nodes[::2, ::2]  # 251x251 at 4 m
            q = np.clip(np.round((g - 300) * 50), 0, 65535).astype('<u2')
            q.tofile(hp)
        op = f'{OUT}/o_{name}.jpg'
        if not os.path.exists(op):
            with rasterio.open(href(orth[key], '_0.1_')) as src:
                rgb = src.read([1, 2, 3], window=from_bounds(*b, src.transform), out_shape=(3, ORTHO_PX, ORTHO_PX), resampling=Resampling.average)
            Image.fromarray(np.moveaxis(rgb, 0, -1)).save(op, quality=80, optimize=False)
        tp = f'{OUT}/t_{name}.bin'
        if not os.path.exists(tp):
            v = vhm.read(1, window=from_bounds(*b, vhm.transform), boundless=True, fill_value=0, out_shape=(500, 500)).astype('f4')  # 2 m
            v[~np.isfinite(v)] = 0
            pts = []
            # local maxima in 5x5 (10 m) windows above 3 m
            from numpy.lib.stride_tricks import sliding_window_view
            p = np.pad(v, 2)
            mx = sliding_window_view(p, (5, 5)).max(axis=(2, 3))
            ys, xs = np.nonzero((v >= 3) & (v >= mx))
            rng = np.random.default_rng(e * 7 + n)
            for y, x in zip(ys, xs):
                pts.append((x * 2 + 1 + rng.uniform(-.8, .8), y * 2 + 1 + rng.uniform(-.8, .8), min(v[y, x], 40)))
            arr = np.array(pts, dtype='f4').reshape(-1, 3)
            # x east from tile west edge, y south from tile north edge, height m -> uint16 decimetres
            out = np.round(arr * 10).astype('<u2')
            out.tofile(tp)
        done.append(name)
        print(name, flush=True)
json.dump(done, open(f'{OUT}/raster_tiles.json', 'w'))
