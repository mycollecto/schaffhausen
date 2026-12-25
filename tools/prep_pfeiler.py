"""Setzt Brückenpfeiler neben die Strassen und Gleise, die unter der Brücke liegen: schreibt je Brücke 'pf' = [[Meter ab Anfang, Breite quer, Versatz quer], ...] in data/world.json.
Vorher standen sie stur alle 37 m. python3 tools/prep_pfeiler.py   (danach paket bauen: tools/bau/bauen.sh)"""
import json,math
from shapely.geometry import LineString,Polygon,Point
from shapely.strtree import STRtree
W=json.load(open('data/world.json')); B=W['bridges']; R={}
for f in 'ab': R.update(json.load(open(f'data/roads_{f}.json')))
bl=[LineString([(p[0],p[2]) for p in b['p']]) for b in B]; bt=STRtree(bl); G=[]
def parallel(a,b,c,d): u=(b[0]-a[0],b[1]-a[1]); v=(d[0]-c[0],d[1]-c[1]); return abs(u[0]*v[0]+u[1]*v[1])/((math.hypot(*u)*math.hypot(*v)) or 1)
for k,l in R.items():
    if not k or not k[0].isdigit(): continue
    te,tn=map(int,k.split('_')); cx=te*1000+500-2689500; cz=1283500-tn*1000-500
    for r in l:
        if r[0]==2: continue            # Wege: Pfeiler dürfen daneben stehen, Fusswege sind schmal
        f=r[3]; P=[(cx+f[i]/10,cz+f[i+1]/10) for i in range(0,len(f),2)]; w=r[1]/10
        for a,b in zip(P,P[1:]):
            n=max(1,round(math.dist(a,b)/6))
            for i in range(n):
                p=(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n); q=(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n); m=Point((p[0]+q[0])/2,(p[1]+q[1])/2); auf=False
                for j in bt.query(m.buffer(2.5)):       # Stück, das selbst auf einer Brücke verläuft
                    L=bl[j]
                    if L.distance(m)<2.2:
                        s=L.project(m); u=L.interpolate(max(0,s-2)); v=L.interpolate(min(L.length,s+2))
                        if parallel(p,q,(u.x,u.y),(v.x,v.y))>.94: auf=True; break
                if not auf: G.append(LineString([p,q]).buffer(w/2+.9,cap_style=2))
for n in 'ab':
    try: d=json.load(open(f'data/bahn_{n}.json'))
    except Exception: continue
    for l in d.get('gleis') or []:
        try: G.append(LineString([(p[0],p[2]) for p in l]).buffer(2.6))
        except Exception: pass
t=STRtree(G); alt=neu=0; weg=[]
def frei(b,L,s,quer,o):
    a=L.interpolate(max(0,s-.5)); c=L.interpolate(min(L.length,s+.5)); l=math.dist((a.x,a.y),(c.x,c.y)); d=((c.x-a.x)/l,(c.y-a.y)/l); q=L.interpolate(s); n=(-d[1],d[0]); m=(q.x+n[0]*o,q.y+n[1]*o)
    P=Polygon([(m[0]+d[0]*i*1.0+n[0]*j*quer/2,m[1]+d[1]*i*1.0+n[1]*j*quer/2) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))])
    return not any(G[i].intersects(P) for i in t.query(P))
for b,L in zip(B,bl):
    b.pop('pf',None)
    if b['w']<5.9 or b['k']!='Bruecke' or L.length<28: continue
    n=max(1,round(L.length/37)); sp=L.length/n; pf=[]
    for k in range(1,n):
        s0=k*sp; voll=b['w']*.72; g=None
        if not frei(b,L,s0,voll,0): alt+=1
        for ds in sorted([x*.5 for x in range(-28,29)],key=abs):                      # zuerst längs verschieben, dann schmaler, dann seitlich
            if 5<s0+ds<L.length-5 and frei(b,L,s0+ds,voll,0): g=[s0+ds,voll,0]; break
        if not g:
            for quer in (2.6,1.8):
                for ds in sorted([x*.5 for x in range(-24,25)],key=abs):
                    for o in (0,b['w']*.18,-b['w']*.18,b['w']*.3,-b['w']*.3):
                        if g is None and 5<s0+ds<L.length-5 and frei(b,L,s0+ds,quer,o): g=[s0+ds,quer,o]
                    if g: break
                if g: break
        if g and all(abs(g[0]-x[0])>9 for x in pf): pf.append([round(v,2) for v in g]); neu+=1
        else: weg.append((round(b['p'][0][0]),round(b['p'][0][2]),round(s0)))
    if L.distance(Point(15344,2356))<3 and L.length>200: pf=[[67.05,5.76,0],[141,5.76,0],[214.5,5.76,0],[286,5.76,0]]      # Rheinbrücke Hemishofen: echte Felder 67/75/75/71/57 m (docs/recherche/schiff.md)
    b['pf']=pf
json.dump(W,open('data/world.json','w'),separators=(',',':'),ensure_ascii=False)
print('Pfeiler auf der Fahrbahn vorher',alt,'gesetzt',neu,'weggelassen',len(weg),weg[:20])
