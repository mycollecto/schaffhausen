"""Bahngleise eines neuen Gebiets aus swissTLM3D -> data/bahn.json (nur Gleise, keine Züge): python3 tools/prep_gleis_neu.py <arbeitsordner>"""
import sys
import json,shapely,numpy as np,gzip,os
from pyogrio import raw
m,_,g,f=raw.read('/home/claude/dl/tlm/SWISSTLM3D_2026_LV95_LN02.gpkg',layer='tlm_oev_eisenbahn',bbox=(2671000,1266000,2709500,1297000)); n=list(m['fields']); kb=f[n.index('kunstbaute')]; b=json.load(open('data/bahn.json')); T={}
NEU=set(json.load(open(sys.argv[1]+'/work/kacheln.json'))['neu'])
def h(E,N):
    t=f'{int(E//1000)}_{int(N//1000)}'
    if t not in T: p=f'data/g_{t}.bgz'; T[t]=None if t not in NEU else np.frombuffer(gzip.open(p).read()[:251*251*2],'<u2').reshape(251,251)/50-80 if os.path.exists(p) else None
    a=T[t]; return None if a is None else float(a[min(250,round((1000-N%1000)/4)),min(250,round((E%1000)/4))])
alt=shapely.MultiPoint([(p[0],p[2]) for l in b['gleis'] for p in l]); k=0
for x,q in zip(shapely.from_wkb(g),kb):
    L=int(x.length/7)+1; r=[]; hem='ruecke' in str(q) and x.length>250
    for t in np.linspace(0,1,L+1):
        p=x.interpolate(t,normalized=True); y=h(p.x,p.y); X,Z=p.x-2689500,1283500-p.y
        if y is None: 
            if len(r)>1: b['gleis'].append(r); k+=1
            r=[]; continue
        z=p.z-380; art=2 if 'unnel' in str(q) else 1 if 'ruecke' in str(q) else 0
        if art==0: z=max(z,y+.05) if y-z<1.5 else z
        r.append([round(X,1),round(z,2),round(Z,1),art,round(y,1),1])
    if len(r)>1 and shapely.Point(r[len(r)//2][0],r[len(r)//2][2]).distance(alt)>4: b['gleis'].append(r); k+=1
json.dump(b,open('data/bahn.json','w'),separators=(',',':')); print('Gleise',k,os.path.getsize('data/bahn.json'))
