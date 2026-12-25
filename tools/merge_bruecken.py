"""Brücken und Stege des neuen Gebiets aus swissTLM3D an world.json anhängen: python3 tools/merge_bruecken.py <arbeitsordner>"""
import json,sys,shapely,numpy as np
from pyogrio import raw
R=sys.argv[1]; T=set(json.load(open(f'{R}/work/kacheln.json'))['neu']); W={'Autostrasse':11,'Verbindung':6,'Einfahrt':6,'Ausfahrt':6,'10m Strasse':10,'8m Strasse':8,'6m Strasse':6,'4m Strasse':4.5,'3m Strasse':3.5,'2m Weg':2.2,'2m Wegfragment':2.2,'1m Weg':1.4,'1m Wegfragment':1.4}
w=json.load(open('data/world.json')); m,_,g,fl=raw.read(f'{R}/work/tlm_orig.gpkg',layer='str',where="kunstbaute in ('Bruecke','Gedeckte Bruecke')"); n=list(m['fields']); oa=fl[n.index('objektart')]; kb=fl[n.index('kunstbaute')]; k=0
for j,x in enumerate(g):
    G=shapely.from_wkb(x); c=G.centroid
    if f'{int(c.x//1000)}_{int(c.y//1000)}' not in T: continue
    for L in getattr(G,'geoms',[G]):
        q=max(2,int(L.length/6)+1); P=[L.interpolate(t,normalized=True) for t in np.linspace(0,1,q)]; b={'w':W.get(oa[j],2.2),'p':[[round(p.x-2689500,2),round(p.z-380,2),round(1283500-p.y,2)] for p in P],'k':'Bruecke'}
        if kb[j]!='Bruecke': b['dach']=1; b['w']=max(b['w'],4.6)
        if b['p'][0] not in [o['p'][0] for o in w['bridges']]: w['bridges'].append(b); k+=1; print(b['w'],b['p'][0],round(L.length))
json.dump(w,open('data/world.json','w'),separators=(',',':'),ensure_ascii=False); print(k)
