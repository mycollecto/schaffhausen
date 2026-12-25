"""Rhein und grössere Weiher des neuen Gebiets aus swissTLM3D an data/water.bgz und data/world.json anhängen: python3 tools/prep_wasser.py <arbeitsordner>  (ohne Angleichung am Bestand: für Gewässer, die nicht an vorhandenes Wasser stossen)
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
    c=shapely.get_coordinates(poly3.intersection(shapely.box(*box.buffer(400).bounds)) if 0 else poly3,include_z=True); c=c[(c[:,0]>box.bounds[0]-500)&(c[:,0]<box.bounds[2]+500)&(c[:,1]>box.bounds[1]-500)&(c[:,1]<box.bounds[3]+500)]; tr=cKDTree(c[:,:2])
    def h(q): d,i=tr.query(q,k=min(24,len(c))); return np.percentile(c[i][...,2],35,axis=-1)
    return h
for x in G:
    if shapely.area(x)<1500 or not x.intersects(box): continue
    gr=x.length>1500; h=spiegel(x) if gr else None; lv=float(np.median(shapely.get_coordinates(x,include_z=True)[:,2]))
    c=shapely.force_2d(x).intersection(box).difference(alt.buffer(.3)); 
    if c.is_empty or c.area<1200: continue
    def Y(q):
        if not gr: return np.full(len(q),lv)
        return h(q)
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
    print('Fluss' if gr else 'Weiher',round(c.area),'Stücke',n, 'Spiegel',round(lv,1))
P=np.array(P,'<f4'); print(len(w0),len(P)); alt_z=json.dumps(W['water'][0][-1]) if not isinstance(W['water'][0][-1],list) else None; print('Zusatz',alt_z)
W['water']+=neu; json.dump(W,open('data/world.json','w'),separators=(',',':'),ensure_ascii=False); open('data/water.bgz','wb').write(gzip.compress(np.concatenate([w0,P]).astype('<f4').tobytes(),9,mtime=0))
