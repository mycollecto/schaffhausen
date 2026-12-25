"""Tankstellen: Lage aus OpenStreetMap, Dachgrundriss aus swissTLM3D (Flugdach / Offenes Gebaeude), Dachhoehe aus swissSURFACE3D minus swissALTI3D.
Schreibt data/tank.json: je Kachel die Stationen sowie die Dreiecke und Kollisionsstrecken der Gebaeudedaten, die dort faelschlich als Haus stehen."""
import json,sqlite3,math,numpy as np,os,gzip
from shapely import wkb
from shapely.geometry import Point
W='/home/claude/work/'
def geom(b): return wkb.loads(bytes(b[8+{0:0,1:32,2:48,3:48,4:64}[(b[3]>>1)&7]:]))
def lv95(la,lo):
    p=(la*3600-169028.66)/1e4; l=(lo*3600-26782.5)/1e4
    return 2600072.37+211455.93*l-10938.51*l*p-.36*l*p*p-44.54*l**3, 1200147.07+308807.95*p+3745.25*l*l+76.63*p*p-194.56*l*l*p+119.79*p**3
F=[e for e in json.load(open(W+'osm/export.json'))['elements'] if e.get('tags',{}).get('amenity')=='fuel']
B=[(geom(g),a) for g,a in sqlite3.connect(W+'tlm_sh.gpkg').execute("select geom,objektart from fp where objektart in ('Flugdach','Offenes Gebaeude')")]
def dach(g):
    x,y=g.centroid.x,g.centroid.y; f=W+'%s_'+f'{int(x//1000)}-{int(y//1000)}.npy'
    if not os.path.exists(f%'dsm'): return None
    i=int((1000-(y%1000))*2); j=int((x%1000)*2); s=np.s_[max(0,i-3):i+4,max(0,j-3):j+4]; return float(np.median(np.load(f%'dsm',mmap_mode='r')[s]-np.load(f%'dtm',mmap_mode='r')[s]))
R={}; done=set()
for e in F:
    E,N=lv95(e['lat'],e['lon']); p=Point(E,N)
    erst=True
    for d,k,g,a in sorted(((g.distance(p),k,g,a) for k,(g,a) in enumerate(B) if g.distance(p)<7),key=lambda t:t[0])[:2]:
        h=dach(g)
        if k in done or h and h>9 or a!='Flugdach' and d>1: continue
        done.add(k); h=5. if not h or h>6.2 else max(4.3,h); m=g.minimum_rotated_rectangle; q=list(m.exterior.coords); s=[math.dist(q[i],q[i+1]) for i in(0,1)]; i=int(s[1]>s[0]); dx,dy=(q[i+1][0]-q[i][0])/s[i],(q[i+1][1]-q[i][1])/s[i]
        po=g if g.geom_type=='Polygon' else max(g.geoms,key=lambda t:t.area); po=po.simplify(.15)
        te,tn=int(m.centroid.x//1000),int(m.centroid.y//1000); f=f'data/b_{te}_{tn}.bgz'; S=dict(p=[round(v*10) for c in list(po.exterior.coords)[:-1] for v in(c[0]-2689500,1283500-c[1])],m=[round((m.centroid.x-2689500)*10),round((1283500-m.centroid.y)*10)],a=[round(dx,4),round(-dy,4)],l=round(s[i],1),b=round(s[1-i],1),h=round(h,1),zapf=int(erst),t=int(e['tags'].get('opening_hours')=='24/7')); T=R.setdefault(f'{te}_{tn}',dict(s=[],w=[],k=[])); T['s'].append(S)
        b=open(f,'rb').read(); b=gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b; nv,ni,ns,_=map(int,np.frombuffer(b[:16],'<u4')); o=16; P=np.frombuffer(b[o:o+nv*6],'<i2').reshape(-1,3)/20; o+=nv*10; C=np.frombuffer(b[o:o+nv*4],'u1').reshape(-1,4); o+=nv*4; Sg=np.frombuffer(b[o:o+ns*8],'<i2').reshape(-1,4)/20; o+=ns*8; w=2 if nv<65536 else 4; ix=np.frombuffer(b[o:o+ni*w],'<u'+str(w)).reshape(-1,3); ox,oy=te*1000+500,tn*1000+500; G=g.buffer(.35)
        q3=P[ix]; near=np.where((abs(q3[:,:,0].mean(1)+ox-g.centroid.x)<40)&(abs(q3[:,:,1].mean(1)+oy-g.centroid.y)<40))[0]; k3=[i for i in near if all(G.contains(Point(v[0]+ox,v[1]+oy)) for v in q3[i])]; da=[i for i in k3 if C[ix[i,0],3]==255]
        n=0
        if da: zt=q3[da][:,:,2].max(); k3=[i for i in k3 if q3[i][:,2].max()<=zt+.2]; T['w']+=[int(i) for i in k3]; sg=[int(i) for i in range(ns) if G.contains(Point((Sg[i,0]+Sg[i,2])/2+ox,(Sg[i,1]+Sg[i,3])/2+oy)) and G.contains(Point(Sg[i,0]+ox,Sg[i,1]+oy)) and G.contains(Point(Sg[i,2]+ox,Sg[i,3]+oy))]; T['k']+=sg; n=len(sg)
        erst=False
        print(e['tags'].get('brand') or e['tags'].get('name'),S['m'],S['l'],S['b'],S['h'],'zapf',S['zapf'],'weg',len(k3) if da else 0,n)
json.dump(R,open('data/tank.json','w'),separators=(',',':')); print(len(done),os.path.getsize('data/tank.json'))
