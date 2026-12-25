"""Zeigt, welche Teile des Strassennetzes nicht mit dem grossen Netz verbunden sind (gleiche Regeln wie nav.js) und wo die kleinste Lücke liegt: python3 tools/bau/netzteile.py [ab Knotenzahl]"""
import json,math,sys,collections
from scipy.spatial import cKDTree
import numpy as np
R=json.load(open('data/roads.json')); W=json.load(open('data/world.json')); N=R['_names']; P=[]; A=[]; K={}
def kn(x,z):
    X,Z=round(x),round(z)
    for d in((0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)):
        j=K.get((X+d[0],Z+d[1]))
        if j is not None and (d==(0,0) or math.hypot(P[j][0]-x,P[j][1]-z)<1.1): return j
    K[(X,Z)]=len(P); P.append((x,z)); A.append(set()); return len(P)-1
def ka(a,b):
    if a!=b: A[a].add(b); A[b].add(a)
for t,L in R.items():
    if len(t)!=9: continue
    e,n=map(int,t.split('_')); cx=e*1000+500-2689500; cz=1283500-n*1000-500
    for r in L:
        if not(r[0] in(0,3) or r[0]==4 and r[4]>=0 and N[r[4]]): continue
        v=None
        for i in range(0,len(r[3]),2):
            j=kn(cx+r[3][i]/10,cz+r[3][i+1]/10)
            if v is not None: ka(v,j)
            v=j
for b in W['bridges']:
    if b['w']<4.5: continue
    v=None
    for p in b['p']:
        j=kn(p[0],p[2])
        if v is not None: ka(v,j)
        v=j
E=[i for i in range(len(P)) if len(A[i])==1]; T=cKDTree(np.array(P)[E])
for i,j in T.query_pairs(12): ka(E[i],E[j])
T=[-1]*len(P); G=[]
for i in range(len(P)):
    if T[i]>=0: continue
    s=[i]; T[i]=len(G); l=[]
    while s:
        q=s.pop(); l.append(q)
        for r in A[q]:
            if T[r]<0: T[r]=len(G); s.append(r)
    G.append(l)
G.sort(key=len,reverse=True); Q=np.array(P); H=cKDTree(Q[G[0]]); print('Netz',len(G[0]),'Teile',len(G))
for l in G[1:]:
    if len(l)<int(sys.argv[1] if len(sys.argv)>1 else 60): break
    d,i=H.query(Q[l]); k=int(d.argmin()); print(len(l),'Mitte',Q[l].mean(0).round().tolist(),'Lücke',round(float(d[k]),1),Q[l][k].round(1).tolist(),'->',Q[G[0]][i[k]].round(1).tolist())
