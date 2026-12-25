"""Schulen, Sportstätten, Haltestellen -> world.json labels + lm.poi (run after prep_labels)."""
import json, shapely
from pyogrio import raw
D='out/data'; w=json.load(open(f'{D}/world.json')); idx=json.load(open(f'{D}/index.json')); E0,N0=idx['origin']
AREA=shapely.from_wkt(open('work/area.wkt').read())
def rd(l,cols):
    m,f,g,fl=raw.read('work/tlm_sh.gpkg',layer=l,columns=cols); 
    return [(dict(zip(m['fields'] if isinstance(m,dict) else cols,[c[i] for c in fl])), shapely.force_2d(shapely.from_wkb(g[i]))) for i in range(len(g))]
poi=[]; lab_small=[]; lab_big=[]
P=lambda x,y:[round(x-E0,1),round(N0-y,1)]
existing={l['n'] for l in w['lm']['labels']}
# Haltestellen
for a,gm in rd('halt',['objektart','name']):
    if not AREA.contains(gm): continue
    t={'Haltestelle Bus':'b','Haltestelle Bahn':'t','Haltestelle Schiff':'w'}[a['objektart']]
    nm=a['name'] or ''; short=nm.split(', ',1)[1] if ', ' in nm else nm
    kind={'b':'Bushaltestelle','t':'Bahnhof','w':'Schiffsstation'}[t]
    poi.append({'t':t,'p':P(gm.x,gm.y),'n':short})
    lab_small.append({'n':f'{kind} · {short}','p':P(gm.x,gm.y),'r':12})
# Schulen
for a,gm in rd('nutz',['objektart','name']):
    if a['objektart']!='Schul- und Hochschulareal' or not gm.intersects(AREA): continue
    c=gm.representative_point(); nm=a['name'] or 'Schulareal'
    poi.append({'t':'s','p':P(c.x,c.y),'n':nm})
    if nm not in existing: lab_big.append({'n':nm,'p':P(c.x,c.y),'r':round(min(90,max(30,(gm.area**.5)/1.6)))})
# Sport
for a,gm in rd('frei',['name','objektart']):
    if a['objektart'] not in('Sportplatzareal','Schwimmbadareal') or not gm.intersects(AREA): continue
    c=gm.representative_point(); nm=a['name'] or ('Sportplatz' if a['objektart']=='Sportplatzareal' else 'Schwimmbad')
    poi.append({'t':'p','p':P(c.x,c.y),'n':nm})
    if nm not in existing: lab_big.append({'n':nm,'p':P(c.x,c.y),'r':round(min(90,max(30,(gm.area**.5)/1.6)))})
# Ämter, Behörden, Firmen, öffentliche Orte (Adressen via swisstopo-Adressverzeichnis)
PUB=[('a','Regierungsgebäude · Staatskanzlei',2689774.0,1283422.3),('a','Schaffhauser Polizei',2689818.3,1283396.8),('a','Obergericht',2689694.0,1283383.0),
 ('a','Kant. Finanzdepartement',2690062.5,1285530.6),('a','Kant. Volkswirtschaftsdepartement',2689394.8,1284440.3),('a','Gemeindehaus Neuhausen',2688682.8,1281859.5),
 ('o','Post Schaffhausen 1',2689654.0,1283709.5),('o','Schaffhauserland Tourismus · Visitor Centre',2689753.8,1283536.5),('k','Stadttheater',2689694.0,1283472.5),
 ('s','Kantonsschule',2690046.5,1283924.6),('s','BBZ Berufsbildungszentrum',2689450.3,1283864.0),('s','HKV Handelsschule KV',2690007.8,1283355.1),('s','Pädagogische Hochschule',2690560.8,1284787.8),
 ('c','Schaffhauser Kantonalbank',2689787.5,1283847.4),('c','Raiffeisenbank',2689649.0,1283702.0),('c','Unilever',2689535.5,1283718.3),('c','Cilag · Johnson & Johnson',2690193.0,1285283.8),('c','SIG Areal',2688478.8,1281622.4),
 ('c','IWC Schaffhausen',2690018,1283339),('c','ABB',2690270.2,1284909.0),('c','Georg Fischer',2690420.3,1284911.3)]
for t,nm,x,y in PUB:
    poi.append({'t':t,'p':P(x,y),'n':nm})
    if nm not in existing: lab_small.append({'n':nm,'p':P(x,y),'r':18})
for a,gm in rd('nutz',['objektart','name']):
    if a['objektart'] not in('Oeffentliches Parkareal','Friedhof') or not a['name'] or not gm.intersects(AREA): continue
    c=gm.representative_point(); nm=a['name']; t='g' if a['objektart'].startswith('Oeff') else 'h'
    poi.append({'t':t,'p':P(c.x,c.y),'n':nm})
    if nm not in existing: lab_big.append({'n':nm,'p':P(c.x,c.y),'r':round(min(90,max(30,(gm.area**.5)/1.6)))})
seen=set()
for a,gm in rd('fp',['objektart','name']):
    nm=a['name']
    if not nm or nm in seen or not gm.intersects(AREA): continue
    if not any(k in nm for k in ('Arena','300m','50m','30m','25m','Stadion')): continue
    seen.add(nm); c=gm.representative_point()
    if any(k in nm for k in ('300m','50m','30m','25m')): nm='Schiessanlage '+' '.join(x for x in nm.split(' ') if not x[0].isdigit())
    if any(nm in e or e in nm for e in existing): poi.append({'t':'p','p':P(c.x,c.y),'n':nm}); continue
    poi.append({'t':'p','p':P(c.x,c.y),'n':nm})
    if nm not in existing: lab_big.append({'n':nm,'p':P(c.x,c.y),'r':60})
L=w['lm']['labels']; food=[l for l in L if l['n'].endswith('· Restaurant')]; rest=[l for l in L if not l['n'].endswith('· Restaurant')]
w['lm']['labels']=food+lab_small+rest+lab_big
w['lm']['poi']=poi
json.dump(w,open(f'{D}/world.json','w'),separators=(',',':'))
import collections; print(collections.Counter(p['t'] for p in poi), len(w['lm']['labels']))
print([p['n'] for p in poi if p['t'] in 'sp'])
# Altstadt mask polygon for ground shader
m_,f_,g_,fl_=raw.read('work/tlm_sh.gpkg',layer='sied',where="name='Altstadt'")
alt=shapely.union_all([shapely.force_2d(shapely.from_wkb(x)) for x in g_]).buffer(8).simplify(3)
polys=[alt] if alt.geom_type=='Polygon' else list(alt.geoms)
w['lm']['alt']=[[[round(x-E0,1),round(N0-y,1)] for x,y in pg.exterior.coords] for pg in polys]
json.dump(w,open(f'{D}/world.json','w'),separators=(',',':')); print('alt',len(polys),sum(len(a) for a in w['lm']['alt']))
# ship route along the Rhine east of the Schifflände (midpoints of water cross-sections)
W=shapely.union_all([shapely.Polygon(p[0],p[1:]).buffer(0) for p in w['water']])
pts=[]
for E in range(2690150,2692900,60):
    x=E-E0; seg=W.intersection(shapely.LineString([(x,-800),(x,800)])); segs=[g for g in getattr(seg,'geoms',[seg]) if g.length>40]
    if not segs: continue
    s_=min(segs,key=lambda g:abs(g.centroid.y-pts[-1][1])) if pts else max(segs,key=lambda g:g.length); pts.append([round(x,1),round(s_.centroid.y,1)])
w['lm']['shipPath']=pts
json.dump(w,open(f'{D}/world.json','w'),separators=(',',':')); print('ship',len(pts))
