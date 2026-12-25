"""Blitzer und Tempolimiten. Quelle: © OpenStreetMap-Mitwirkende, ODbL, Stand 22.12.2026 (Abfrage über overpass-turbo.eu).
Schreibt data/blitzer.json und data/limiten.json."""
import json, math
from pyproj import Transformer
T=Transformer.from_crs(4326,2056,always_xy=True)
def xz(lat,lon): e,n=T.transform(lon,lat); return e-2689500,1283500-n
R=json.load(open('data/roads.json')); W=json.load(open('data/world.json')); N=R['_names']
CAM=[(1431202326,47.6852788,8.6206832,50),(2107704893,47.6901618,8.6544722,50),(2608586628,47.6925083,8.6254009,60),(4259422723,47.6931648,8.6266866,50),(4259422724,47.6929955,8.6269041,50),(5728877432,47.6935563,8.6296613,50),(11739929842,47.6920281,8.6256106,60)]
S=[]
for t,L in R.items():
    if len(t)!=9: continue
    te,tn=map(int,t.split('_')); mx=te*1000+500-2689500; mz=1283500-tn*1000-500
    for q in L:
        if q[0] in (1,2) or q[1]<45 or q[0]==4 and q[1]<60: continue
        P=[(mx+q[3][i]/10,mz+q[3][i+1]/10) for i in range(0,len(q[3]),2)]
        for a,b in zip(P,P[1:]): S.append((a,b,q[1]/10,N[q[4]] if q[4]>=0 else '',None))
for b in W['bridges']:
    if b['w']>=4.5:
        for p,q in zip(b['p'],b['p'][1:]): S.append(((p[0],p[2]),(q[0],q[2]),b['w'],'Brücke',(p[1],q[1])))
def nah(x,z,ok=lambda s:True):
    r=None
    for s in S:
        if not ok(s): continue
        (ax,az),(bx,bz)=s[0],s[1]; dx,dz=bx-ax,bz-az; l=math.hypot(dx,dz)
        if l<.5: continue
        u=max(0,min(1,((x-ax)*dx+(z-az)*dz)/l/l)); d=math.hypot(x-ax-dx*u,z-az-dz*u)
        if r is None or d-s[2]/2<r[0]: r=(d-s[2]/2,d,(ax+dx*u,az+dz*u),(dx/l,dz/l),s[2],s[3],None if s[4] is None else s[4][0]+(s[4][1]-s[4][0])*u)
    return r
out=[]
for i,la,lo,v in CAM:
    x,z=xz(la,lo); r=nah(x,z); n=nah(x,z,lambda s:s[3] not in('','Brücke'))
    q=r[2]; d=r[1]; w=r[4]; ox,oz=(x-q[0],z-q[1]); l=math.hypot(ox,oz)
    if l<w/2+1.1:                                     # Knoten liegt auf der Fahrbahn: an den rechten Rand stellen
        if l<.3: ox,oz,l=-r[3][1],r[3][0],1
        x,z=q[0]+ox/l*(w/2+1.1),q[1]+oz/l*(w/2+1.1)
    if r[6] is not None and w>10.5:                    # auf der Autobahnbrücke: an den Deckrand
        ox,oz=x-q[0],z-q[1]; l=math.hypot(ox,oz); x,z=q[0]+ox/l*(w/2+.15),q[1]+oz/l*(w/2+.15)
    name='N4, Rheinbrücke' if r[6] is not None and w>10.5 else n[5] if n and n[1]<45 else ''
    o=dict(n=name,x=round(q[0],1),z=round(q[1],1),dx=round(r[3][0],3),dz=round(r[3][1],3),w=w,l=v,px=round(x,1),pz=round(z,1),osm=i)
    if r[6] is not None: o['y']=round(r[6],2)
    out.append(o); print(o,round(d,1))
for o in out: o['ort']='a' if o['n'].startswith('N4') else 'i'      # a = Autostrasse/ausserorts (N4 ist in swissTLM3D eine Autostrasse), i = innerorts
json.dump(out,open('data/blitzer.json','w'),ensure_ascii=False,separators=(',',':'))
S50="Adlerstrasse;Alpenstrasse;Bachstrasse;Badische Bahnhofstrasse;Bahnhofstrasse;Bahnsteigstrasse;Bahnstrasse;Bahntalstrasse;Birchzelgstrasse;Breitenaustrasse;Buchenstrasse;Buchthalerstrasse;Buchweg;Büsingerstrasse;Charlottenweg;Chlaffentalstrasse;Dachsenerstrasse;Diessenhoferstrasse;Dorfstrasse;Durstgrabenstrasse;Ebnatstrasse;Echostrasse;Emmersbergstrasse;Felsgasse;Feuerthaler Brücke;Fischerhäuserstrasse;Fischerhölzlistrasse;Flurlingerweg;Frauengasse;Fulachbrücke;Fulachstrasse;Geissbergstrasse;Gewerbestrasse;Grabenstrasse;Grubenstrasse;Grünaugasse;Gründenstrasse;Grütstrasse;Güterstrasse;Haldenweg;Hardweg;Hauptstrasse;Hintersteig;Hochstrasse;Hohlenbaumstrasse;Hohrainstrasse;Im Radacker;Kesselstrasse;Kirchstrasse;Kirchweg;Klausweg;Klettgauerstrasse;Klosterstrasse;Kreuzgasse;Landstrasse;Langrietstrasse;Laufenerstrasse;Lauferstrasse;Lochstrasse;Moserstrasse;Mörlerstrasse;Mühlenstrasse;Mühlentalstrasse;Neustrasse;Nohlstrasse;Nordstrasse;Nüsatzstrasse;Obertor;Poststrasse;Quaistrasse;Querstrasse;Randenstrasse;Rheinfallstrasse;Rheinhaldenstrasse;Rheinhardstrasse;Rheinhofgässchen;Rheinstrasse;Rheinuferstrasse;Rheinweg;Rietstrasse;Rosenbergstrasse;Rundbuckstrasse;Rütiweg;Schaffhauserstrasse;Scheibenstandweg;Schlagbaumstrasse;Schulstrasse;Schweizerhofweg;Schönenbergbrücke;Schützenstrasse;Sonnenburggutstrasse;Spitalstrasse;Spitzstrasse;Stadtweg;Steigstrasse;Steinerbergstrasse;Stimmerstrasse;Stokarbergstrasse;Tobeläckerstrasse;Toggenburgstrasse;Uhwieserstrasse;Urwerf;Victor von Bruns-Strasse;Vogelsang;Vogelsangstrasse;Vorderenge;Wassergasse;Weinbergstrasse;Weinsteig;Widlenstrasse;Wildenstieg;Winterthurerstrasse;Zentralstrasse;Zollstrasse;Zürcherstrasse".split(';')
S20="Akazienstrasse;Arthur Moser-Strasse;Beckenstube;Blumenaustrasse;Felsenaustrasse;Florastrasse;Fäsenstaubstrasse;Gartenstrasse;Holzbrunnenstrasse;Kirchhofplatz;Klosterbogen;Krebsbachstrasse;Lunastrasse;Löwensteinstrasse;Mattenstrasse;Münstergasse;Münsterplatz;Neusatzstrasse;Neustadt;Oberstadt;Pfarrhofgasse;Pfrundhausgasse;Sonnenstrasse;Sportweg".split(';')
# Strassen mit wechselnder Limite: Mittelpunkte der OSM-Abschnitte
P="""Industriestrasse 30 .6807541 .6172618;Industriestrasse 30 .6801795 .6181311;Industriestrasse 20 .6796506 .6184388;Industriestrasse 20 .6797984 .6182988;Rheinfallstrasse 50 .6817266 .6180495;Rheinfallstrasse 50 .6808970 .6170891;Rheinfallstrasse 50 .6807681 .6155487;Rheinfallstrasse 50 .6783673 .6104470;Rheinfallstrasse 30 .6775347 .6105864;Rheinfallstrasse 50 .6808090 .6140052;Rheinfallstrasse 50 .6801413 .6123166;Rheinfallstrasse 50 .6771004 .6100731;Rheinfallstrasse 50 .6822054 .6174624;Nohlstrasse 50 .6744043 .6084935;Nohlstrasse 30 .6727246 .6080478;Nohlstrasse 50 .6778460 .6100668;Nohlstrasse 50 .6735149 .6082442;Nohlstrasse 50 .6753272 .6089241;Fischerhäuserstrasse 50 .6951908 .6400774;Fischerhäuserstrasse 50 .6956791 .6410195;Fischerhäuserstrasse 50 .6954690 .6405534;Fischerhäuserstrasse 30 .6957492 .6423108;Fischerhäuserstrasse 30 .6957100 .6435159;Fischerhäuserstrasse 30 .6954933 .6438796;Fischerhäuserstrasse 30 .6952610 .6440737;Fischerhäuserstrasse 30 .6950959 .6446426;Fischerhäuserstrasse 30 .6948263 .6455685;Bachstrasse 50 .6947057 .6383035;Bachstrasse 50 .6954244 .6381962;Bachstrasse 50 .6971182 .6377591;Bachstrasse 50 .6980534 .6369535;Bachstrasse 50 .6992186 .6359925;Bachstrasse 30 .6995669 .6358104;Bachstrasse 30 .6998742 .6357236;Bachstrasse 50 .7001847 .6360169;Bachstrasse 50 .7011970 .6366246;Bahnhofstrasse 30 .6969864 .6318861;Bahnhofstrasse 30 .6976978 .6325913;Bahnhofstrasse 30 .6989010 .6337554;Bahnhofstrasse 30 .6997441 .6345026;Bahnhofstrasse 50 .7000945 .6348380;Bahnhofstrasse 50 .7007171 .6357110;Bahnhofstrasse 50 .6918348 .6454742;Bahnhofstrasse 50 .6890381 .6473915;Klosterstrasse 50 .6942142 .6352009;Klosterstrasse 50 .6937073 .6351210;Klosterstrasse 20 .6946892 .6353364;Klosterstrasse 20 .6950116 .6353833;Klosterstrasse 20 .6952752 .6354086;Moserstrasse 50 .6953313 .6397292;Moserstrasse 30 .6952939 .6380903;Moserstrasse 30 .6954543 .6373404;Rheinhaldenstrasse 30 .6943989 .6467064;Rheinhaldenstrasse 50 .6930024 .6503701;Nordstrasse 50 .7012933 .6269222;Nordstrasse 30 .6987481 .6276171;Nordstrasse 30 .7015043 .6277255;Schaffhauserstrasse 60 .6931314 .6065195;Schaffhauserstrasse 50 .6936928 .6057597;Schaffhauserstrasse 50 .6917129 .6217686;Schaffhauserstrasse 50 .6863878 .6214832""".split(';')
pk={}
for s in P:
    n,v,a,b=s.rsplit(' ',3); x,z=xz(47+float(a),8+float(b)); pk.setdefault(n,[]).append([round(x),round(z),int(v)])
# Strassennamen für die Strecke der neuen Grafik
st=json.load(open('strecke.json')); rt=st['route']
for i,p in enumerate(rt):
    a=rt[i-1] if i else rt[1]; mx_,mz_=(a[0]+p[0])/2,(a[1]+p[1])/2; q=nah(mx_,mz_,lambda s:s[3] not in('','Brücke')); rt[i]=p[:3]+[q[5] if q and q[1]<9 else (rt[i-1][3] if i else '')]
json.dump(st,open('strecke.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(dict(s50=S50,s20=S20,punkte=pk),open('data/limiten.json','w'),ensure_ascii=False,separators=(',',':'))
