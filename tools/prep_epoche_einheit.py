"""Ein Gebäude, eine Bauzeit: verbindet in epoche.js Teilstücke, die sich ein Wanddreieck teilen (grosse Gebäude zerfallen beim Zählen in mehrere Stücke).
Nach tools/prep_gwr.py ausführen: python3 tools/prep_epoche_einheit.py"""
import re,gzip,numpy as np,collections
s=open('epoche.js').read(); ges=0; ge=0
def eins(id,F):
    global ges,ge
    b=gzip.open(f'data/b_{id}.bgz').read(); nv,ni,ns=[int(v) for v in np.frombuffer(b,np.uint32,3)]; o=16
    P=np.frombuffer(b,np.int16,nv*3,o).reshape(-1,3).astype(int); C=np.frombuffer(b,np.uint8,nv*4,o+nv*10).reshape(-1,4); I=np.frombuffer(b,np.uint16 if nv<65536 else np.uint32,ni,o+nv*14+ns*8).reshape(-1,3)
    L=np.full(nv,-1); n=0; k=-1; px=py=0
    for i in np.flatnonzero(C[:,3]!=255):
        q=tuple(C[i]); x,y=P[i,0],P[i,1]
        if q[3]==1 and (q!=k or (x-px)**2+(y-py)**2>640000): n+=1
        k=q; px,py=x,y
        if q[3]==1: L[i]=n-1
    assert n==len(F),(id,n,len(F))
    U=list(range(n))
    def f(a):
        while U[a]!=a: U[a]=U[U[a]]; a=U[a]
        return a
    T=L[I]; T=T[(T>=0).all(1)]; ge+=int((np.array(list(F))[T][:,[0]]!=np.array(list(F))[T][:,1:]).any(1).sum())
    for a,b_,c in np.unique(T[(T[:,0]!=T[:,1])|(T[:,0]!=T[:,2])],axis=0): U[f(b_)]=f(a); U[f(c)]=f(a)
    N=np.bincount(L[L>=0],minlength=n); G=collections.defaultdict(collections.Counter)
    for i,ch in enumerate(F): G[f(i)][ch]+=N[i]*(1 if ch!='5' else 1e-6)
    R=''.join(G[f(i)].most_common(1)[0][0] for i in range(n)); ges+=sum(a!=b for a,b in zip(R,F)); return R
s=re.sub(r"(['\"]?)(\d{4}_\d{4})\1:\s*(['\"])(\d*)\3",lambda m:m[0].replace(m[3]+m[4]+m[3],m[3]+eins(m[2],m[4])+m[3]) if m[4] else m[0],s)
open('epoche.js','w').write(s); print('gemischte Dreiecke vorher',ge,'geänderte Stücke',ges)
