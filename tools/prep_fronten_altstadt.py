"""Hausfronten der Altstadt aus den Hauskacheln: python3 tools/prep_fronten_altstadt.py <osm/export.json> -> data/fronten.json; mit ORT=neunkirch (siehe ORTE) -> data/fronten_neunkirch.json
[x, z, tx, tz, y, Achsbreite, Stockhöhe, Achsen, Stockwerke, Bauart (5 Laden, 4 Wohnhaus, 9 ohne Öffnung), Zufall, Farbe, Giebel, Tiefe]
Nur Wände, die auf eine Gasse oder einen Platz schauen. Geknickte Wände eines Hauses werden zu einer Front begradigt. © swisstopo swissBUILDINGS3D"""
import gzip, json, sys, math, os, collections, numpy as np, shapely
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
# Gebiete: Rahmen x0 z0 x1 z1 und die Bauarten, die dort alte Häuser sind (1 = gewöhnliches Wohnhaus, nur in Dorfkernen)
ORTE={'fronten':((-10,-330,640,190),(4,5,10,13)),'neunkirch':((-10080,820,-9700,1130),(1,4,5,8)),'schleitheim':((-11420,-5960,-10800,-5480),(1,4,5)),'thayngen':((5420,-6080,5960,-5640),(1,4,5)),'hallau':((-13180,40,-12600,460),(1,4,5)),'stein':((17000,3560,17420,3930),(4,5,10,13)),'diessenhofen':((8640,470,9180,840),(4,5,10,13)),'wilchingen':((-12620,2700,-12080,3100),(1,4,5)),'rheinau':((-2230,5480,-1760,5800),(1,4,5))}
ORT=os.environ.get('ORT','fronten'); GEB,ARTEN=ORTE[ORT]; IDS=[f'{e}_{n}' for e in range(int((GEB[0]-60+2689500)//1000),int((GEB[2]+60+2689500)//1000)+1) for n in range(int((1283500-GEB[3]-60)//1000),int((1283500-GEB[1]+60)//1000)+1) if os.path.exists(f'data/b_{e}_{n}.bgz')]
AUS=json.load(open('tools/fronten_aus.json'))      # eigene Modelle: [x, z, Radius]
def lade(id):
    b=gzip.open(f'data/b_{id}.bgz').read(); nv,ni,ns=[int(q) for q in np.frombuffer(b[:12],np.uint32)]; o=16
    P=np.frombuffer(b[o:o+nv*6],np.int16).reshape(-1,3)/20.; o+=nv*6; U=np.frombuffer(b[o:o+nv*4],np.int16).reshape(-1,2)/20.; o+=nv*4; C=np.frombuffer(b[o:o+nv*4],np.uint8).reshape(-1,4).astype(int); o+=nv*4+ns*8
    I=np.frombuffer(b[o:],np.uint16 if nv<65536 else np.uint32,ni).reshape(-1,3).astype(int); te,tn=map(int,id.split('_'))
    return np.c_[te*1000+500-2689500+P[:,0],P[:,2]-80,1283500-tn*1000-500-P[:,1]],U,C,I
HAUS=[]; DACH=[]; WAND=[]
for id in IDS:
    p,U,C,I=lade(id); q=p[I]; m=q.mean(1); s=(m[:,0]>GEB[0]-60)&(m[:,0]<GEB[2]+60)&(m[:,2]>GEB[1]-60)&(m[:,2]<GEB[3]+60); I=I[s]; q=q[s]; a=C[I[:,0],3]
    for t in np.flatnonzero(a==255):
        P2=Polygon(q[t][:,[0,2]])
        if P2.area>.02: DACH.append((P2,q[t][:,1].min()))
    n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); L=np.linalg.norm(n,axis=1); ok=(a!=255)&(L>.02)
    last=None; pp=None; h=-1
    for t in np.flatnonzero(a!=255):
        k=tuple(C[I[t,0]]); c=q[t].mean(0)
        if k!=last or math.hypot(c[0]-pp[0],c[2]-pp[2])>25: h+=1; HAUS.append([k,[]])
        last=k; pp=c
        if ok[t] and abs(n[t,1])/L[t]<.2: HAUS[-1][1].append((q[t],n[t]/L[t],U[I[t]]))
DT=shapely.STRtree([d[0] for d in DACH]); DH=np.array([d[1] for d in DACH])
RJ=json.load(open('data/roads.json')); R=[]
for id in IDS:
    te,tn=map(int,id.split('_')); ox=te*1000+500-2689500; oz=1283500-(tn*1000+500)
    for r in RJ.get(id,[]): R.append(LineString(np.array(r[3],float).reshape(-1,2)/10+[ox,oz]))
RT=shapely.STRtree(R)
def ueberdacht(x,z,y): return any(DACH[i][0].covers(Point(x,z)) and DH[i]>y+1.5 for i in DT.query(Point(x,z)))
# Wandstücke je Haus: gleiche Richtung und Ebene zusammenfassen
ST=[]
for hi,(k,W) in enumerate(HAUS):
    if k[3] not in ARTEN or not W: continue
    G=[]; W=sorted(W,key=lambda w:-np.linalg.norm(np.cross(w[0][1]-w[0][0],w[0][2]-w[0][0])))
    for q,n,u in W:
        nh=n[[0,2]]/np.hypot(n[0],n[2]); mid=q.mean(0)[[0,2]]
        # Aussen ist, wo kein Dach ist
        ar=np.linalg.norm(np.cross(q[1]-q[0],q[2]-q[0]))/2
        if ar<.15: continue
        for g in G:
            v=nh if nh@g['n']>0 else -nh
            if v@g['n']>.985 and abs((mid-g['m'])@g['n'])<.35: g['t'].append((q,u)); break
        else: G.append({'n':nh,'m':mid,'t':[(q,u)]})
    for g in G:
        n=g['n']; t=np.array([-n[1],n[0]]); pol=[]
        for q,u in g['t']:
            o=Polygon(np.c_[(q[:,[0,2]]-g['m'])@t,q[:,1]])
            if o.area>.01: pol.append(o.buffer(.06,join_style=2))
        if not pol: continue
        for o in shapely.get_parts(unary_union(pol)):
            a0,y0,a1,y1=o.bounds
            if a1-a0<.5 or y1-y0<3.5: continue
            q,u=g['t'][0]; dv=[(q[j,1]-q[i,1],u[j,1]-u[i,1],q[i,1]-0,u[i,1]) for i in range(3) for j in range(3) if abs(u[j,1]-u[i,1])>.8]
            boden=None
            if dv: d=max(dv,key=lambda e:abs(e[1])); boden=d[2]-d[3]*d[0]/d[1]
            ST.append(dict(h=hi,k=k,n=n,t=t,m=g['m'],o=o,dd=max((q[:,[0,2]]-g['m'])@n for q,u in g['t']) if 0 else np.concatenate([(q[:,[0,2]]-g['m'])@n for q,u in g['t']]),a0=a0,a1=a1,y0=y0,y1=y1,b=boden))
print('Wandstücke',len(ST))
F=[]
def traufe(o,a):      # obere Kante der Wand an der Stelle a
    s=o.intersection(LineString([(a,-99),(a,199)])); return s.bounds[3] if not s.is_empty else None
for s in ST:
    n,t=s['n'],s['t']; c=(s['a0']+s['a1'])/2; y=s['b'] if s['b'] is not None else s['y0']+3
    w=s['a1']-s['a0']
    if s['y0']>y+1.2: continue      # Erker und Aufbauten, die nicht bis zum Boden reichen
    AA=np.linspace(s['a0']+.3,s['a1']-.3,max(4,int(w/.5))) if w>1.2 else np.array([c]); best=None
    for v in (1,-1):      # längstes freies Stück der Wand, davor steht kein Haus
        fr=[not ueberdacht(*(s['m']+t*a+n*v*1.4),y) for a in AA]; i=0
        while i<len(fr):
            if not fr[i]: i+=1; continue
            j=i
            while j+1<len(fr) and fr[j+1]: j+=1
            u0=s['a0'] if i==0 else AA[i]-.2; u1=s['a1'] if j==len(fr)-1 else AA[j]+.2
            if best is None or u1-u0>best[1]-best[0]+.01: best=(u0,u1,v)
            i=j+1
    if best is None: continue
    a0,a1,v=best; N=n*v; T=np.array([N[1],-N[0]]); p0=s['m']+t*a0; p1=s['m']+t*a1      # u nach rechts, von aussen gesehen
    if (p1-p0)@T<0: p0,p1=p1,p0
    H=np.array([q or 0 for q in (traufe(s['o'],a) for a in np.linspace(a0+.08,a1-.08,15))]); med=np.median(H)
    if (H>med-.6).mean()>.6 and H.max()<med+1.2: giebel=False; ho=med if (H>med-.15).mean()>.6 else np.percentile(H[H>med-.6],20)
    else: giebel=True; ho=min(np.median(H[:3]),np.median(H[-3:]))
    if ho<y+3: continue
    F.append(dict(h=s['h'],k=s['k'],p0=p0,p1=p1,N=N,T=T,y=y,ho=ho,g=giebel,d=float(max(0,np.max(s['dd']*v)))))
print('frei stehend',len(F))
DBG=eval(os.environ.get('DBG','None')); GRUND=collections.Counter()
# geknickte Wände begradigen
def begradige(F):
    i=0
    while i<len(F):
        f=F[i]; weiter=False
        for j,g in enumerate(F):
            if i==j or f['T']@g['T']<.985 or abs(f['ho']-g['ho'])>.9 or math.hypot(*(f['p1']-g['p0']))>.55: continue
            a,b=f['p0'],g['p1']; T=(b-a)/np.hypot(*(b-a)); N=np.array([-T[1],T[0]]); pk=f.get('pk',[f['p0'],f['p1']])+g.get('pk',[g['p0'],g['p1']]); d=[(q-a)@N for q in pk]
            if max(d)-min(d)>.75: continue
            F[i]=dict(f,p1=b,T=T,N=N,ho=min(f['ho'],g['ho']),y=(f['y']+g['y'])/2,g=f['g'] or g['g'],pk=pk,d=max(0,max(d),f['d'],g['d'])); del F[j]; weiter=True; i=0; break
        if not weiter: i+=1
    return F
JE={}
for f in F: JE.setdefault(f['h'],[]).append(f)
F=[f for l in JE.values() for f in begradige(l)]
print('begradigt',len(F))
WT=[LineString([f['p0'],f['p1']]) for f in F]; WS=shapely.STRtree(WT); O=[]; HH={}
for f in sorted(F,key=lambda f:-np.hypot(*(f['p1']-f['p0']))):      # gleiche Stockwerkzahl an allen Fronten eines Hauses
    H=f['ho']-f['y']; f['ny']=next((n for h,n in HH.setdefault(f['h'],[]) if abs(h-H)<1.4),None) or max(1,min(6,round((H-.3)/3.3))); HH[f['h']].append((H,f['ny']))
for i,f in enumerate(F):
    w=np.hypot(*(f['p1']-f['p0'])); H=f['ho']-f['y']; c=(f['p0']+f['p1'])/2+f['N']*.7
    if w<1.0 or H<3.2 or not (GEB[0]<c[0]<GEB[2] and GEB[1]<c[1]<GEB[3]): continue
    if any(math.hypot(c[0]-a[0],c[1]-a[1])<a[2] for a in AUS): continue
    r=R[RT.nearest(Point(c))]; q=np.array(r.interpolate(r.project(Point(c))).coords[0]); d=q-c; l=np.hypot(*d); an=l<20 and (l<.5 or d@f['N']/l>.25) and not any(j!=i and WT[j].crosses(LineString([c,q])) for j in WS.query(LineString([c,q])))
    def weite(p):      # freie Strecke vor der Wand
        s=LineString([p,p+f['N']*14]); return min([14]+[s.intersection(WT[j]).distance(Point(p)) for j in WS.query(s) if j!=i and s.intersects(WT[j])])
    fr=sorted(weite(f['p0']+(f['p1']-f['p0'])*e+f['N']*.6) for e in (.2,.5,.8))[1]
    if DBG and DBG[0]<c[0]<DBG[1] and DBG[2]<c[1]<DBG[3]: print(np.round(c,1),'b',round(w,1),'H',round(H,1),'an',an,'l',round(l,1),'frei',round(fr,1))
    if not (an and fr>1.8 or fr>6 and l<45): GRUND['eng']+=1; continue
    ny=f['ny']; sf=H/ny; nx=max(1,round(w/2.55)); st=(5 if f['k'][3]==5 else 4) if w>=1.7 else 9
    O.append([round(f['p0'][0],2),round(f['p0'][1],2),round(f['T'][0],4),round(f['T'][1],4),round(f['y'],2),round(w/nx,3),round(sf,3),nx,ny,st,(f['k'][0]*7+f['k'][1]*13+f['k'][2]*29+f['h'])%997,(f['k'][0]<<16)+(f['k'][1]<<8)+f['k'][2],int(f['g']),round(f.get('d',0),2)])
def doppelt(L):
    aus=[]
    for f in sorted(L,key=lambda f:-f[5]*f[7]*f[6]*f[8]):
        w=f[5]*f[7]
        for g in aus:
            if f[2]*g[2]+f[3]*g[3]<.96: continue
            dx=f[0]-g[0]; dz=f[1]-g[1]; u=dx*g[2]+dz*g[3]; a=-dx*g[3]+dz*g[2]
            if abs(a)<.8 and min(u+w,g[5]*g[7])-max(u,0)>.35*w: break
        else: aus.append(f)
    return aus
n0=len(O); O=doppelt(O); print('doppelt',n0-len(O))
# Läden, Lokale und Dienste mit Eingang an der Gasse: Lage aus OpenStreetMap (ODbL); jeder Punkt gehört zur nächsten Front
def lv(lat,lon):
    p=(lat*3600-169028.66)/1e4; l=(lon*3600-26782.5)/1e4
    return 2600072.37+211455.93*l-10938.51*l*p-.36*l*p*p-44.54*l**3-2689500, 1283500-(1200147.07+308807.95*p+3745.25*l*l+76.63*p*p-194.56*l*l*p+119.79*p**3)
LOKAL={'restaurant','cafe','bar','pub','fast_food','bank','pharmacy','ice_cream','post_office','cinema','theatre','clinic','dentist','doctors'}; laden={}
for e in json.load(open(sys.argv[1]))['elements']:
    g=e.get('tags') or {}; la=e.get('lat') or (e.get('center') or {}).get('lat'); lo=e.get('lon') or (e.get('center') or {}).get('lon')
    art=g.get('shop') or (g.get('amenity') if g.get('amenity') in LOKAL else None)
    if not art or not la or art=='vacant': continue
    x,z=lv(la,lo); b=None; bd=11
    for i,o in enumerate(O):
        w=o[5]*o[7]; u=(x-o[0])*o[2]+(z-o[1])*o[3]; a=(x-o[0])*-o[3]+(z-o[1])*o[2]; d=math.hypot(max(0,-u,u-w),a if a<0 else 1.5*a)+(3 if o[9]==9 else 0)
        if d<bd: bd=d; b=i
    if b is not None and O[b][9]!=9: laden.setdefault(b,[]).append(art)
for i,o in enumerate(O):
    if o[9]!=9: o[9]=5 if i in laden else 4
print('mit Laden',len(laden),sum(map(len,laden.values())))
# Schriftzug nach der Art des Ladens, nie der Name oder eine Marke (Reihenfolge wie SCHILD in fronten.js)
ART=[('bakery','pastry','confectionery','chocolate'),('cafe','coffee','tea','ice_cream'),('restaurant','fast_food'),('bar','pub','wine','alcohol'),('clothes','fashion','boutique','tailor','fashion_accessories'),('shoes',),('books',),('pharmacy','chemist','medical_supply'),('bank',),('optician','hearing_aids'),('jewelry','watches'),('hairdresser',),('florist',),('supermarket','convenience','deli','cheese','butcher','greengrocer','health_food','farm'),('sports','outdoor','bicycle'),('houseware','interior_decoration','furniture','kitchen','bed','gift','department_store'),('toys','games'),('beauty','cosmetics','perfumery','massage','tattoo'),('stationery','copyshop','art','craft','frame'),('travel_agency',),('mobile_phone','electronics','computer','hifi'),('dentist','doctors','clinic')]
for i,o in enumerate(O): o+=[0,next((j+1 for a in laden.get(i,[]) for j,k in enumerate(ART) if a in k),0)]
O=[[float(q) if isinstance(q,(float,np.floating)) else int(q) for q in o] for o in O]
print(GRUND); print('Fronten',len(O),'Meter',round(sum(o[5]*o[7] for o in O))); json.dump(O,open('data/fronten.json' if ORT=='fronten' else f'data/fronten_{ORT}.json','w'),separators=(',',':'))
