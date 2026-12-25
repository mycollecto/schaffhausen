"""Kirchen nach Fotos (Belegpflicht, siehe AGENTS.md). Je Kirche: Quelle, Farben und ein Bauplan auf den echten Wänden.
Höhen in Metern über dem mittleren Boden, aus Fotos im Verhältnis zu den swisstopo-Massen abgelesen (Genauigkeit rund 0,5 m)."""
import numpy as np,math
def _m(f): a,y0,b,y1=f[3].bounds; return a,b,(a+b)/2,b-a
def _zu(f,n): return f[0][0]*n[0]+f[0][1]*n[1]
def ecken(f,setz,y,h,typ='q',b=.55):
    a,e,_,_=_m(f); setz(f,typ,a,y,b,h,1); setz(f,typ,e,y,b,h,-1)

def buchberg(F,tf,bo,setz,frei,hat):
    V=(-.34,.94)      # Eingangsseite des Turms
    for f in tf:
        a,e,mu,B=_m(f); s=_zu(f,V); lang=f[3].bounds[1]<bo+2
        for u in(a+.4,e-.4): setz(f,'e',u,bo-1 if lang else bo+11.4,.75,22.2 if lang else 9.8)
        setz(f,'p',mu,bo+17.75,3.0,3.0); setz(f,'u',mu,bo+19.25,2.2,0); setz(f,'b',mu,bo+20.8,B,.42); setz(f,'b',mu,bo+14.45,B+.2,.32)
        for u in((-.85,.85) if abs(s)>.7 else(0,)): setz(f,'s',mu+u,bo+14.95,.95,2.4)
        if s>.7: setz(f,'o',mu,bo+11.9,1.15,1.15); setz(f,'f',mu,bo+7.4,.5,1.35); setz(f,'t',mu,hat(*(f[0]*f[1]+f[2]*mu)),1.6,3.3)
        elif abs(s)<.7 and lang: setz(f,'f',mu,bo+9.3,.5,1.35)
    for f in F:
        if any(f is t for t in tf): continue
        a,e,mu,B=_m(f)
        if B>20:
            for i in range(4): setz(f,'e',a+.45+(B-.9)*i/3,bo-1.5,.8,9.1)
            for i in range(3): setz(f,'f',a+B*(i+.5)/3,bo+1.1,1.5,5.5)
        elif B>5 and _zu(f,V)<-.7:      # Giebel mit Vorbau
            setz(f,'f',mu,bo+1.1,1.4,5.6); setz(f,'e',a+.45 if e<0 or True else 0,bo-1.5,.8,9.0); setz(f,'e',e-.45,bo-1.5,.8,9.0)
        elif 3<B<4 and _zu(f,V)<-.7: setz(f,'m',mu,bo+3.3,2.3,4.4); setz(f,'o',mu,bo+10.4,1.3,1.3); setz(f,'V',mu,hat(*(f[0]*f[1]+f[2]*mu)),3.0,2.6)

def schleitheim(F,tf,bo,setz,frei,hat):
    V=(-.83,.56)      # Schauseite
    for f in tf:
        a,e,mu,B=_m(f); setz(f,'G',mu,bo+19.8,B,5.0); setz(f,'b',mu,bo+19.55,B+.1,.25); setz(f,'b',mu,bo+14.1,B+.05,.2); ecken(f,setz,bo+14.3,5.2); setz(f,'u',mu,bo+21.1,2.6,0); setz(f,'l',mu,bo+22.95,.45,.75); setz(f,'m',mu,bo+14.9,2.5,3.7,1); setz(f,'W',a,bo+19.6,1.5,0,1); setz(f,'W',e,bo+19.6,1.5,0,-1)
    for f in F:
        if any(f is t for t in tf): continue
        a,e,mu,B=_m(f)
        if B>25:
            for i in range(5): setz(f,'f',a+B*(i+.5)/5,bo+1.6,1.4,5.2)
        elif 6<B<7 and _zu(f,V)>.7: g=hat(*(f[0]*f[1]+f[2]*mu)); [setz(f,'e',u,bo-1.5,.8,11.5) for u in(a+.4,e-.4)]; setz(f,'P',mu,g,2.0,3.5); setz(f,'m',mu,bo+4.7,2.5,3.7); setz(f,'x',mu,bo+11.8,1.1,1.6)
        elif 3<B<4 and _zu(f,V)>.7: setz(f,'f',mu,bo+2.7,.85,3.7)

def merishausen(F,tf,bo,setz,frei,hat):
    N=(-.39,-.92)
    for f in tf:
        a,e,mu,B=_m(f); tief=f[3].bounds[1]<bo+2; setz(f,'G',mu,bo+18.0,B,5.1); setz(f,'b',mu,bo+17.75,B+.1,.25); setz(f,'b',mu,bo+12.9,B+.1,.22); ecken(f,setz,bo-.5 if tief else bo+10.6,18.2 if tief else 7.1); setz(f,'u',mu,bo+19.9,2.2,0); setz(f,'l',mu,bo+21.5,.4,.6); setz(f,'W',a,bo+17.9,1.5,0,1); setz(f,'W',e,bo+17.9,1.5,0,-1)
        for u in((-.55,.55) if abs(_zu(f,N))>.7 else(-1,0,1)): setz(f,'s',mu+u,bo+14.5,.62,2.0)
        if tief: setz(f,'b',mu,bo+5.0,B+.1,.2); [setz(f,'l',mu,bo+y,.42,.95) for y in(10.2,6.9)]
    for f in F:
        if any(f is t for t in tf): continue
        a,e,mu,B=_m(f)
        if 18<B<23 and _zu(f,N)>.7:
            for i in range(4): setz(f,'f',a+B*(i+.6)/4.2,bo+3.2,1.25,2.9)

def stein(F,tf,bo,setz,frei,hat):
    for f in tf:
        a,e,mu,B=_m(f); setz(f,'G',mu,bo+26.8,B,5.6); setz(f,'b',mu,bo+26.6,B+.1,.18); setz(f,'k',mu,bo+27.5,1.0,2.4); setz(f,'W',a,bo+26.7,1.2,0,1); setz(f,'W',e,bo+26.7,1.2,0,-1); setz(f,'m',mu,bo+22.6,1.15,3.0,1)
        t=f[3].bounds[1]<bo+6; setz(f,'b',mu,bo+19.8,B+.12,.22); setz(f,'l',mu,bo+17.7,.42,.85)
        ecken(f,setz,bo-.5 if t else bo+12,27 if t else 14.6)
        if t: setz(f,'b',mu,bo+10.9,B+.12,.22); setz(f,'l',mu,bo+9.2,.42,.85)
    # Westfront neben dem Turm: Rundfenster und Portal mit Vordach
    n=np.array([-.868,-.497]); n=n/np.hypot(*n); tg=np.array([n[1],-n[0]]); c=np.array([17280.2,3836.1]); L=[f for f in F if f[0]@n>.97 and f[3].area>6 and not any(f is t for t in tf) and abs((f[0]*f[1]+f[2]*_m(f)[2]-c)@tg)<5 and f[3].bounds[3]>bo+8]
    d=max(float((f[0]*f[1]+f[2]*_m(f)[2])@n) for f in L); f=(n,d,tg,None); u=float(c@tg)
    if tg@np.array([-n[1],n[0]])<0: pass
    setz(f,'o',u,bo+8.2,1.25,1.25); setz(f,'V',u,hat(*c),4.0,3.2); setz(f,'t',u,hat(*c),1.7,2.7)
    import os
    if os.environ.get('DBG'): [print('F',[round(float(v),2) for v in f[0]],[round(v,1) for v in (*f[3].bounds[:1],f[3].bounds[1]-bo,f[3].bounds[2]-f[3].bounds[0],f[3].bounds[3]-bo)]) for f in F if f[3].area>15]
    # Obergaden (im Gebäudemodell ein eigener Körper): kleine Rundbogenfenster, Zahl nach Foto von Norden (rund zehn)
    for n,c in(((.51,-.86),(17303.3,3842.6)),((-.51,.86),(17297.6,3851.8))):
        n=np.array(n)/np.hypot(*n); tg=np.array([-n[1],n[0]]); tg=tg if n@np.array([-tg[1],tg[0]])>0 else -tg; f=(n,float(n@c),tg,None); u=float(tg@np.array(c))
        for i in range(10): setz(f,'f',u-15+30*i/9,bo+(8.3 if n[1]<0 else 8.6),.6,1.2)

ALLE=[dict(ort=(-4610,13524),wand=(236,220,178),helm_ab=.4,bau=buchberg,stil=dict(st=0x9a8358,gl=0xe8e6dc,la=0x1f4a3c,tu=0x1f5a48,u=0,he='buchberg')),
 dict(ort=(-10766,-5795),wand=(244,242,236),helm_ab=.4,bau=schleitheim,stil=dict(st=0x8d8a76,gl=0x8f9390,la=0x5a564c,tu=0x3a2016,u=0,go=0x5b6a5a,he='schleitheim')),
 dict(ort=(-1896,-7089),wand=(240,235,222),helm_ab=.4,bau=merishausen,stil=dict(st=0x9a958a,gl=0xdad8d0,la=0x39423a,tu=0x3a2a1c,u=1,go=0x9a958a,he='merishausen')),
 dict(ort=(17291,3840),wand=(240,236,224),helm_ab=.4,bau=stein,stil=dict(st=0x8f8b7e,gl=0x6d6a62,la=0x453a30,tu=0x2c211a,go=0xc4512f,he='schindel'),dazu=[(17303,3843,.51,-.86),(17298,3852,-.51,.86)])]
import shapely
from kirchen_belege import K
def setzen(k,G,big,mu,a,e,teile,bo,setz,hat,turm=False):
    tg=big[2]
    def ort(p):
        if p[0] in 'WONS': i={'W':0,'O':0,'N':1,'S':1}[p[0]]; return a+float(p[1:]) if (tg[i]>0)==(p[0] in 'WN') else e-float(p[1:])
        return mu+float(p)
    def wand(u,y):      # äusserstes Wandstück, das an dieser Stelle liegt; liefert Wand und Lage darauf
        c=big[0]*big[1]+tg*u; L=[]
        for f in G:
            w=float(f[2]@c)
            if f[3].buffer(.2).contains(shapely.Point(w,y)): L.append((float((f[0]*f[1]+f[2]*w)@big[0]),w,f))
        return max(L,key=lambda q:q[0])[1:] if L else None
    for teil in teile.split(';'):
        w=teil.split(); typ=w[0]
        if typ=='G': continue      # Giebel stehen schon im Gebäudemodell
        if typ in 'bq':
            for y in (w[1].split(',') if typ=='b' else [w[1]]):
                y0,y1=map(float,y.split('-')) if typ=='q' else (float(y),float(y)); W=wand(mu,bo+(y0+y1)/2)
                if not W: continue
                f=W[1]; q=f[3].bounds
                if typ=='b': setz(f,'b',(q[0]+q[2])/2,bo+y0-.12,q[2]-q[0]+.1,.25)
                else: y0=max(y0,q[1]-bo); ecken(f,setz,bo+y0,min(y1,q[3]-bo)-y0)
            continue
        vz=w[1][0] if w[1][0] in 'WONS' else ''
        for p in w[1].split(','):
            u=ort(p if p[0] in 'WONS' else vz+p)
            if typ in 'tV':
                h,b=float(w[2]),float(w[3]); c=big[0]*big[1]+tg*u; y=hat(*c); y=bo if y is None else max(y,bo-3); W=wand(u,y+1.5)
                if W: setz(W[1],typ,W[0],y,b,h)
                else: print('   daneben:',k['n'],teil)
                continue
            y0,y1=(float(w[2]),)*2 if typ in 'ou' else map(float,w[2].split('-')); b=float(w[3]); W=wand(u,bo+(y0+y1)/2)
            if not W: print('   daneben:',k['n'],teil,round(u-a,1),'von',round(e-a,1)); continue
            u2,f=W
            if typ=='u': setz(f,'u',u2,bo+y0,b,0,int(w[4][1:]))
            elif typ=='o': setz(f,'o',u2,bo+y0,b,b)
            else: zt={'z':('f',1),'Z':('s',1),'M':('m',1),'m':('m',0)}.get(typ,(typ,0)); setz(f,zt[0],u2,bo+y0,b,y1-y0,*([zt[1]] if zt[1] else []))
def bauplan(k):
    def bau(F,tf,bo,setz,frei,hat,ap=None):
        ap=np.array([ap[0],ap[2]]); pr=lambda f:f[3].bounds
        for zeile in k['w']:
            t=zeile.split('|')
            if t[0][0]=='*':      # jede Turmseite
                teile=t[1]; N=[]
                for f in sorted(F,key=lambda f:-f[3].area):
                    c=f[0]*f[1]+f[2]*((pr(f)[0]+pr(f)[2])/2)
                    if np.hypot(*(c-ap))<6.8 and pr(f)[3]>bo+8 and abs((c-ap)@f[2])<1.6 and pr(f)[2]-pr(f)[0]>1.2 and not any(n@f[0]>(.75 if t[0]=='*T8' else .55) for n in N): N.append(f[0])
                R=[(n,'T') for n in N]
            else:
                n=np.array([float(q) for q in t[0].split(',')]); R=[(n/np.hypot(*n),t[1])]; teile=t[3]
            for n,art in R:
                G=[f for f in F if f[0]@n>.9]
                if art=='S*':
                    for f in G:
                        if pr(f)[2]-pr(f)[0]>=float(t[2]) and pr(f)[1]<bo+3 and pr(f)[3]<bo+18: setzen(k,[f],f,(pr(f)[0]+pr(f)[2])/2,pr(f)[0],pr(f)[2],teile,bo,setz,hat)
                    continue
                if art=='T': G=[f for f in G if abs(f[0]@ap-f[1])<7 and pr(f)[0]-.5<f[2]@ap<pr(f)[2]+.5]
                else: G=[f for f in G if pr(f)[1]<bo+3]
                if not G: print('   ohne Wand:',k['n'],zeile[:60]); continue
                big=max(G,key=lambda f:f[3].area)
                pk=lambda f,u:f[0]*f[1]+f[2]*u; ab=lambda f:float(pk(f,(pr(f)[0]+pr(f)[2])/2)@big[0]-big[1])
                if art=='S': E=[f for f in G if abs(ab(f))<1.6]; a=min(float(pk(f,pr(f)[0])@big[2]) for f in E); e=max(float(pk(f,pr(f)[2])@big[2]) for f in E); mu=(a+e)/2; G=[f for f in G if abs(ab(f))<9]
                else: a,e=pr(big)[0],pr(big)[2]; mu=float(big[2]@ap)
                setzen(k,G,big,mu,a,e,teile,bo,setz,hat,art=='T')
    st={q:k[q] for q in('st','la','tu','go','he','zw') if q in k}; st.setdefault('gl',0x9a9c98)
    return dict(ort=k['ort'],wand=k['wand'],helm_ab=.4,bau=bau,stil=st,neu=1,turm=k.get('turm'),hy=k.get('hy'),hr=k.get('hr'))
ALLE+=[bauplan(k) for k in K]
def finde(x,z): return next((v for v in ALLE if math.hypot(v['ort'][0]-x,v['ort'][1]-z)<4),None)
