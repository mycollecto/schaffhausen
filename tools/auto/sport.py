# Eigener Sportwagen, ohne Vorbild einer Marke. Masse in Spielkoordinaten: x quer, y hoch, z nach vorn. Blender: (x, -z, y)
import bpy, bmesh, numpy as np, math, sys, os
from mathutils import Vector, bvhtree
def pch(K):
    X=np.array([k[0] for k in K],float); Y=np.array([k[1:] if len(k)>2 else [k[1]] for k in K],float); h=np.diff(X); d=np.diff(Y,axis=0)/h[:,None]; m=np.zeros_like(Y); m[0]=d[0]; m[-1]=d[-1]
    for i in range(1,len(X)-1):
        w1=2*h[i]+h[i-1]; w2=h[i]+2*h[i-1]
        with np.errstate(divide='ignore',invalid='ignore'): v=(w1+w2)/(w1/d[i-1]+w2/d[i])
        m[i]=np.where(d[i-1]*d[i]>0,v,0)
    def f(x):
        x=np.atleast_1d(np.asarray(x,float)).clip(X[0],X[-1]); i=np.clip(np.searchsorted(X,x,'right')-1,0,len(X)-2); t=((x-X[i])/h[i])[:,None]; H=h[i][:,None]
        r=(2*t**3-3*t**2+1)*Y[i]+(t**3-2*t**2+t)*H*m[i]+(-2*t**3+3*t**2)*Y[i+1]+(t**3-t**2)*H*m[i+1]; return r[:,0] if Y.shape[1]==1 else r
    return f
bpy.ops.wm.read_factory_settings(use_empty=True)
P=lambda p:(p[0],-p[2],p[1])
MAT={}
def mat(n,c,r=.4,m=0,e=None,cc=0):
    if n in MAT: return MAT[n]
    a=bpy.data.materials.new(n); a.use_nodes=True; b=a.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m; b.inputs['Coat Weight'].default_value=cc
    if e: b.inputs['Emission Color'].default_value=(*e,1); b.inputs['Emission Strength'].default_value=3
    MAT[n]=a; return a
mat('lack',(.55,.012,.02),.28,.35,None,1); mat('schwarz',(.012,.012,.014),.42,.1); mat('glas',(.008,.009,.012),.05,.0,None,1); mat('gummi',(.018,.018,.02),.85); mat('felge',(.05,.05,.055),.28,.9); mat('chrom',(.55,.55,.57),.22,1); mat('scheibe',(.35,.35,.36),.35,1); mat('zange',(.75,.35,.02),.4,.1); mat('rot',(.6,.004,.004),.2,0,(1,.02,.01)); mat('weiss',(.9,.93,1),.2,0,(.9,.95,1)); mat('dunkel',(.004,.004,.005),.9); mat('blink',(.8,.25,.02),.3,0,(1,.35,.03))
ALLE=[]
def ob(n,V,F,m,glatt=True,mats=None,fm=None):
    me=bpy.data.meshes.new(n); me.from_pydata([P(v) for v in V],[],[list(map(int,f)) for f in F]); o=bpy.data.objects.new(n,me); bpy.context.collection.objects.link(o)
    for k in (mats or [m]): me.materials.append(MAT[k])
    if fm is not None: me.polygons.foreach_set('material_index',np.asarray(fm,np.int32))
    me.polygons.foreach_set('use_smooth',[glatt]*len(me.polygons)); me.update(); ALLE.append(o); return o
def normalen(o):
    b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free()
def mod(o,typ,**k):
    m=o.modifiers.new('m',typ)
    for a,v in k.items(): setattr(m,a,v)
    bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier=m.name)
def kiste(n,x0,x1,y0,y1,z0,z1,m,b=.006,schraeg=None):
    V=[[x,y,z] for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
    if schraeg: V=[schraeg(*v) for v in V]
    o=ob(n,V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m); normalen(o)
    if b: mod(o,'BEVEL',width=b,segments=2,limit_method='NONE')
    return o
ZR,ZF,RAD=-1.34,1.36,.36
# ---------- Karosserie: Querschnitte aus neun Stützpunkten, alle Masse laufen weich über die Länge ----------
W=pch([(-2.24,.90),(-2.05,.955),(-1.34,1.0),(-.75,.965),(-.1,.925),(.55,.935),(1.36,.985),(1.85,.945),(2.14,.87),(2.30,.70)])      # grösste Breite
YC=pch([(-2.24,.905),(-2.05,.925),(-1.6,.90),(-1.0,.86),(.4,.80),(.95,.765),(1.5,.665),(1.95,.555),(2.18,.475),(2.30,.42)])          # Mitte oben
YK=pch([(-2.24,.90),(-2.0,.925),(-1.34,.935),(-.8,.86),(-.1,.805),(.55,.80),(1.0,.835),(1.36,.845),(1.75,.745),(2.05,.585),(2.30,.42)])      # Kotflügelkamm
YB=pch([(-2.24,.62),(-1.34,.60),(0,.50),(1.36,.56),(2.0,.42),(2.30,.35)])        # Höhe der grössten Breite
YS=pch([(-2.24,.40),(-1.9,.27),(-1.3,.17),(1.5,.15),(2.0,.15),(2.30,.20)])       # Schweller
KN=pch([(-2.24,.80),(-1.34,.80),(-.3,.86),(.5,.86),(1.36,.79),(2.0,.80),(2.30,.8)])      # Lage des Kamms quer
def quer(z):
    w,yc,yk,yb,ys,k=[float(f(z)[0]) for f in(W,YC,YK,YB,YS,KN)]; mul=max(0,yk-yc)
    return np.array([[0,yc],[.30*w,yc-.002],[.60*w,yc+mul*.35-.004],[k*w,yk],[(k+.985)/2*w+.012,yk-.030],[.985*w,yk*.55+yb*.45+.01],[w,yb],[.968*w,yb*.45+ys*.55],[.93*w,ys+.015],[.88*w,ys],[0,ys]])
UT=np.array([0,.14,.28,.40,.46,.54,.64,.76,.86,.90,1.0])
def S(z,u): 
    q=quer(z); f=pch([(UT[i],*q[i]) for i in range(11)]); r=f(u); return r
NU=np.concatenate([np.linspace(0,.40,17),np.linspace(.42,.86,20),[.88,.90,1.0]]); NZ=np.concatenate([[-2.24,-2.225,-2.2],np.linspace(-2.16,2.12,108),[2.16,2.2,2.235,2.265,2.285,2.30]])
R=np.array([[ [p[0],p[1],z] for p in S(z,NU)] for z in NZ]); nz,nu=len(NZ),len(NU)
V=[];ID={}
def vid(i,j,s):
    if j in(0,nu-1): s=1
    k=(i,j,s)
    if k not in ID: ID[k]=len(V); p=R[i,j].copy(); p[0]*=s; V.append(p)
    return ID[k]
F=[]
for i in range(nz-1):
    for j in range(nu-1):
        for s in(1,-1):
            q=[vid(i,j,s),vid(i+1,j,s),vid(i+1,j+1,s),vid(i,j+1,s)]; F.append(q if s<0 else q[::-1])
for i in(0,nz-1): F.append([vid(i,j,1) for j in range(nu)]+[vid(i,j,-1) for j in range(nu-2,0,-1)])
K=ob('karosse',V,F,'lack',mats=['lack','dunkel']); normalen(K)
def zyl(x0,x1,z,y,r,n=56):
    V=[];
    for x in(x0,x1): V+= [[x,y+r*math.sin(a),z+r*math.cos(a)] for a in np.linspace(0,2*math.pi,n,endpoint=False)]
    F=[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)]+[list(range(n))[::-1],list(range(n,2*n))]; o=ob('s',V,F,'dunkel',False); normalen(o); ALLE.remove(o); return o
def schnitt(o,c):
    m=o.modifiers.new('b','BOOLEAN'); m.object=c; m.operation='DIFFERENCE'; m.solver='EXACT'; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(c)
for z in(ZR,ZF):
    for s in(1,-1): schnitt(K,zyl(s*.60,s*1.2,z,RAD+.012,RAD+.045))
# Heck unten für den Diffusor freischneiden
def keil(V):
    F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; o=ob('s',V,F,'dunkel',False); normalen(o); ALLE.remove(o); return o
schnitt(K,keil([[x,y,z] for x in(-.66,.66) for y in(.05,.44) for z in(-2.5,-1.95)]))
schnitt(K,keil([[x,y,z] for x in(-.80,.80) for y in(.60,.80) for z in(-2.5,-2.205)]))      # Nische für das Leuchtband
schnitt(K,keil([[x,y,z] for x in(-.60,.60) for y in(.205,.345) for z in(2.17,2.5)]))
# Fuge / Flicken auf der Fläche
def ns(z,u,e=1e-3):
    a=S(z,u)[0]; b=S(z,min(1,u+e))[0]; c=S(z+e*2,u)[0]; du=np.array([b[0]-a[0],b[1]-a[1],0]); dz=np.array([c[0]-a[0],c[1]-a[1],e*2]); n=np.cross(dz,du); l=np.linalg.norm(n); n=n/l if l else np.array([0,1,0]); 
    if n[1]*.3+n[0]<0: n=-n
    return np.array([a[0],a[1],z]),n
def fuge(L,b=.0035,m='dunkel',h=.0012):
    for s in(1,-1):
        Q=[ns(z,u) for z,u in L]; V=[];F=[]
        for i,(p,n) in enumerate(Q):
            t=Q[min(i+1,len(Q)-1)][0]-Q[max(i-1,0)][0]; c=np.cross(t,n); c/=np.linalg.norm(c)+1e-9
            for k in(-b,b): v=p+c*k+n*h; V.append([v[0]*s,v[1],v[2]])
        for i in range(len(Q)-1): F.append([2*i,2*i+1,2*i+3,2*i+2][::s])
        ob('fuge',V,F,m)
def linie(a,b,n=16): return [(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for t in np.linspace(0,1,n)]
def flicken(z0,z1,u0,u1,m,h=.003,n=(14,10),rand=None,beide=True):
    for s in((1,-1) if beide else(1,)):
        V=[];F=[]; A,B=n
        for i in range(A+1):
            for j in range(B+1):
                a,b=i/A,j/B
                z,u=(z0+(z1-z0)*a,u0+(u1-u0)*b) if rand is None else rand(a,b)
                p,q=ns(z,u); v=p+q*h; V.append([v[0]*s,v[1],v[2]])
        for i in range(A):
            for j in range(B): F.append([i*(B+1)+j,(i+1)*(B+1)+j,(i+1)*(B+1)+j+1,i*(B+1)+j+1][::-s])
        ob('flicken',V,F,m)
# Tür, Motorhaube, Heckdeckel, Stossfänger
fuge(linie((.62,.455),(.55,.84))+linie((.55,.84),(-.42,.84))+linie((-.42,.84),(-.62,.60))+linie((-.62,.60),(-.46,.455)))
fuge(linie((1.0,.30),(1.95,.22),20)+linie((1.95,.22),(1.98,0),10)); fuge(linie((-1.75,0),(-1.78,.33),10)+linie((-1.78,.33),(-1.05,.36),10))
fuge(linie((2.02,.40),(1.80,.80),14)); fuge(linie((-1.80,.42),(-1.85,.80),14))
# Seitlicher Lufteinlass vor dem Hinterrad, Entlüftung hinter dem Vorderrad, Haubenschlitze
flicken(0,0,0,0,'schwarz',.004,(14,8),lambda a,b:(-.56-.34*a,.545+.02*(1-a)+(b)*(.055+.12*a)))
flicken(0,0,0,0,'schwarz',.004,(10,6),lambda a,b:(.90-.16*a,.58+.10*b+.03*a))
for k in range(3): flicken(0,0,0,0,'schwarz',.003,(8,3),lambda a,b,k=k:(1.50-.13*k-.05*b-.05*a,.12+.13*a))
# Scheinwerfer: schmale dunkle Gläser mit Lichtlinie
flicken(0,0,0,0,'glas',.004,(20,8),lambda a,b:(1.62+.46*a,.355+.02*a+b*(.085-.045*a)))
flicken(0,0,0,0,'weiss',.007,(20,2),lambda a,b:(1.66+.40*a,.368+.022*a+b*.010))
flicken(0,0,0,0,'weiss',.007,(4,6),lambda a,b:(1.655+.018*a,.368+.05*b))
# ---------- Kanzel ----------
KH=pch([(-1.72,.84),(-1.58,.885),(-1.45,.93),(-1.0,1.055),(-.55,1.15),(-.15,1.185),(.12,1.17),(.45,1.045),(.80,.885),(1.02,.775)])      # Dachlinie
KB=pch([(-1.72,.56),(-1.2,.70),(-.6,.775),(0,.80),(.5,.79),(.85,.73),(1.02,.66)])      # halbe Breite unten
KT=pch([(-1.72,.44),(-1.2,.47),(-.6,.53),(0,.55),(.3,.56),(.7,.60),(1.02,.62)])      # halbe Breite Dachkante
def KS(z,v):
    h,b,t=[float(f(z)[0]) for f in(KH,KB,KT)]; y0=min(float(YC(z)[0]),float(YK(z)[0]))-.035; d=h-y0; f=pch([(0,0,h),(.25,t*.5,h-.008*d/.3),(.5,t*.93,h-.05*min(1,d/.3)),(.60,t+.012,h-.088*min(1,d/.3)),(1.0,b,y0)]); return f(v)
KV=np.concatenate([np.linspace(0,.5,11),[.55,.60],np.linspace(.635,.90,8),[.93,1.0]]); KZ=np.unique(np.concatenate([np.linspace(-1.72,1.02,64),[.86,.20,-.46,-.50,-1.44]])); V=[];F=[];FM=[]
for z in KZ:
    q=KS(z,KV)
    for p in q: V.append([p[0],p[1],z])
n=len(KV); base=len(V); V+=[[-a,b,c] for a,b,c in V]
def stoff(z,v): return 2 if v<.5 and -1.44<z<-.52 else 0
def kn(z,v,e=2e-3):
    a=KS(z,v)[0]; b=KS(z,v+e)[0] if v<.99 else 2*a-KS(z,v-e)[0]; c=KS(z+e,v)[0]; du=np.array([b[0]-a[0],b[1]-a[1],0]); dz=np.array([c[0]-a[0],c[1]-a[1],e]); n=np.cross(dz,du); n/=np.linalg.norm(n)+1e-9
    if n[1]*.4+n[0]<0: n=-n
    return np.array([a[0],a[1],z]),n
def scheibe(f,m,h,n=(26,10)):
    for s in(1,-1):
        V=[];F=[]; A,B=n
        for i in range(A+1):
            for j in range(B+1): z,v=f(i/A,j/B); p,q=kn(z,v); p=p+q*h; V.append([p[0]*s,p[1],p[2]])
        for i in range(A):
            for j in range(B): F.append([i*(B+1)+j,(i+1)*(B+1)+j,(i+1)*(B+1)+j+1,i*(B+1)+j+1][::-s])
        ob('scheibe',V,F,m)
def rahmen(z0u,z0o,z1u,z1o,v0,v1): return lambda a,b:((z0u+(z0o-z0u)*b)*(1-a)+(z1u+(z1o-z1u)*b)*a, v1+(v0-v1)*b)
for g,m,h in((.014,'schwarz',.0025),(0,'glas',.005)):
    e=g*1.6
    scheibe(lambda a,b:(.225-g+(.945+g-.225+g-(.03*b*b))*a,(.475+g*.6)*b),m,h,(16,12))
    scheibe(rahmen(-.46-g,-.46-g,.80+e*1.5,.30+e*1.5,.625-g*.5,.915+g*.5),m,h); scheibe(rahmen(-1.16-e*2,-.86-e,-.505+g*.4,-.505+g*.4,.625-g*.5,.915+g*.5),m,h,(16,10))
for i in range(len(KZ)-1):
    for j in range(n-1):
        m=stoff((KZ[i]+KZ[i+1])/2,(KV[j]+KV[j+1])/2)
        for s in(0,1): a=[i*n+j+s*base,(i+1)*n+j+s*base,(i+1)*n+j+1+s*base,i*n+j+1+s*base]; F.append(a if s else a[::-1]); FM.append(m)
C=ob('kanzel',V,F,'lack',mats=['lack','glas','schwarz'],fm=FM); b=bmesh.new(); b.from_mesh(C.data); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-4); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(C.data); b.free()
# Lamellen über dem Motor
for k in range(6):
    z=-.60-.145*k; q=KS(z,[.5])[0]; y=float(KH(z)[0]); ob('lamelle',[[-q[0]*.98,y-.035,z],[q[0]*.98,y-.035,z],[q[0]*.95,y+.016,z-.12],[-q[0]*.95,y+.016,z-.12],[0,y+.004,z],[0,y+.030,z-.12]],[(0,4,5,3),(4,1,2,5)],'schwarz')
# ---------- Heck ----------
kiste('band',-.80,.80,.605,.795,-2.212,-2.19,'schwarz',.004)
kiste('led',-.775,.775,.735,.755,-2.226,-2.21,'rot',.004)
for s in(1,-1):
    a,b_=sorted((s*.775,s*.50)); kiste('led',a,b_,.645,.663,-2.226,-2.21,'rot',.004); a,b_=sorted((s*.775,s*.757)); kiste('led',a,b_,.645,.755,-2.226,-2.21,'rot',.004)
    a,b_=sorted((s*.73,s*.54)); kiste('blink',a,b_,.69,.705,-2.222,-2.21,'blink',.003)
kiste('nische',-.36,.36,.445,.60,-2.262,-2.20,'schwarz',.01)
kiste('diff',-.66,.66,.17,.44,-2.02,-1.95,'schwarz',.004,lambda x,y,z:(x,y,z-(y-.17)*.72))
for x in(-.55,-.36,-.18,0,.18,.36,.55): kiste('finne',x-.007,x+.007,.13,.33,-2.26,-1.90,'schwarz',.003,lambda x,y,z:(x,y+(.10 if z<-2 else 0),z))
kiste('lippe',-.86,.86,.425,.45,-2.275,-2.05,'schwarz',.008)
for s in(1,-1):
    for x in(.44,.57):
        for r,m,z0,z1 in((.052,'chrom',-2.30,-2.02),(.043,'dunkel',-2.302,-2.04)):
            V=[];n=28
            for z in(z0,z1): V+=[[s*x+r*math.cos(t),.365+r*math.sin(t),z] for t in np.linspace(0,2*math.pi,n,endpoint=False)]
            ob('rohr',V,[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)]+([list(range(n))] if m=='dunkel' else []),m)
# Flügel auf zwei Stützen
prof=[(0,.0),(.03,.022),(.09,.030),(.18,.024),(.27,.004),(.30,-.012),(.29,-.016),(.18,.000),(.09,.004),(.03,-.002)]; xs=np.linspace(-.82,.82,25); V=[];n=len(prof)
for x in xs:
    f=1-.10*(abs(x)/.82)**3
    for a,b_ in prof: V.append([x,1.062-.022*(abs(x)/.82)**2+b_*1.1-a*-.10,-1.93-a*f])
F=[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(xs)-1) for j in range(n)]+[list(range(n)),list(range((len(xs)-1)*n,len(xs)*n))]; o=ob('fluegel',V,F,'schwarz'); normalen(o)
for s in(1,-1):
    a,b_=sorted((s*.815,s*.830)); kiste('platte',a,b_,.995,1.105,-2.25,-1.91,'schwarz',.005)
    a,b_=sorted((s*.44,s*.456)); kiste('stuetze',a,b_,.88,1.075,-2.12,-1.98,'schwarz',.004,lambda x,y,z:(x,y,z-(y-.88)*.12))
# ---------- Front, Seite ----------
kiste('maul',-.60,.60,.205,.345,2.16,2.20,'dunkel',0)
for y in(.25,.295): kiste('steg',-.60,.60,y,y+.007,2.19,2.245,'schwarz',.002)
kiste('splitter',-.84,.84,.115,.135,1.85,2.36,'schwarz',.006,lambda x,y,z:(x*(.80 if z>2.2 else 1.1),y,z))
for s in(1,-1):
    a,b_=sorted((s*.80,s*.955)); kiste('schweller',a,b_,.115,.205,-.92,.94,'schwarz',.012)
    # Spiegel
    c=(s*1.0,.93,.60); 
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1,location=P(c)); o=bpy.context.object; o.scale=(.10,.055,.052); o.rotation_euler=(0,0,-s*.25); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); o.data.materials.append(MAT['lack']); o.name='spiegel'; bpy.ops.object.shade_smooth(); ALLE.append(o)
    a,b_=sorted((s*.80,s*.95)); kiste('arm',a,b_,.855,.872,.56,.62,'schwarz',.004,lambda x,y,z:(x,y+(.05 if abs(x)>.9 else 0),z))
# Radlaufkanten
for z in(ZR,ZF):
    for s in(1,-1):
        V=[];F=[];A=np.linspace(-.12,math.pi+.12,41); r=RAD+.045
        for a in A:
            yy,zz=RAD+.012+r*math.sin(a),z+r*math.cos(a); us=np.linspace(.40,.90,120); q=S(zz,us); i=np.argmin(abs(q[:,1]-yy)); x=q[i,0]
            for dr,dx in((0,-.05),(-.006,.004),(.012,.006),(.016,-.004)): V.append([s*(x+dx),RAD+.012+(r+dr)*math.sin(a),z+(r+dr)*math.cos(a)])
        for i in range(40):
            for j in range(3): F.append([i*4+j,i*4+j+1,(i+1)*4+j+1,(i+1)*4+j])
        o=ob('kante',V,F,'schwarz'); normalen(o)
# ---------- Rad (Achse x, aussen +x) ----------
RADT=[]
def lathe(L,m,n=48):
    V=[];F=[];k=len(L)
    for a in np.linspace(0,2*math.pi,n,endpoint=False): V+=[[x,r*math.sin(a),r*math.cos(a)] for x,r in L]
    for i in range(n):
        for j in range(k-1): F.append([i*k+j,i*k+j+1,((i+1)%n)*k+j+1,((i+1)%n)*k+j])
    o=ob('rad',V,F,m); normalen(o); ALLE.remove(o); RADT.append(o); return o
lathe([(-.15,.265),(-.155,.30),(-.14,.342),(-.11,.357),(0,.36),(.11,.357),(.14,.342),(.152,.30),(.146,.272)],'gummi'); lathe([(.146,.274),(.150,.266),(.138,.256),(.10,.247),(-.14,.250)],'felge'); lathe([(.05,.0),(.05,.175)],'scheibe'); lathe([(.045,.178),(.03,.178)],'scheibe')
lathe([(.128,0),(.128,.03),(.112,.055),(.06,.06)],'felge',24)
for k in range(10):
    a0=2*math.pi*(k//2)/5+(-.17 if k%2 else .17); V=[]
    for r,b_,x,d in((.045,.017,.118,a0*0),(.14,.012,.112,0),(.252,.014,.136,0)):
        a=2*math.pi*(k//2)/5+((-1 if k%2 else 1)*(.10+.12*(r/.25))); 
        for dx,db in((0,-1),(.0,1),(-.028,1),(-.028,-1)): V.append([x+dx,r*math.sin(a)+db*b_*math.cos(a),r*math.cos(a)-db*b_*math.sin(a)])
    F=[[i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j] for i in range(2) for j in range(4)]; o=ob('speiche',V,F,'felge',False); normalen(o); mod(o,'BEVEL',width=.004,segments=2,limit_method='ANGLE'); ALLE.remove(o); RADT.append(o)
ZA=[]; V=[]; F=[]; A=np.linspace(2.6,3.7,9)      # Bremssattel hinten am Rad
for a in A:
    for x,r in((.075,.10),(.075,.195),(.0,.195),(.0,.10)): V.append([x,r*math.sin(a),r*math.cos(a)])
for i in range(8):
    for j in range(4): F.append([i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j])
F+=[[0,1,2,3],[32,33,34,35]]; o=ob('zange',V,F,'zange'); normalen(o); mod(o,'BEVEL',width=.006,segments=2,limit_method='ANGLE'); ALLE.remove(o); ZA.append(o)
def eins(L,n):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L: o.select_set(True)
    bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); o=bpy.context.object; o.name=n; o.data.name=n; return o
A=eins(ALLE,'auto'); Rr=eins(RADT,'rad'); Z=eins(ZA,'zange')
for o in(A,Rr,Z):
    b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b,faces=[f for f in b.faces if len(f.verts)>4]); b.to_mesh(o.data); b.free()
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_auto_smooth(angle=math.radians(38)); 
    for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
    print(o.name,len(o.data.vertices),sum(len(p.vertices)-2 for p in o.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/auto/sport.blend')
