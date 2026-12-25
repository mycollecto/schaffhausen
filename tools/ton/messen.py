"""Wertet die .f32 aus messen.mjs aus: LUFS (BS.1770, ffmpeg), RMS, echte Spitze, Bandanteile, Schwerpunkt, Klicks.  python3 tools/ton/messen.py <Ordner> [Szene ...]"""
import sys, glob, os, re, subprocess, numpy as np
from scipy.signal import welch, resample_poly, butter, sosfilt
D = sys.argv[1]; nur = sys.argv[2:]; SR = 48000; db = lambda x: 20 * np.log10(max(x, 1e-9))
print(f"{'Szene':12}{'LUFS':>7}{'maxM':>7}{'RMS':>7}{'Spitze':>8}{'>1':>6}{'Handy':>7} | {'<80':>5}{'-250':>5}{'-800':>5}{'-2k5':>5}{'-6k':>5}{'>6k':>5} %  Schwerp.  Klick   (Handy = RMS über 300 Hz)")
for p in sorted(glob.glob(D + '/*.f32')):
    n = os.path.basename(p)[:-4]
    if nur and n not in nur: continue
    x = np.fromfile(p, np.float32).reshape(-1, 2); m = x.mean(1)
    e = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', '48000', '-ac', '2', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+|-inf) LUFS', e)[-1]); M = max([float(v) for v in re.findall(r'M:\s*(-?[\d.]+)', e)] or [-120])
    tp = np.abs(resample_poly(x, 4, 1, axis=0)).max(); f, P = welch(m[SR:], SR, nperseg=8192); s = P.sum() + 1e-30
    b = [P[(f >= a) & (f < c)].sum() / s * 100 for a, c in ((0, 80), (80, 250), (250, 800), (800, 2500), (2500, 6000), (6000, 24000))]
    # Klick: 1-ms-Energie über 8 kHz im Verhältnis zum Median der Umgebung (100 ms)
    h = sosfilt(butter(4, 8000, 'high', fs=SR, output='sos'), m); q = np.sqrt((h[:len(h) // 48 * 48].reshape(-1, 48) ** 2).mean(1)) + 1e-6
    k = [(q[i] / np.median(q[max(0, i - 50):i + 50]), i / 1000) for i in range(20, len(q))]; k = [(a, t) for a, t in k if q[int(t * 1000)] > 3e-4]; k.sort(reverse=True)
    print(f"{n:12}{I:7.1f}{M:7.1f}{db(np.sqrt((x**2).mean())):7.1f}{db(tp):8.2f}{int((np.abs(x)>=1).sum()):6d}{db(np.sqrt((sosfilt(butter(4,300,'high',fs=SR,output='sos'),m)**2).mean())):7.1f} | " + ''.join(f'{v:5.0f}' for v in b) + f"    {(f*P).sum()/s:6.0f} Hz  " + (f"{k[0][0]:.0f}x bei {k[0][1]:.2f}s" if k else '-'))
