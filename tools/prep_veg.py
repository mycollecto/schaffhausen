"""Trees (with crown radius) and shrubs/hedges from the 1 m LFI vegetation height model; rewrites g_ tiles.
g_ layout: 251*251 uint16 heights | 'VEG2' | u32 nTrees | u32 nShrubs | trees nT*4 u16 (x dm, z dm, h dm, r dm) | shrubs nS*3 u16
x east from tile west edge, z south from tile north edge."""
import json, os, numpy as np, rasterio
from rasterio.windows import from_bounds
from numpy.lib.stride_tricks import sliding_window_view as swv
os.environ.setdefault('CURL_CA_BUNDLE', '/root/.ccr/ca-bundle.crt')
D = 'out/data'
VHM = '/vsicurl/https://data.geo.admin.ch/ch.bafu.landesforstinventar-vegetationshoehenmodell_lidar/landesforstinventar-vegetationshoehenmodell_lidar_2025/landesforstinventar-vegetationshoehenmodell_lidar_2025_2056.tif'
idx = json.load(open(f'{D}/index.json'))

def blur(a):
    k = np.array([1, 4, 6, 4, 1], 'f4'); k /= k.sum()
    p = np.pad(a, 2, mode='edge')
    a = sum(k[i] * p[:, i:i + a.shape[1]] for i in range(5))[2:-2, :] if False else None
    return None

def smooth(a):
    k = np.array([1, 4, 6, 4, 1], 'f4'); k /= k.sum()
    p = np.pad(a, ((0, 0), (2, 2)), mode='edge'); a1 = sum(k[i] * p[:, i:i + a.shape[1]] for i in range(5))
    p = np.pad(a1, ((2, 2), (0, 0)), mode='edge'); return sum(k[i] * p[i:i + a.shape[0], :] for i in range(5))

env = rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR', GDAL_HTTP_MULTIRANGE='YES', VSI_CACHE='TRUE', GDAL_HTTP_MAX_RETRY='4')
tot_t = tot_s = 0
with env, rasterio.open(VHM) as src:
    for t in idx['tiles']:
        tid = t['id']; e, n = map(int, tid.split('_'))
        b = (e * 1000, n * 1000, e * 1000 + 1000, n * 1000 + 1000)
        v = src.read(1, window=from_bounds(*b, src.transform), boundless=True, fill_value=0, out_shape=(1000, 1000)).astype('f4')
        v[~np.isfinite(v)] = 0; v[v < 0] = 0; v = np.minimum(v, 45)
        s = smooth(v)
        p = np.pad(s, 3)
        mx = swv(p, (7, 7)).max(axis=(2, 3))
        ys, xs = np.nonzero((s >= 3.5) & (s >= mx - 1e-4))
        order = np.argsort(-s[ys, xs]); ys, xs = ys[order], xs[order]
        taken = np.zeros_like(v, bool); trees = []
        rng = np.random.default_rng(e * 31 + n)
        for y, x in zip(ys, xs):
            if taken[y, x]: continue
            h = float(v[y, x] if v[y, x] > 0 else s[y, x])
            R = int(min(10, max(2, h * .45)))
            y0, y1, x0, x1 = max(0, y - R), min(1000, y + R + 1), max(0, x - R), min(1000, x + R + 1)
            win = v[y0:y1, x0:x1]
            yy, xx = np.mgrid[y0:y1, x0:x1]
            d2 = (yy - y) ** 2 + (xx - x) ** 2
            crown = (win > .5 * h) & (d2 <= R * R)
            r = float(np.sqrt(max(crown.sum(), 1) / np.pi))
            r = min(max(r, 1.2), h * .7)
            rr = max(1, int(r * .8)); taken[max(0, y - rr):y + rr + 1, max(0, x - rr):x + rr + 1] = True
            trees.append((x + .5 + rng.uniform(-.3, .3), y + .5 + rng.uniform(-.3, .3), h, r))
        # shrubs / hedges: low vegetation, sampled on a 2.5 m lattice, away from tree crowns
        low = (v > .7) & (v < 3.5) & ~taken
        lat = np.zeros_like(low); lat[1::5, 1::5] = True; lat[3::5, 3::5] = True
        sy, sx = np.nonzero(low & lat)
        if len(sy) > 7000:
            k = rng.choice(len(sy), 7000, replace=False); sy, sx = sy[k], sx[k]
        shr = np.column_stack([sx + .5, sy + .5, v[sy, sx]]) if len(sy) else np.zeros((0, 3))
        T = np.round(np.array(trees, 'f8').reshape(-1, 4) * 10).astype('<u2')
        S = np.round(shr * 10).astype('<u2')
        hb = open(f'{D}/h_{tid}.bin', 'rb').read()
        with open(f'{D}/g_{tid}.bin', 'wb') as fo:
            fo.write(hb); fo.write(b'VEG2'); fo.write(np.array([len(T), len(S)], '<u4').tobytes()); fo.write(T.tobytes()); fo.write(S.tobytes())
        tot_t += len(T); tot_s += len(S)
        print(tid, len(T), len(S), flush=True)
print('DONE', tot_t, tot_s)
