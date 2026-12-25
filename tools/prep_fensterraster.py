"""Bringt zerschnittene Fensterraster in Ordnung: prep_buildings.py teilte Wände, die auf der Grenze zweier Winkel- oder Abstandsklassen lagen, in zwei Raster.
Hier werden die Wanddreiecke je Haus nach Ebene neu gruppiert und bekommen ein gemeinsames Raster. Punktzahl, Reihenfolge und Farben bleiben gleich (epoche.js verlässt sich darauf).
python3 tools/prep_fensterraster.py messen|schreiben [Kachel ...]   Altstadtarten 4, 5, 13 bleiben aus: dort sitzen echte Fenster auf dem Raster."""
import gzip,numpy as np,sys,glob,re,os
CELL={1:(3.1,3.0),2:(2.2,3.7),3:(6,4.2),6:(3,2.9),7:(3.2,3.6),8:(3.2,3.6),9:(3.2,3.6),10:(3.2,3.6),11:(2.35,3.7),12:(2.7,3.35)}
def lauf(id,schreiben):
    f=f'data/b_{id}.bgz'; b=bytearray(gzip.open(f).read()); nv,ni,ns=np.frombuffer(bytes(b[:12]),np.uint32); nv,ni,ns=int(nv),int(ni),int(ns); o=16
    P=np.frombuffer(bytes(b[o:o+nv*6]),np.int16).reshape(-1,3).astype(np.float64)/20; o+=nv*6; ou=o; U=np.frombuffer(bytes(b[o:o+nv*4]),np.int16).reshape(-1,2).astype(np.float64)/20; U0=U.copy(); o+=nv*4
    C=np.frombuffer(bytes(b[o:o+nv*4]),np.uint8).reshape(-1,4); o+=nv*4+ns*8; I=np.frombuffer(bytes(b[o:]),np.uint16 if nv<65536 else np.uint32,ni).reshape(-1,3).astype(np.int64)
    H=np.full(nv,-1); k=None; h=-1; pp=None
    for i in np.flatnonzero(C[:,3]!=255):
        q=tuple(C[i])
        if q!=k or (P[i,0]-pp[0])**2+(P[i,1]-pp[1])**2>1600: h+=1
        k=q; pp=P[i]; H[i]=h
    W=I[np.isin(C[I[:,0],3],list(CELL))]; p=P[W]; n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]); a=np.linalg.norm(n,axis=1); g=a>1e-6; W,p,n,a=W[g],p[g],n[g]/a[g][:,None],a[g]/2
    hor=np.hypot(n[:,0],n[:,1]); g=hor>.95; W,p,n,a,hor=W[g],p[g],n[g],a[g],hor[g]; m=n[:,:2]/hor[:,None]
    r=np.argsort(H[W[:,0]],kind='stable'); G=np.split(r,np.flatnonzero(np.diff(H[W[r,0]]))+1) if len(r) else []; F=0.; aus=0.; neu={}; zahl=np.bincount(I.ravel(),minlength=nv)
    for T in G:
        T=T[np.argsort(-a[T])]; L=[]
        for t in T:
            for c in L:
                if m[t]@c[0]>.9975 and np.abs(p[t][:,:2]@c[0]-c[1]).max()<.3: c[2].append(t); break
            else: L.append([m[t],(p[t][:,:2]@m[t]).mean(),[t]])
        M=[]
        for mm,d,ts in L:      # Lücken in der Wand (Pfeiler, Rücksprung) trennen
            tg=np.array([-mm[1],mm[0]]); q=p[ts][:,:,:2]@tg; lo,hi=q.min(1),q.max(1); r=np.argsort(lo); e=-1e9; S=[]
            for k in r:
                if lo[k]>e+.4: S=[]; M.append([mm,d,S])
                S.append(ts[k]); e=max(e,hi[k])
        for mm,d,ts in M:
            ts=sorted(ts,key=lambda t:-a[t])
            if len(ts)<2: continue
            tg=np.array([-mm[1],mm[0]]); V=np.unique(W[ts]); x=P[V,:2]@tg; y=P[V,2]; t0=ts[0]; q=W[t0]; X=P[q,:2]@tg; Y=P[q,2]
            i,j=np.argmin(X),np.argmax(X); ky=None
            if X[j]-X[i]<.3 or Y.max()-Y.min()<.3: continue
            kx=(U[q[j],0]-U[q[i],0])/(X[j]-X[i]); u=np.argmin(Y); v=np.argmax(Y); ky=(U[q[v],1]-U[q[u],1])/(Y[v]-Y[u]); bx=U[q[i],0]-kx*X[i]; by=U[q[u],1]-ky*Y[u]
            e=max(np.abs(kx*x+bx-U[V,0]).max(),np.abs(ky*y+by-U[V,1]).max())
            if e<.35: continue
            sx=CELL[int(C[q[0],3])][0]; x0,x1=x.min(),x.max(); B=x1-x0; nx=round(B/sx) if B>.72*sx else 0; k2=nx*sx/B if nx else .1; F+=a[ts].sum(); z=round(U[V,0].min()/sx)*sx; anz=dict(zip(*np.unique(W[ts],return_counts=True))); K=np.array([zahl[w]>anz[w] or w in neu for w in V])
            # Eckpunkte, die auch eine andere Wand benutzt: Das Raster so verschieben, dass sie ihren Wert behalten
            nu=lambda z:np.stack([(x-x0)*k2+z,ky*y+by],1)
            if K.any(): z=min([z]+[U[w,0]-(x[l]-x0)*k2 for l,w in enumerate(V) if K[l]],key=lambda z:np.abs(nu(z)[K]-U[V[K]]).max(1).sum())
            N=nu(z); schlecht=K.any() and np.abs(N[K]-U[V[K]]).max()>.25
            if schlecht: aus+=a[ts].sum(); continue
            for l,w in enumerate(V):
                if not K[l]: U[w]=N[l]
                neu[w]=1
    print(id,'Punkte',len(neu),'Fläche',round(F),'davon ausgelassen',round(aus),'von',round(a.sum()),flush=True)
    if schreiben and neu:
        b[ou:ou+nv*4]=np.clip(np.rint(U*20),-32768,32767).astype(np.int16).tobytes(); open(f,'wb').write(gzip.compress(bytes(b),9,mtime=0))
if __name__=='__main__':
    ids=sys.argv[2:] or [re.search(r'b_(\d+_\d+)',f)[1] for f in sorted(glob.glob('data/b_*.bgz'))]
    for i in ids: lauf(i,sys.argv[1]=='schreiben')
