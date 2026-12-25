"""Rebzeilen am Munothang: Fläche aus swissTLM3D (data/world.json, vin), Zeilen in Falllinie -> data/reben_munot.json"""
import json,gzip,numpy as np,shapely
HT={}
def h(x,z):
    E,N=x+2689500,1283500-z; e,n=int(E//1000),int(N//1000); k=f'{e}_{n}'
    if k not in HT: HT[k]=np.frombuffer(gzip.open(f'data/g_{k}.bgz').read()[:251*251*2],'<u2').reshape(251,251)/50-80
    return HT[k][int((n*1000+1000-N)/4),int((E-e*1000)/4)]
q=shapely.Polygon(json.load(open('data/world.json'))['vin'][2]).buffer(-1.2); out=[]; x0,z0,x1,z1=q.bounds; c=q.centroid
gx=(h(c.x+24,c.y)-h(c.x-24,c.y))/48; gz=(h(c.x,c.y+12)-h(c.x,c.y-12))/24; print('Neigung',gx,gz)
d=np.array([gx,gz])/np.hypot(gx,gz); s=np.array([-d[1],d[0]])
for k in np.arange(-110,110,1.9):
    o=np.array([c.x,c.y])+s*k; L=shapely.LineString([o-d*90,o+d*90]).intersection(q)
    for l in getattr(L,'geoms',[L]):
        if l.geom_type=='LineString' and l.length>4: u=np.array(l.coords); out.append([round(float(v),1) for v in (*u[0],*u[-1])])
json.dump(out,open('data/reben_munot.json','w'),separators=(',',':')); print(len(out),'Zeilen')
