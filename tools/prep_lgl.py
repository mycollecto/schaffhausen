"""Deutsche Häuser aus LoD2 (Datenquelle: LGL, www.lgl-bw.de, dl-de/by-2-0, Daten geändert) als CSV für prep_buildings.py.
python3 tools/prep_lgl.py ORDNER_GML ZIEL   schreibt ZIEL/work/bld/lgl.csv; danach prep_buildings.py in ZIEL und merge_fehlende.py ein"""
import sys,glob,os,gzip,re,numpy as np,shapely
from lxml import etree
from pyproj import Transformer
from scipy.spatial import cKDTree
TR=Transformer.from_crs(25832,2056,always_xy=True); D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/data/'; HG={}; BT={}
def boden(E,N):
    t=f'{int(E//1000)}_{int(N//1000)}'
    if t not in HG: p=D+f'g_{t}.bgz'; HG[t]=np.frombuffer(gzip.open(p).read()[:251*251*2],'<u2').reshape(251,251)/50+300 if os.path.exists(p) else None
    return None if HG[t] is None else float(HG[t][min(250,int(round((1000-N%1000)/4))),min(250,int(round((E%1000)/4)))])
def baum(t):
    if t not in BT:
        p=D+f'b_{t}.bgz'; BT[t]=None
        if os.path.exists(p): b=gzip.open(p).read(); nv=int(np.frombuffer(b[:4],'<u4')[0]); P=np.frombuffer(b[16:16+nv*6],'<i2').reshape(-1,3); a,c=map(int,t.split('_')); BT[t]=cKDTree(np.c_[a*1000+500+P[:,0]/20,c*1000+500+P[:,1]/20])
    return BT[t]
def dreiecke(R):      # ebenes Vieleck (Aussenring, Löcher) in Dreiecke
    a=R[0]; n=sum(np.cross(a[i]-a[0],a[i+1]-a[0]) for i in range(1,len(a)-1)); l=np.linalg.norm(n)
    if l<1e-4: return []
    n=n/l; u=np.cross(n,[0,0,1.] if abs(n[2])<.9 else [1.,0,0]); u/=np.linalg.norm(u); v=np.cross(n,u); f=lambda r:np.c_[(r-a[0])@u,(r-a[0])@v]
    p=shapely.Polygon(f(R[0]),[f(r) for r in R[1:]])
    if not p.is_valid: p=p.buffer(0)
    if p.is_empty: return []
    o=[]
    for t in shapely.get_parts(shapely.constrained_delaunay_triangles(p)):
        c=np.array(t.exterior.coords)[:3]; k=np.cross(np.r_[c[1]-c[0],0],np.r_[c[2]-c[0],0])[2]
        if abs(k)<.01: continue
        if k<0: c=c[::-1]
        o.append(a[0]+c[:,:1]*u+c[:,1:]*v)
    return o
os.makedirs(sys.argv[2]+'/work/bld',exist_ok=True); L=[]; dz=[]; stat=dict(alle=0,ohne=0,schonda=0)
B='{http://www.opengis.net/citygml/building/1.0}'; B2='{http://www.opengis.net/citygml/building/2.0}'; G='{http://www.opengis.net/gml}'
alt=None
if os.path.exists('/home/claude/kanton/work/bld/gailingen.csv'): q=np.array(re.findall(r'(\d+\.\d+) (\d+\.\d+) \d+\.\d+',open('/home/claude/kanton/work/bld/gailingen.csv').read()),float); alt=cKDTree(np.unique(q.round(2),axis=0))
for f in sorted(glob.glob(sys.argv[1]+'/**/*.gml',recursive=True)):
    for ev,e in etree.iterparse(f,tag=(B+'Building',B2+'Building')):
        T=[]; gr=[]; stat['alle']+=1; fk=next((x.text for x in e.iter() if isinstance(x.tag,str) and x.tag.endswith('}function')),'')
        for s in e.iter():
            if not isinstance(s.tag,str) or not s.tag.endswith(('}RoofSurface','}WallSurface','}GroundSurface')): continue
            for p in s.iter(G+'Polygon'):
                R=[np.array(r.text.split(),float).reshape(-1,3)[:-1] for r in p.iter(G+'posList')]
                if s.tag.endswith('GroundSurface'): gr.append(R[0][:,2].min()); continue
                R=[np.c_[np.stack(TR.transform(r[:,0],r[:,1]),1),r[:,2]] for r in R]
                if len(R[0])>=3: T+=dreiecke(R)
        i=e.get(G+'id'); e.clear()
        if not T: continue
        q=np.concatenate(T); c=q.mean(0); g=boden(c[0],c[1])
        if g is None: stat['ohne']+=1; continue
        t=f'{int(c[0]//1000)}_{int(c[1]//1000)}'; b=baum(t); u=np.unique(q[:,:2].round(1),axis=0)
        if b is not None:
            nah=b.query(u)[0]<1.2
            if nah.mean()>.4 and not(alt is not None and np.median(alt.query(b.data[b.query(u)[1]])[0])<.1): stat['schonda']+=1; continue
        if gr: dz.append(g-min(gr))
        L.append((i,'Sakrales Gebaeude' if '_3041' in fk or '_3043' in fk else 'Gebaeude Einzelhaus',T))
z=float(np.median(dz)); print(stat,'neu',len(L),'Höhenversatz',round(z,2))
with open(sys.argv[2]+'/work/bld/lgl.csv','w') as o:
    o.write('SHAPE,EGID,GEBAEUDE_NUTZUNG,OBJEKTART,GELAENDEPUNKT,DACH_MAX,NAME_KOMPLETT\n')
    for i,a,T in L: s=','.join('(('+','.join(f'{x:.3f} {y:.3f} {h:.3f}' for x,y,h in (t[0],t[2],t[1],t[0]))+'))' for t in T); o.write(f'"TIN Z ({s})",{i},,{a},0,0,\n')
