"""Parkierte Autos auf den Parkplatzarealen aus swissTLM3D: Reihen in Längsrichtung der Fläche, ohne Strassen und Gebäude -> data/parkplatz.json [x*10, z*10, yaw*100]"""
import json,sys,numpy as np,shapely,re
from shapely import affinity
from pyogrio import raw
W=sys.argv[1]; R=np.random.default_rng(8200); A=json.load(open(f'{W}/verkehrsareal.json')); T=lambda G:shapely.transform(G,lambda c:np.c_[c[:,0]-2689500,1283500-c[:,1]]); out=[]; n=0
ids=set(__import__('os').listdir('data'))
for art,wkt in A:
    if 'Parkplatz' not in art: continue
    P=T(shapely.from_wkt(wkt)); c=P.centroid; k=f'g_{int((c.x+2689500)//1000)}_{int((1283500-c.y)//1000)}.bgz'
    if k not in ids: continue
    n+=1; b=P.bounds; bb=(b[0]+2689500-20,1283500-b[3]-20,b[2]+2689500+20,1283500-b[1]+20); H=[]
    for l in ('str','fp'):
        m,_,g,f=raw.read(f'{W}/tlm_orig.gpkg',layer=l,bbox=bb); F=dict(zip(m['fields'],f))
        for i,w in enumerate(g):
            s=T(shapely.force_2d(shapely.from_wkb(w)))
            if l=='str':
                q=re.match(r'(\d+)m',F['objektart'][i]); s=s.buffer((int(q[1]) if q else 4)/2+.4)
            else: s=s.buffer(1)
            H.append(s)
    Q=P.buffer(-.5).difference(shapely.union_all(H)) if H else P.buffer(-.5)
    r=P.minimum_rotated_rectangle; e=np.array(r.exterior.coords); L=[np.hypot(*(e[i+1]-e[i])) for i in range(2)]; d=e[1]-e[0] if L[0]>=L[1] else e[2]-e[1]; a=np.arctan2(d[1],d[0]); la,br=max(L),min(L)
    o=np.array([r.centroid.x,r.centroid.y]); u=np.array([np.cos(a),np.sin(a)]); v=np.array([-u[1],u[0]]); best=[]
    # Reihen: Feld 5 m, Gasse 6 m, zwei Felder Rücken an Rücken
    for off in np.arange(0,16,2):
        L_=[]; y=-br/2+off-16; muster=0
        while y<br/2:
            for dy,ri in ((2.5,1),(13.5,-1)):
                w=y+dy
                for x in np.arange(-la/2+1.4,la/2-1.2,2.55):
                    p=o+u*x+v*w; box=affinity.translate(affinity.rotate(shapely.box(-1,-2.35,1,2.35),np.degrees(a)),*p)
                    if Q.contains(box): L_.append((p[0],p[1],np.arctan2(v[0]*ri,v[1]*ri)))
            y+=16
        if len(L_)>len(best): best=L_
    voll=R.uniform(.45,.8)
    for x,z,w in best:
        if R.random()<voll: w+=np.pi*(R.random()<.3)+R.normal(0,.02); out.append([round((x+R.normal(0,.06))*10),round((z+R.normal(0,.12))*10),round(float(np.arctan2(np.sin(w),np.cos(w)))*100)])
json.dump(out,open('data/parkplatz.json','w'),separators=(',',':')); print(n,'Flächen',len(out),'Autos',__import__('os').path.getsize('data/parkplatz.json'))
c=np.array(out)/10; print([(int(p[0]),int(p[1])) for p in c[::max(1,len(c)//25)]])
