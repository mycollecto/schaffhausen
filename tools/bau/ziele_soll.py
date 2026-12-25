"""Vergleichswerte suchen: python3 tools/bau/ziele_soll.py > /tmp/kandidaten.txt
Listet je Ziel gleichnamige und benachbarte Objekte aus swissTLM3D (Namen, Gebäude, Einzelobjekte, Areale, Haltestellen), dem Suchdienst von swisstopo und OpenStreetMap (vorhandener Auszug).
Was stimmt, wird von Hand in ziele_soll.json eingetragen; ziele_pruefen.mjs vergleicht damit. Schreibt selbst nichts."""
import json,sqlite3,re,subprocess,sys,urllib.request,urllib.parse
from shapely import wkb
TLM='/home/claude/dl/tlm/SWISSTLM3D_2026_LV95_LN02.gpkg'; OSM='/home/claude/work/osm/export.json'; E0,N0=2689500,1283500
Z=json.loads(subprocess.check_output(['node','-e',"""const fs=require('fs');(async()=>{const{SEHENSWERT}=await import(process.cwd()+'/ziele.js');const pl=Function('return '+fs.readFileSync('main.js','utf8').match(/const PL = (\\[\\[.*?\\]\\]);/)[1])();const m=new Map();for(const z of [...SEHENSWERT.flatMap(g=>g[1]),...pl])m.set(z[0],z);console.log(JSON.stringify([...m.values()]))})()"""]))
def geom(b): return wkb.loads(bytes(b[8+{0:0,1:32,2:48,3:48,4:64}[(b[3]>>1)&7]:]))
def lv95(la,lo):
    p=(la*3600-169028.66)/1e4; l=(lo*3600-26782.5)/1e4
    return 2600072.37+211455.93*l-10938.51*l*p-.36*l*p*p-44.54*l**3, 1200147.07+308807.95*p+3745.25*l*l+76.63*p*p-194.56*l*l*p+119.79*p**3
O=[]; c=sqlite3.connect('file:'+TLM+'?mode=ro',uri=True); X0,X1,Y0,Y1=2674500,2708500,1278000,1293500
for t in 'tlm_namen_siedlungsname_zentrum tlm_namen_siedlungsname tlm_namen_flurname tlm_namen_name_pkt tlm_name_gelaendename tlm_namen_gebietsname tlm_bauten_gebaeude_footprint tlm_eo_einzelobjekt tlm_areale_freizeitareal tlm_areale_nutzungsareal tlm_oev_haltestelle tlm_gewaesser_stehendes_gewaesser tlm_areale_verkehrsareal'.split():
    q=f'"{t}"'; w=f' join "rtree_{t}_geom" r on r.id=a.id where r.maxx>{X0} and r.minx<{X1} and r.maxy>{Y0} and r.miny<{Y1}'
    for g,n,a in c.execute(f"select a.geom,a.name,a.objektart from {q} a{w}"):
        if n or a in('Aussichtsturm','Turm','Brunnen','Triangulationspyramide','Sakrales Gebaeude','Sakraler Turm','Schloss','Burg','Historische Baute','Kapelle','Turm'): p=geom(g).centroid; O.append((n or '',str(a),p.x-E0,N0-p.y,t[4:]))
for e in json.load(open(OSM))['elements']:
    t=e.get('tags',{}); 
    if 'lat' in e and (t.get('name') or t.get('amenity')=='fountain'): E,N=lv95(e['lat'],e['lon']); O.append((t.get('name',''),t.get('tourism') or t.get('historic') or t.get('amenity') or '',E-E0,N0-N,'OSM'))
STOP={'haus','zum','zur','am','im','st','der','die','kirche','kloster','schloss','museum','stein','rhein','turm','bei','zu','burg','insel'}
for n,x,z in Z:
    w=[v for v in re.split(r'[^a-zäöüéè]+',n.lower()) if len(v)>2 and v not in STOP] or [n.lower()]
    H=[(((o[2]-x)**2+(o[3]-z)**2)**.5,o) for o in O]; a=sorted([h for h in H if h[0]<4000 and any(v[:7] in h[1][0].lower() for v in w)])[:7]; b=sorted([h for h in H if h[0]<45 and h not in a])[:4]
    try:
        u='https://api3.geo.admin.ch/rest/services/api/SearchServer?'+urllib.parse.urlencode(dict(searchText=n,type='locations',origins='gazetteer,address',sr=2056,bbox=f'{X0},{Y0},{X1},{Y1}',limit=5)); G=[(re.sub('<[^>]+>','',r['attrs']['label']),r['attrs']['y']-E0,N0-r['attrs']['x']) for r in json.load(urllib.request.urlopen(u,timeout=20))['results']]
    except Exception as ex: G=[('FEHLT '+str(ex),0,0)]
    print(f'\n== {n} ({x}, {z})'); [print(f'  {d:5.0f} m  {o[0]} [{o[1]}; {o[4]}] ({o[2]:.0f}, {o[3]:.0f})') for d,o in a+b]; [print(f'  {((g[1]-x)**2+(g[2]-z)**2)**.5:5.0f} m  geo.admin: {g[0]} ({g[1]:.0f}, {g[2]:.0f})') for g in G]
