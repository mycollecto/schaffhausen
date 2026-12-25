"""Higher-resolution ortho levels per 1-km tile: o2 (2048 px, ~0.5 m) all tiles, o4 (4096 px, ~0.25 m) tiles with buildings."""
import json, os, numpy as np, rasterio
from rasterio.enums import Resampling
from rasterio.windows import from_bounds
from PIL import Image
os.environ.setdefault('CURL_CA_BUNDLE', '/root/.ccr/ca-bundle.crt')
D = 'out/data'
items = {f['key']: f for f in json.load(open('work/items.json'))['ch.swisstopo.swissimage-dop10']}
idx = json.load(open(f'{D}/index.json'))
env = rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR', GDAL_HTTP_MULTIRANGE='YES', VSI_CACHE='TRUE', GDAL_HTTP_MAX_RETRY='4', GDAL_HTTP_RETRY_DELAY='2')
with env:
    for t in idx['tiles']:
        e, n = map(int, t['id'].split('_'))
        f = items[f'{e}-{n}']
        href = '/vsicurl/' + next(v for k, v in f['assets'].items() if '_0.1_' in k)
        b = (e * 1000, n * 1000, e * 1000 + 1000, n * 1000 + 1000)
        jobs = [('o2', 2048)] + ([('o4', 4096)] if t['b'] else [])
        for name, px in jobs:
            op = f"{D}/{name}_{t['id']}.jpg"
            if os.path.exists(op): continue
            with rasterio.open(href) as src:
                rgb = src.read([1, 2, 3], window=from_bounds(*b, src.transform), out_shape=(3, px, px), resampling=Resampling.average)
            Image.fromarray(np.moveaxis(rgb, 0, -1)).save(op + '.tmp.jpg', quality=82)
            os.replace(op + '.tmp.jpg', op)
        print(t['id'], flush=True)
print('DONE')
