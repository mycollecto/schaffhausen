"""Kirchen und Kapellen: Lage und Masse aus swissBUILDINGS3D (tools/kirchen_lage.json, Objektart Sakrales Gebäude/Turm, Kapelle).
1. Wände werden glatter Putz (Art 0) statt Wohnhausfenster, steile Turmhelme bekommen Ziegel. 2. data/kirchen.json: Öffnungen auf den echten Wänden.
Welche Fenster und Uhren es wirklich gibt, steht in keiner offenen Quelle: Bogenfenster, Schallöffnungen und Zifferblätter sind nach üblicher Bauart gesetzt.
python3 tools/prep_kirchen.py messen|schreiben"""
import gzip,json,sys,math,os,numpy as np,shapely
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kirchen_vorlage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from shapely.ops import unary_union
AUS=[(-286,-598,60),(410,0,110),(-12749,-543,40),(-812,1698,1),(-1610,6010,1)]      # eigene Modelle: Steigkirche, St. Johann, Münster, Bergkirche Hallau
S=sys.argv[1]=='schreiben'; H={}; OUT=[]; TIL={}
def hat(x,z):
    E,N=x+2689500,1283500-z; t=f'{int(E//1000)}_{int(N//1000)}'
    if t not in H: p=f'data/g_{t}.bgz'; H[t]=np.frombuffer(gzip.open(p).read()[:251*251*2],'<u2').reshape(251,251)/50-80 if os.path.exists(p) else None
    if H[t] is None: return None
    a=H[t]; c=(E%1000)/4; r=(1000-N%1000)/4; i,j=min(249,int(r)),min(249,int(c)); v,u=r-i,c-j
    return float(a[i,j]*(1-u)*(1-v)+a[i,j+1]*u*(1-v)+a[i+1,j]*(1-u)*v+a[i+1,j+1]*u*v)
def lade(t):
    if t in TIL: return TIL[t]
    p=f'data/b_{t}.bgz'
    if not os.path.exists(p): TIL[t]=None; return
    b=gzip.open(p).read(); nv,ni,ns=[int(v) for v in np.frombuffer(b[:12],'<u4')]; o=16; P=np.frombuffer(b[o:o+nv*6],'<i2').reshape(-1,3).copy(); o+=nv*6; U=np.frombuffer(b[o:o+nv*4],'<i2').reshape(-1,2).copy(); o+=nv*4; C=np.frombuffer(b[o:o+nv*4],'u1').reshape(-1,4).copy(); o+=nv*4; G=b[o:o+ns*8]; o+=ns*8; I=np.frombuffer(b[o:],'<u2' if nv<65536 else '<u4',ni).reshape(-1,3).astype(np.int64).copy()
    TIL[t]=dict(P=P,U=U,C=C,G=G,I=I,ns=ns,kopf=b[12:16],neu=0,fertig=np.zeros(nv,bool)); return TIL[t]
def runde(v): return [round(float(q),2) for q in v]
for art,x,z,sx,sy,h,_ in json.load(open('tools/kirchen_lage.json')):
    if any(math.hypot(x-a,z-b)<r for a,b,r in AUS): continue
    te,tn=int((x+2689500)//1000),int((1283500-z)//1000); best=None
    for t in {f'{int((x+dx+2689500)//1000)}_{int((1283500-z+dz)//1000)}' for dx in(-15,0,15) for dz in(-15,0,15)}:
        D=lade(t)
        if not D: continue
        a,b=[int(v) for v in t.split('_')]; ox,oz=a*1000+500-2689500,1283500-b*1000-500; Q=np.stack([ox+D['P'][:,0]/20,D['P'][:,2]/20-80,oz-D['P'][:,1]/20],1)
        m=(np.abs(Q[:,0]-x)<sx*.75+6)&(np.abs(Q[:,2]-z)<sy*.75+6)&~D['fertig']; I=D['I']; T=np.flatnonzero(m[I].all(1))
        if not len(T): continue
        # zusammenhängende Bauwerke; das passende ist jenes mit gleicher Mitte und Grösse
        _,w=np.unique(np.rint(Q[I[T]].reshape(-1,3)*20).astype(int),axis=0,return_inverse=True); w=w.reshape(-1,3); k,lab=connected_components(coo_matrix((np.ones(len(w)*2),(np.r_[w[:,0],w[:,0]],np.r_[w[:,1],w[:,2]])),shape=(w.max()+1,)*2),directed=False)
        for c in range(k):
            tt=T[lab[w[:,0]]==c]; q=Q[I[tt]].reshape(-1,3); lo,hi=q.min(0),q.max(0); f=abs(hi[0]-lo[0]-sx)+abs(hi[2]-lo[2]-sy)+math.hypot((lo[0]+hi[0])/2-x,(lo[2]+hi[2])/2-z)*.4
            if f<6 and (best is None or f<best[4]): best=(t,D,tt,Q,f)
    if not best and os.path.exists(f'data/b_{te}_{tn}.bgz'):      # an ein Kloster angebaut: alles im Rahmen der Kirche
        D=lade(f'{te}_{tn}'); ox,oz=te*1000+500-2689500,1283500-tn*1000-500; Q=np.stack([ox+D['P'][:,0]/20,D['P'][:,2]/20-80,oz-D['P'][:,1]/20],1); m=(np.abs(Q[:,0]-x)<sx/2+1.5)&(np.abs(Q[:,2]-z)<sy/2+1.5)&~D['fertig']; T=np.flatnonzero(m[D['I']].all(1))
        if len(T)>20: best=(f'{te}_{tn}',D,T,Q,9)
    if not best: print('—',art,x,z,'nicht gefunden'); continue
    t,D,T,Q,_f=best; arten=set(D['C'][np.unique(D['I'][T]),3].tolist())-{255}; I=D['I']; p=Q[I[T]]; n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]); l=np.linalg.norm(n,axis=1); g=l>1e-6; T,p,n=T[g],p[g],n[g]/l[g][:,None]; ar=l[g]/2
    boden=np.median([v for v in(hat(*q) for q in p[:,:,[0,2]].reshape(-1,2)[::7]) if v is not None]); spitz=p[:,:,1].max()
    helm=(np.abs(n[:,1])>.035)&(p[:,:,1].mean(1)>boden+7); wand=np.abs(n[:,1])<=.035
    # Wände nach Ebene
    W=[]
    for i in np.flatnonzero(wand)[np.argsort(-ar[wand])]:
        m=np.array([n[i,0],n[i,2]]); m/=np.hypot(*m); q=p[i][:,[0,2]]
        for w in W:
            if m@w[0]>.995 and np.abs(q@w[0]-w[1]).max()<.09: w[2].append(i); break
        else: W.append([m,(q@m).mean(),[i]])
    F=[]
    for m,d,L in W:
        tg=np.array([m[1],-m[0]]); pol=[]      # t so, dass (-tz, tx) nach aussen zeigt
        if np.dot([-tg[1],tg[0]],m)<0: tg=-tg
        for i in L:
            s=shapely.Polygon(np.stack([p[i][:,[0,2]]@tg,p[i][:,1]],1))
            if s.area>.02: pol.append(s.buffer(.03))
        if not pol: continue
        u=unary_union(pol)
        for g in(u.geoms if hasattr(u,'geoms') else [u]):
            if g.area>(1.2 if (kirchen_vorlage.finde(x,z) or {}).get('neu') else 6): F.append((m,d,tg,g))
    if not F: continue
    hell=(240,235,222); tris=T[wand]; kl=0
    # Turm: Wände, die deutlich über das Schiff reichen, oder schmales Bauwerk mit steilem Helm
    ap=p.reshape(-1,3)[np.argmax(p[:,:,1])]; tf=[]
    for f in F:
        m,d,tg,g=f; a,y0,b,y1=g.bounds; mu=(a+b)/2; c=m*d+tg*mu
        if math.hypot(c[0]-ap[0],c[1]-ap[2])<6.5 and 1.6<b-a<10.5 and y1>boden+8: tf.append(f)
    if tf: mx=max(f[3].bounds[3] for f in tf); tf=[f for f in tf if f[3].bounds[3]-boden>.68*(mx-boden)]
    turm=len(tf)>=3 and spitz>boden+13 and art!='X'
    vor=kirchen_vorlage.finde(x,z)
    if not turm and art!='Kapelle' and not vor: S and D['fertig'].__setitem__(np.unique(I[T]),True); print('·',art,x,z,'kein Turm, bleibt'); continue
    trauf=np.median([f[3].bounds[3] for f in tf]) if turm else 0; oe=[]
    def frei(g,u,y,b,h): return g.buffer(.05).contains(shapely.box(u-b/2-.25,y-.2,u+b/2+.25,y+h+.25))
    def setz(f,typ,u,y,b,h,*ex): m,d,tg,_=f; c=m*d+tg*u; oe.append([typ]+runde([c[0],c[1]])+[round(float(tg[0]),4),round(float(tg[1]),4)]+runde([y,b,h])+list(ex))
    stil=None; tuer=[]
    if vor:
        # Turmwand, die mit einer Schiffswand in einer Ebene liegt, abtrennen
        bt=np.median([f[3].bounds[2]-f[3].bounds[0] for f in tf]) if tf else 0
        for f in [f for f in F if len(tf)>=2 and f[3].bounds[3]>boden+18 and not any(f is k for k in tf)]:
            u0=float(ap[[0,2]]@f[2]); g=f[3].intersection(shapely.box(u0-bt/2,boden+12,u0+bt/2,999)); 
            if g.area>30: a,_,b,_=g.bounds; g=f[3].intersection(shapely.box(a,-99,b,999)); g=max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g; tf.append((f[0],f[1],f[2],g)); F.append(tf[-1])
        stil=vor['stil']; hell=vor['wand']; vor['bau'](F,tf,boden,setz,frei,hat,*([ap] if vor.get('neu') else []))
    for f in F if not vor else []:
        m,d,tg,g=f; a,y0,b,y1=g.bounds; B=b-a; mu=(a+b)/2; c=m*d+tg*mu; gy=hat(*c); gy=boden if gy is None else gy
        if turm and any(f is k for k in tf):
            top=min(y1,trauf) if y1<trauf+3 else trauf
            # höchste Stelle, an der ein Zifferblatt ganz auf der Wand liegt
            r=min(1.35,B*.29); yu=None; y=y1-r-.4
            while y>gy+7:
                if g.buffer(.05).contains(shapely.Point(mu,y).buffer(r+.18)): yu=y; break
                y-=.25
            if 0: pass      # Zifferblätter nur nach Beleg (kirchen_vorlage.py)
            else: yk=(yu+r) if yu else top-.6
            hs=min(2.6,max(1.3,B*.42)); bs=min(.95,B*.2); ys=yk-hs-.25
            if ys>gy+5:
                L=[-B*.17,B*.17] if B>3.4 else [0]
                if all(frei(g,mu+q,ys,bs,hs) for q in L):
                    for q in L: setz(f,'r' if art=='Sakraler Turm' else 's',mu+q,ys,bs,hs)
                elif frei(g,mu,ys,bs,hs): setz(f,'r' if art=='Sakraler Turm' else 's',mu,ys,bs,hs)
            y=ys-3.8
            while y>gy+3.4:
                if frei(g,mu,y,.42,1.15): setz(f,'l',mu,y,.42,1.15)
                y-=4.2
            if g.buffer(.05).contains(shapely.box(mu-.95,gy+1,mu+.95,gy+2.9)) and y0<gy+.6: tuer.append((3,f,mu,gy))
        else:
            # Schiff: Traufhöhe an den Wandenden, Fenster gleichmässig dazwischen
            def oben(u):
                s=g.intersection(shapely.LineString([(u,y0-1),(u,y1+1)])); return s.bounds[3] if not s.is_empty else y0
            e=min(oben(a+B*.12),oben(b-B*.12)); hh=e-gy
            giebel=oben(mu)>e+1.2
            if hh<3.2 or B<2.6: continue
            if giebel and B>5: tuer.append((2 if B>7 else 1,f,mu,gy))
            k=max(1,round(B/3.9)) if not giebel else 2 if B>6.5 else 0; bw=min(1.35,B/k*.36) if k else 0; fh=min(hh*.56,5.4); fy=gy+max(1.5,hh*.27)
            for i in range(k):
                u=a+B*(i+.5)/k if not giebel else mu+(-1,1)[i]*B*.27
                if frei(g,u,fy,bw,fh): setz(f,'f',u,fy,bw,fh)
            if giebel and oben(mu)-gy>8:
                y=e+(oben(mu)-e)*.22
                if g.contains(shapely.Point(mu,y).buffer(.75)): setz(f,'o',mu,y,1.2,1.2)
    # Eingang: Turm, sonst Giebel gegenüber dem Chor
    if tuer:
        tuer.sort(key=lambda q:-q[0]); f,mu,gy=tuer[0][1:]; m=f[0]; m2=f[1]; c=m*m2+f[2]*mu
        oe=[o for o in oe if not(o[0] in'fl' and math.hypot(o[1]-c[0],o[2]-c[1])<1.7 and o[5]<gy+4.4)]; setz(f,'t',mu,gy-.02,1.7,2.95)
    # je Himmelsrichtung ein Zifferblatt, höchstens vier, alle gleich gross und auf gleicher Höhe wie das grösste
    u=[o for o in oe if o[0]=='u']
    if u:
        g=max(u,key=lambda o:(o[6]>2,o[5])); gut=[]
        for o in sorted(u,key=lambda o:abs(o[5]-g[5])+abs(o[6]-g[6])*3):
            if all(o[3]*q[3]+o[4]*q[4]<.5 for q in gut) and len(gut)<4 and abs(o[5]-g[5])<4: gut.append(o)
        oe=[o for o in oe if o[0]!='u' or any(o is q for q in gut)]
    cnt={k:sum(o[0]==k for o in oe) for k in'usrlfot'}; turm_=turm; print('✓',art,x,z,'Boden',round(boden,1),'Spitze',round(spitz-boden,1),'Turmwände',len(tf),cnt,arten if arten!={8} else '',t)
    if stil and 'he' in stil:
        dr=T[(D['C'][I[T][:,0],3]==255)|helm]; qd=Q[I[dr]]
        y_=boden+vor['hy'] if vor.get('hy') else min(shapely.intersection(f[3],shapely.LineString([(f[3].bounds[0]+.2,-99),(f[3].bounds[0]+.2,999)])).bounds[3] for f in tf)-vor['helm_ab']
        g=(np.hypot(qd[:,:,0]-ap[0],qd[:,:,2]-ap[2]).max(1)<(vor.get('hr') or 5.6))&(qd[:,:,1].min(1)>y_-1.1)
        if g.any(): y0=float(qd[g][:,:,1].min()); stil=dict(stil,helm=[round(y0,2),runde(ap),[round(float(v),2) for v in qd[g].ravel()]])
        else: print('   kein Helm',x,z)
    if stil and 'zw' in stil: q=stil['zw']; stil=dict(stil,zw=[*q['m'],q['c'],[[round(float(boden+a),2),b] for a,b in q['p']]])
    OUT.append([round(x,1),round(z,1),runde([ap[0],spitz,ap[2]]) if turm or art=='Kapelle' and spitz>boden+9 else 0,oe]+([stil] if stil else []))
    if not oe or not stil: OUT.pop()      # Belegpflicht: ohne Fotovorlage keine erfundenen Fenster
    if S:
        v=np.unique(I[T[wand]]); D['C'][v]=(*hell,0); D['neu']=1; D['fertig'][v]=True
        if vor and vor.get('turm'):      # Turm oder Dachreiter in eigener Farbe
            tc,ty,tr=vor['turm']; cw=p[wand].mean(1); mt=(np.hypot(cw[:,0]-ap[0],cw[:,2]-ap[2])<tr)&(cw[:,1]>boden+ty)&(p[wand][:,:,1].min(1)>boden+ty-2.5); v=np.unique(I[T[wand][mt]]); D['C'][v]=(*tc,0)
        for ex,ez,nx,nz in(vor or {}).get('dazu',[]):      # weitere Wände desselben Bauwerks verputzen
            pp=Q[I]; nn=np.cross(pp[:,1]-pp[:,0],pp[:,2]-pp[:,0]); nn/=np.maximum(np.linalg.norm(nn,axis=1),1e-9)[:,None]; cc=pp.mean(1); w=np.flatnonzero((np.hypot(cc[:,0]-ex,cc[:,2]-ez)<12)&(nn[:,0]*nx+nn[:,2]*nz>.98)&(cc[:,1]>boden+6)&(D['C'][I[:,0],3]!=255)); v=np.unique(I[w]); D['C'][v]=(*hell,0); D['fertig'][v]=True
        k=T[helm&(np.abs(n[:,1])<=.3)&(D['C'][I[T][:,0],3]!=255)]
        dach=[tuple(c) for c in D['C'][np.unique(I[T])] if c[3]==255]; 
        if len(k):
            q=I[k].ravel(); farbe=(142,70,50,255); s=len(D['P']); D['P']=np.concatenate([D['P'],D['P'][q]]); D['U']=np.concatenate([D['U'],D['U'][q]]); D['fertig']=np.concatenate([D['fertig'],np.ones(len(q),bool)]); D['C']=np.concatenate([D['C'],np.tile(np.array(farbe,'u1'),(len(q),1))]); D['I'][k]=np.arange(s,s+len(q)).reshape(-1,3)
print(len(OUT),'Kirchen',sum(len(o[3]) for o in OUT),'Öffnungen')
if S:
    json.dump(OUT,open('data/kirchen.json','w'),separators=(',',':')); g=[]
    for t,D in TIL.items():
        if not D or not D['neu']: continue
        nv=len(D['P']); b=np.array([nv,D['I'].size,D['ns']],'<u4').tobytes()+D['kopf']+D['P'].astype('<i2').tobytes()+D['U'].astype('<i2').tobytes()+D['C'].tobytes()+D['G']+D['I'].astype('<u2' if nv<65536 else '<u4').tobytes(); open(f'data/b_{t}.bgz','wb').write(gzip.compress(b,9,mtime=0)); g.append(t)
    print('Kacheln',len(g),' '.join(g))
