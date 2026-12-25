"""Obertor: Kreisel auf durchgehender Platte über den Gleisen (Umriss nach swissimage-Luftbild, Höhen aus swissALTI3D und swissTLM3D).
Liest die unveränderten Daten aus work/obertor, schreibt data/obertor.json und passt Gelände, Gleise, Strassen, Brücken, Geländer an. Danach tools/teile.py."""
import json,gzip,math,numpy as np,shapely
from shapely.geometry import Polygon,Point,LineString,box
from scipy.ndimage import gaussian_filter
O='/home/claude/work/obertor/'; D='data/'; lies=lambda f:json.load(open(O+f))
def schreib(f,o): json.dump(o,open(D+f,'w'),separators=(',',':'),ensure_ascii=False)
K=(29.2,-65.6); RI=7.9; RF=11.4                                            # Kreisel: Mitte, Insel, Fahrspur
NORD=[(30.2,-85.5),(31.2,-83.6),(33.2,-81.9),(36.9,-80.5),(41.9,-80.0),(46.6,-80.7),(49.8,-83.2),(51.6,-86.6),(52.6,-90)]
SUED=[(51.1,-33.6),(50.4,-37.4),(49.2,-41.0),(47.2,-44.6),(44.8,-47.6),(42.0,-49.7),(37.7,-51.2),(33.2,-50.3),(29.2,-47.2),(26.8,-44.0),(25.4,-40.5)]
def rund(P,n=4):                                                          # Catmull-Rom
    P=[np.array(p,float) for p in P]; o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(n): t=k/n; o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[tuple(P[-1])]
NR,SR=rund(NORD),rund(SUED)
UM=[(16.4,-88),(28.4,-88)]+NR+[(60.6,-90),(61.2,-80),(61.4,-77.4),(67.5,-77.6),(67.5,-68.6),(61.4,-68.5),(61.0,-44),(60.2,-33.6)]+SR+[(16.2,-40.5),(14.2,-48),(12.8,-56),(12.8,-70),(14.2,-80)]
PO=Polygon(UM); assert PO.is_valid; kante=LineString([UM[i] for i in range(len(UM))]+[UM[0]])
offen=shapely.union_all([LineString(NR),LineString(SR)]); boden=kante.difference(offen.buffer(.3))
raw=gzip.decompress(open(O+'g_2689_1283.bgz','rb').read()); T=np.frombuffer(raw[:251*251*2],'<u2').reshape(251,251)/50-80
def hoch(A,x,z):
    fx,fy=(x+500)/4,(z+500)/4; c,r=int(fx),int(fy); u,v=fx-c,fy-r
    return A[r,c]+(A[r,c+1]-A[r,c])*u+(A[r+1,c]-A[r,c])*v if u+v<1 else A[r+1,c+1]+(A[r+1,c]-A[r+1,c+1])*(1-u)+(A[r,c+1]-A[r+1,c+1])*(1-v)
# Höhen der Platte auf einem 1-m-Gitter: Gelände am Rand, geglättet und über den Gleisen ergänzt
X0,Z0,N,M=8,-96,64,68; xs=X0+np.arange(N); zs=Z0+np.arange(M); H=np.array([[hoch(T,x,z) for x in xs] for z in zs])
g=np.array([[H[j,i]>27.4+(1.6 if x<44 else 0) and PO.buffer(2).contains(Point(x,z)) and offen.distance(Point(x,z))>1.2 for i,x in enumerate(xs)] for j,z in enumerate(zs)]).astype(float)
gl=lambda s:gaussian_filter(np.where(g>0,H,0),s)/np.maximum(1e-9,gaussian_filter(g,s)); S=gl(3.2); W=gl(9); d=gaussian_filter(g,3.2); S=np.where(d>.05,S,W)
Y=np.zeros((M,N))
for j,z in enumerate(zs):
    for i,x in enumerate(xs): e=min(1,boden.distance(Point(x,z))/5); e=e*e*(3-2*e); Y[j,i]=(H[j,i] if g[j,i] else S[j,i])*(1-e)+S[j,i]*e+.12
def yp(x,z):
    fx,fz=min(N-1.001,max(0,x-X0)),min(M-1.001,max(0,z-Z0)); c,r=int(fx),int(fz); u,v=fx-c,fz-r; return float((Y[r,c]*(1-u)+Y[r,c+1]*u)*(1-v)+(Y[r+1,c]*(1-u)+Y[r+1,c+1]*u)*v)
# Gelände: unter der Platte tiefer, über den Gleisen offen
T2=T.copy()
for r in range(251):
    for c in range(251):
        x,z=c*4-500,r*4-500
        if not PO.contains(Point(x,z)): continue
        if 31<x<50 and -82<z<-46: T2[r,c]=22.8
        elif boden.distance(Point(x,z))>1: T2[r,c]=min(T[r,c],yp(x,z)-.55)
for r in range(251):
    for c in range(251):
        x,z=c*4-500,r*4-500
        if 35<x<48 and -88<=z<=-40: T2[r,c]=min(T2[r,c],22.9)
open(D+'g_2689_1283.bgz','wb').write(gzip.compress(np.round((T2+80)*50).astype('<u2').tobytes()+raw[251*251*2:],9,mtime=0))
# Netz der Oberfläche
ec=[];ix=[];nr={}
def e(p):
    k=(round(p[0],2),round(p[1],2))
    if k not in nr: nr[k]=len(ec); ec.append([k[0],round(yp(*k),2),k[1]])
    return nr[k]
for a in range(X0,X0+N,2):
    for b in range(Z0,Z0+M,2):
        q=PO.intersection(box(a,b,a+2,b+2))
        for t in getattr(q,'geoms',[q]):
            if t.geom_type!='Polygon' or t.area<.01: continue
            for u in shapely.constrained_delaunay_triangles(t).geoms:
                p=list(u.exterior.coords)[:3]; s=(p[1][0]-p[0][0])*(p[2][1]-p[0][1])-(p[1][1]-p[0][1])*(p[2][0]-p[0][0]); i=[e(v) for v in (p if s<0 else p[::-1])]
                if len(set(i))==3: ix+=i
rand=[[[round(x,2),round(yp(x,z),2),round(z,2)] for x,z in R] for R in (NR,SR)]
schreib('obertor.json',{'um':[[round(x,2),round(z,2)] for x,z in UM],'x0':X0,'z0':Z0,'n':N,'m':M,'y':[round(float(v),2) for v in Y.ravel()],'p':ec,'i':ix,'rand':rand,'k':[*K,RI,round(yp(*K),2)]})
# Strassen: Kreiselspur auf den echten Radius
def ring(x,z,ganz=False):
    d=math.hypot(x-K[0],z-K[1]); return (K[0]+(x-K[0])*RF/d,K[1]+(z-K[1])*RF/d) if d<10.4 else (x,z)
R=lies('roads.json'); n=0
for r in R['2689_1283']:
    f=r[3]
    for i in range(0,len(f),2):
        q=ring(f[i]/10,f[i+1]/10)
        if q!=(f[i]/10,f[i+1]/10): f[i],f[i+1]=round(q[0]*10),round(q[1]*10); n+=1
schreib('roads.json',R)
w=lies('world.json'); pl=0
for b in w['bridges']:
    if not any(PO.contains(Point(p[0],p[2])) for p in b['p']) or b['w']<3: continue
    P=b['p']; Q=[]
    nah=lambda p:math.hypot(p[0]-K[0],p[2]-K[1])<10.4
    if all(nah(p) for p in P):                                             # Stück des Rings: Bogen statt Sehne
        a=[math.atan2(p[2]-K[1],p[0]-K[0]) for p in (P[0],P[-1])]; da=(a[1]-a[0]+math.pi)%(2*math.pi)-math.pi; k=max(2,math.ceil(abs(da)/.35)); Q=[[K[0]+math.cos(a[0]+da*t/k)*RF,0,K[1]+math.sin(a[0]+da*t/k)*RF] for t in range(k+1)]
    else: Q=[[*(lambda q:(q[0],0,q[1]))(ring(p[0],p[2]))] for p in P]
    b['p']=[[round(q[0],2),round(yp(q[0],q[2]) if PO.contains(Point(q[0],q[2])) else p1,2),round(q[2],2)] for q,p1 in ((q,P[min(i,len(P)-1)][1]) for i,q in enumerate(Q))]; b['x']=b['r']=[None,None]; b['pl']=1; pl+=1
    # Anschlüsse müssen auf 0,1 m genau auf den Strassenenden liegen
    for i in (0,-1): b['p'][i][0]=round(b['p'][i][0],1); b['p'][i][2]=round(b['p'][i][2],1)
w['rail']=[r for r in w['rail'] if not (PO.buffer(1).contains(Point(r[0],r[2])) or PO.buffer(1).contains(Point(r[3],r[5])))]
for L in rand:
    for a,b in zip(L,L[1:]): w['rail'].append([*a,*b])
schreib('world.json',w)
B=lies('bahn.json'); t=0
for G in B['gleis']:
    for p in G:
        if 30<p[0]<62 and -110<p[2]<-20 and p[3]==2: p[3]=0; p[4]=22.9; t+=1
schreib('bahn.json',B); print('Ecken',len(ec),'Dreiecke',len(ix)//3,'Ringpunkte',n,'Brücken',pl,'Gleispunkte',t,'Höhe',Y.min().round(1),Y.max().round(1))
