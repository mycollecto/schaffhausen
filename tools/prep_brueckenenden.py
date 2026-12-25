"""Ausläufe (x), Rampen (r) und Geländer für neu angehängte Brücken: python3 tools/prep_brueckenenden.py <arbeitsordner>   (nach merge_bruecken.py; Regeln wie prep_tunnel.py)"""
import json,sys,gzip,os,numpy as np,shapely
from pyogrio import raw
F='data/world.json'; WJ=json.load(open(F)); NEU=[b for b in WJ['bridges'] if 'x' not in b and b['w']>=3.4 and not b.get('pl') and b.get('k')=='Bruecke']; H={}
W={'Autostrasse':11,'Verbindung':6,'Einfahrt':6,'Ausfahrt':6,'10m Strasse':10,'8m Strasse':8,'6m Strasse':6,'4m Strasse':4.5,'3m Strasse':3.5}
def ground(x,z):
    E,N=x+2689500,1283500-z; t=f'{int(E//1000)}_{int(N//1000)}'
    if t not in H: p=f'data/g_{t}.bgz'; H[t]=np.frombuffer(gzip.open(p).read()[:251*251*2],'<u2').reshape(251,251)/50-80 if os.path.exists(p) else None
    a=H[t]; 
    if a is None: return None
    u,v=(E%1000)/4,(1000-N%1000)/4; i,j=min(249,int(u)),min(249,int(v)); fu,fv=u-i,v-j; return float((a[j,i]*(1-fu)+a[j,i+1]*fu)*(1-fv)+(a[j+1,i]*(1-fu)+a[j+1,i+1]*fu)*fv)
m,_,g,f=raw.read(f'{sys.argv[1]}/work/tlm_orig.gpkg',layer='str'); n=list(m['fields']); oa=f[n.index('objektart')]; kb=f[n.index('kunstbaute')]; L=[]
for x,o,k in zip(shapely.from_wkb(g),oa,kb):
    if o not in W: continue
    for q in getattr(x,'geoms',[x]): c=shapely.get_coordinates(q,include_z=True); L.append((W[o],np.c_[c[:,0]-2689500,1283500-c[:,1],c[:,2]-380],'Bruecke' in k))
G=[shapely.LineString(p[:,:2]) for _,p,_ in L]; T=shapely.STRtree(G); S=[np.r_[0,np.cumsum(np.hypot(*np.diff(p[:,:2],axis=0).T))] for _,p,_ in L]; nx=nr=0; rail=[]
for b in NEU:
    b['x']=[None,None]; b['r']=[None,None]
    for m,(i,k) in enumerate(((0,1),(-1,-2))):
        e,q=np.array(b['p'][i]),np.array(b['p'][k]); d=(e-q)[[0,2]]; d=d/(np.hypot(*d)+1e-9); best=None
        for r in T.query(shapely.Point(e[0],e[2]).buffer(1.6)):
            w,p,br=L[r]; s=S[r]
            if br: continue
            for s0,sg in ((0,1),(s[-1],-1)):
                o=np.array([np.interp(s0,s,p[:,c]) for c in range(3)])
                if np.hypot(o[0]-e[0],o[1]-e[2])>1.6 or abs(o[2]-e[1])>1.2: continue
                t=s0+sg*min(9,s[-1]); v1=np.array([np.interp(t,s,p[:,c]) for c in range(3)]); v=v1[:2]-o[:2]; c=v@d/(np.hypot(*v)+1e-9)
                if c>.8 and (best is None or c>best[0]): best=(c,v1)
        if best: b['x'][m]=[round(float(best[1][0]),2),round(float(best[1][2]),2),round(float(best[1][1]),2)]; nx+=1
        a=np.array(b['x'][m] or b['p'][i]); c=np.array(b['p'][i] if b['x'][m] else b['p'][k]); d=(a-c)[[0,2]]; d=d/(np.hypot(*d)+1e-9)
        if any(o is not b and o['w']>=3 and min(np.hypot(q[0]-a[0],q[2]-a[2]) for q in o['p'])<1.5 for o in WJ['bridges']): continue
        y=ground(a[0]+d[0]*5,a[2]+d[1]*5)
        if y is not None and abs(y-a[1])<.8: b['r'][m]=[round(float(a[0]+d[0]*5),2),round(y-.02,2),round(float(a[2]+d[1]*5),2)]; nr+=1
    if b['w']<4: continue
    P=np.array(b['p'])[:,[0,2,1]]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))]; u=np.linspace(0,s[-1],max(2,int(s[-1]/2)+1)); q=np.c_[[np.interp(u,s,P[:,c]) for c in range(3)]].T; t=np.gradient(q[:,:2],axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; hw=b['w']/2+.6
    ich=shapely.LineString(P[:,:2])
    def zu(x,z,y):
        Q=shapely.Point(x,z)
        for i in T.query(Q.buffer(7)):
            if G[i].hausdorff_distance(ich)<1 or ich.buffer(.6).contains(G[i]) : continue
            if G[i].distance(Q)<L[i][0]/2+.35 and abs(np.interp(G[i].project(Q),S[i],L[i][1][:,2])-y)<2.2: return True
        return False
    for sd in(-1,1):
        e=np.c_[q[:,0]-t[:,1]*hw*sd,q[:,1]+t[:,0]*hw*sd,q[:,2]]; run=None
        for a,c in zip(e[:-1],e[1:]):
            ok=not zu(*((a+c)/2))
            if ok and run is not None and np.hypot(*(c-run[0])[:2])<8.2: run[1]=c
            else:
                if run is not None: rail.append(run)
                run=[a,c] if ok else None
        if run is not None: rail.append(run)
WJ['rail']+=[[round(float(v),2) for v in (a[0],a[2],a[1],b[0],b[2],b[1])] for a,b in rail]; json.dump(WJ,open(F,'w'),separators=(',',':'),ensure_ascii=False); print(len(NEU),'Brücken, Ausläufe',nx,'Rampen',nr,'Geländer',len(rail))
