import json,shutil,os,numpy as np,shapely
from pyogrio import raw
K=json.load(open('work/kacheln.json')); Q=['/home/claude/stein/out/data/','/home/claude/hallau/out/data/','/home/claude/mer/out/data/','/home/claude/randen/out/data/','/home/claude/out/data/']
g=lambda k,t:next(p for p in (q+f'{k}_{t}.bin' for q in Q) if os.path.exists(p))
for t in K['rand']:
    for k in 'gh': shutil.copy(g(k,t),f'out/data/{k}_{t}.bin')
rd=lambda p:np.fromfile(p,'<u2').reshape(251,251).astype('f8')
H={t:rd(f'out/data/h_{t}.bin') for t in K['neu']}
for t in H:
    e,n=map(int,t.split('_'))
    for q,mi,yo in ((f'{e+1}_{n}',np.s_[:,-1],np.s_[:,0]),(f'{e}_{n+1}',np.s_[0],np.s_[-1])):
        if q in H: m=(H[t][mi]+H[q][yo])/2; H[t][mi]=m; H[q][yo]=m
for t in H:
    e,n=map(int,t.split('_'))
    for q,mi,yo in ((f'{e+1}_{n}',np.s_[:,-1],np.s_[:,0]),(f'{e-1}_{n}',np.s_[:,0],np.s_[:,-1]),(f'{e}_{n+1}',np.s_[0],np.s_[-1]),(f'{e}_{n-1}',np.s_[-1],np.s_[0])):
        if q in H or q not in K['rand']: continue
        H[t][mi]=rd(g('h',q))[yo]
for t in H: np.round(H[t]).astype('<u2').tofile(f'out/data/h_{t}.bin')
print('h ok')
