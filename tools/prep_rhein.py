"""Rhein und grössere Weiher des neuen Gebiets aus swissTLM3D an data/water.bgz und data/world.json anhängen: python3 tools/prep_rhein.py <arbeitsordner>
Wasserspiegel aus den Uferhöhen der Fläche, entlang des Flusses geglättet und an der Nahtstelle an den Bestand angeglichen."""
import sys,json,gzip,numpy as np,shapely
from pyogrio import raw
from scipy.spatial import cKDTree
R=sys.argv[1]; T=json.load(open(f'{R}/work/kacheln.json'))['neu']; E0,N0,H0=2689500,1283500,380
box=shapely.union_all([shapely.box(int(t[:4])*1000,int(t[5:])*1000,int(t[:4])*1000+1000,int(t[5:])*1000+1000) for t in T])
m,_,g,f=raw.read(f'{R}/work/tlm_orig.gpkg',layer='bb',where="objektart in ('Fliessgewaesser','Stehende Gewaesser')"); G=shapely.from_wkb(g)
W=json.load(open('data/world.json')); w0=np.frombuffer(gzip.open('data/water.bgz').read(),'<f4').reshape(-1,3); alt=shapely.union_all([shapely.make_valid(shapely.Polygon([(x+E0,N0-z) for x,z in p[0]])) for p in W['water']])
ks=[(int(t[:4]),int(t[5:])) for t in T]; neu=[]; P=[]
def spiegel(poly3):
    c=shapely.get_coordinates(poly3,include_z=True); c=c[(c[:,0]>2690000)&(c[:,0]<2712000)&(c[:,1]>1276000)&(c[:,1]<1289000)]; tr=cKDTree(c[:,:2])
    a=w0[(w0[:,0]>2700)&(w0[:,2]>-200)&(w0[:,1]<14)]; tn=a[np.argsort(-a[:,0])[:300]]; ye=float(np.median(tn[:,1]))+H0; xe=float(tn[:,0].mean())+E0
    def h(q):
        d,i=tr.query(q,k=min(60,len(c))); return np.median(c[i][...,2],axis=-1) if len(c)>60 else c[:,2].mean()+0*q[:,0]
    return h,ye,xe
for x in G:
    if shapely.area(x)<1500 or not x.intersects(box): continue
    gr=x.area>1e6; h,ye,xe=spiegel(x) if gr else (None,0,0); lv=float(np.median(shapely.get_coordinates(x,include_z=True)[:,2]))
    c=shapely.force_2d(x).intersection(box).difference(alt.buffer(.3)); 
    if c.is_empty or c.area<1200: continue
    def Y(q):
        if not gr: return np.full(len(q),lv)
        y=h(q); k=np.clip((q[:,0]-xe)/1200,0,1); y0=float(h(np.array([[xe,1282300.]]))[0]); return y+(ye-y0)*(1-k)
    n=0
    for e,no in ks:
        b=c.intersection(shapely.box(e*1000-.4,no*1000-.4,e*1000+1000.4,no*1000+1000.4)).simplify(.4)
        for q in getattr(b,'geoms',[b]):
            if q.geom_type!='Polygon' or q.area<60: continue
            ring=lambda r:[[round(X-E0,2),round(N0-Z,2)] for X,Z in list(r.coords)[:-1]]; neu.append([ring(q.exterior)]+[ring(i) for i in q.interiors if shapely.Polygon(i).area>40]); n+=1
    x0,y0,x1,y1=c.bounds
    for a in np.arange(np.floor(x0/100)*100,x1,100):
        for d in np.arange(np.floor(y0/100)*100,y1,100):
            s=c.intersection(shapely.box(a,d,a+100,d+100))
            for q in getattr(s,'geoms',[s]):
                if q.geom_type!='Polygon' or q.area<.5: continue
                for t in shapely.constrained_delaunay_triangles(q.simplify(.25)).geoms:
                    v=np.array(t.exterior.coords)[:3]; 
                    if (v[1][0]-v[0][0])*(v[2][1]-v[0][1])-(v[2][0]-v[0][0])*(v[1][1]-v[0][1])<0: v=v[::-1]
                    y=Y(v); P+=[[v[i][0]-E0,y[i]-H0,N0-v[i][1]] for i in range(3)]
    print('Fluss' if gr else 'Weiher',round(c.area),'Stücke',n, 'Spiegel',(lv,) if not gr else [round(float(v),2) for v in Y(np.array([[2693000,1282300.],[2695000,1282900],[2698000,1283050],[2701500,1281600],[2704500,1281000],[2706500,1279600]]))], ye if gr else '')
P=np.array(P,'<f4'); print(len(w0),len(P)); alt_z=json.dumps(W['water'][0][-1]) if not isinstance(W['water'][0][-1],list) else None; print('Zusatz',alt_z)
W['water']+=neu; json.dump(W,open('data/world.json','w'),separators=(',',':'),ensure_ascii=False); open('data/water.bgz','wb').write(gzip.compress(np.concatenate([w0,P]).astype('<f4').tobytes(),9,mtime=0))
# Untersee über den Kartenrand hinaus: eine ebene Fläche, damit der Blick von Stein am Rhein nicht ins Leere geht
S=shapely.force_2d(max((x for x in G if x.area>5e7 and x.bounds[2]>2720000),key=lambda x:x.area)); S=S.intersection(shapely.box(2700000,1276000,2722000,1286000)).difference(box).simplify(6); Q=[]
for q in getattr(S,'geoms',[S]):
    if q.geom_type!='Polygon' or q.area<5000: continue
    for t in shapely.constrained_delaunay_triangles(q).geoms: Q+=[[a-E0,395.62-H0,N0-b] for a,b in list(t.exterior.coords)[:3]]
w1=np.frombuffer(gzip.open('data/water.bgz').read(),'<f4').reshape(-1,3); open('data/water.bgz','wb').write(gzip.compress(np.concatenate([w1,np.array(Q,'<f4')]).astype('<f4').tobytes(),9,mtime=0)); print('Untersee',len(Q)//3)
