"""Wasserspiegel des Rheins oberhalb Paradies auf die Lasermessung bringen (swissALTI3D misst den Wasserspiegel; die Höhen aus swissTLM3D sind Uferhöhen und lagen 0.3 bis 0.9 m zu hoch).
Einmal nach prep_schiff_wasser.py ausführen: python3 tools/prep_schiff_spiegel.py --schreiben
Folge: Der Steg in Stein liegt nicht mehr unter Wasser, das Schiff passt unter die Holzbrücke Diessenhofen."""
import sys, json, gzip, math, numpy as np
from scipy.spatial import cKDTree
S = json.load(open('data/schiff.json')); L = np.array(S['linie']); D = {}; seg = np.hypot(*np.diff(L, axis=0).T); s = np.r_[0, np.cumsum(seg)]
def hAt(x, z):
    E, N = x + 2689500, 1283500 - z; te, tn = int(E // 1000), int(N // 1000); k = f'{te}_{tn}'
    if k not in D: D[k] = np.frombuffer(gzip.open(f'data/g_{k}.bgz').read()[:251 * 251 * 2], '<u2').reshape(251, 251)
    return D[k][int(round((1000 - (N - tn * 1000)) / 4)), int(round((E - te * 1000) / 4))] / 50 - 80
m = np.arange(0, s[-1], 50); P = np.c_[np.interp(m, s, L[:, 0]), np.interp(m, s, L[:, 1])]
y = np.array([np.median([hAt(p[0] + a, p[1] + b) for a in (-12, 0, 12) for b in (-12, 0, 12)]) for p in P])
for i in range(1, len(y)): y[i] = max(y[i], y[i - 1] - .02)      # flussaufwärts nie fallend (Messfahrten an verschiedenen Tagen)
k = np.ones(9) / 9; y = np.convolve(np.pad(y, 4, 'edge'), k, 'valid')
see = float(np.median([hAt(x, z) for x, z in ((17900, 4330), (18000, 4400), (18100, 4400))])) if 'g' else 0
print('Messung je 1 km', [round(float(v), 2) for v in y[::20]], '| oberhalb Stein', round(see, 2))
w = np.frombuffer(gzip.open('data/water.bgz').read(), '<f4').reshape(-1, 3).copy(); d, i = cKDTree(P).query(w[:, [0, 2]]); ziel = y[i] + .10 - .35      # world.js hebt die Fläche um 0.35 an
oben = w[:, 0] > 16950; ziel = np.where(oben & (d > 60), min(see, y[-1]) + .10 - .35, ziel); f = np.clip((w[:, 0] - 2700) / 900, 0, 1)
an = (w[:, 0] > 2700) & (w[:, 1] - ziel < 1.5) & (w[:, 1] - ziel > -.6) & ((d < 500) | oben & (np.abs(w[:, 1] - 15.6) < .45)); print('Punkte', int(an.sum()), 'mittlere Senkung', round(float((w[an, 1] - ziel[an]).mean()), 2), 'grösste', round(float((w[an, 1] - ziel[an]).max()), 2))
w[an, 1] += ((ziel - w[:, 1]) * f)[an]
if '--schreiben' in sys.argv: open('data/water.bgz', 'wb').write(gzip.compress(w.astype('<f4').tobytes(), 9, mtime=0))
