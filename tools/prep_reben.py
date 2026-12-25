"""Rebzeilen rund um die Bergkirche Hallau: Rebflächen aus swissTLM3D, Zeilen in Falllinie -> data/reben.json"""
import json,sys,gzip,numpy as np,shapely
from pyogrio import raw
R=sys.argv[1]; cx,cz,RA=-12750,-535,330; HT={}
def h(x,z):
    E,N=x+2689500,1283500-z; e,n=int(E//1000),int(N//1000); k=f'{e}_{n}'
    if k not in HT: HT[k]=np.frombuffer(gzip.open(f'data/g_{k}.bgz').read()[:251*251*2],'<u2').reshape(251,251)/50-80
    return HT[k][int((n*1000+1000-N)/4),int((E-e*1000)/4)]
m,_,g,fl=raw.read(f'{R}/work/tlm_orig.gpkg',layer='nutz',where="objektart='Reben'"); fr=shapely.Point(cx,cz).buffer(RA); out=[]
m2,_,gs,fs=raw.read(f'{R}/work/tlm_orig.gpkg',layer='str',bbox=(2676250,1283500,2677300,1284600)); T=lambda G:shapely.transform(shapely.force_2d(G),lambda c:np.c_[c[:,0]-2689500,1283500-c[:,1]])
weg=shapely.union_all([T(shapely.from_wkb(s)).buffer(3.2) for s in gs]).union(shapely.Point(-12755,-545).buffer(48))
for w in g:
    P=T(shapely.from_wkb(w)).intersection(fr).difference(weg)
    for q in getattr(P,'geoms',[P]):
        if q.is_empty or q.area<120: continue
        # grosse Flächen in Parzellen von rund 60 m teilen, jede mit eigener Falllinie
        x0,z0,x1,z1=q.bounds
        for X in np.arange(np.floor(x0/60)*60,x1,60):
            for Z in np.arange(np.floor(z0/60)*60,z1,60):
                p=q.intersection(shapely.box(X+.9,Z+.9,X+59.1,Z+59.1))
                if p.area<60: continue
                c=p.centroid; gx=(h(c.x+16,c.y)-h(c.x-16,c.y))/32; gz=(h(c.x,c.y+16)-h(c.x,c.y-16))/32; a=np.arctan2(gz,gx) if np.hypot(gx,gz)>.03 else 0; d=np.array([np.cos(a),np.sin(a)]); s=np.array([-d[1],d[0]])
                for k in np.arange(-44,44,2.1):
                    o=np.array([c.x,c.y])+s*k; L=shapely.LineString([o-d*60,o+d*60]).intersection(p)
                    for l in getattr(L,'geoms',[L]):
                        if l.geom_type=='LineString' and l.length>5: u=np.array(l.coords); out.append([round(float(v),1) for v in (*u[0],*u[-1])])
json.dump(out,open('data/reben.json','w'),separators=(',',':')); print(len(out),'Zeilen',round(sum(np.hypot(a[2]-a[0],a[3]-a[1]) for a in out)),'m')
