"""OpenStreetMap details (© OpenStreetMap contributors, ODbL) -> world.json lm.osm + labels + minimap poi.
Input: work/osm/export.json (Overpass JSON). Run after prep_labels.py and prep_poi.py."""
import json, shapely
from pyproj import Transformer
D='out/data'; w=json.load(open(f'{D}/world.json')); idx=json.load(open(f'{D}/index.json')); E0,N0=idx['origin']
AREA=shapely.from_wkt(open('work/area.wkt').read())
tr=Transformer.from_crs(4326,2056,always_xy=True)
d=json.load(open('work/osm/export.json'))
osm={k:[] for k in ('sig','zeb','water','fount')}   # benches, bins, post boxes, bike racks left out on purpose (performance)
from pyogrio import raw
m_,f_,g_,fl_=raw.read('work/tlm_sh.gpkg',layer='bb',columns=['objektart'])
WALD=shapely.union_all([shapely.force_2d(shapely.from_wkb(g_[i])) for i in range(len(g_)) if fl_[0][i] in ('Wald','Wald offen','Gebueschwald')])
shapely.prepare(WALD)
labels=[]; poi=[]
food_names={l['n'].split(' · ')[0].lower() for l in w['lm']['labels'] if l['n'].endswith('· Restaurant')}
have={l['n'].lower() for l in w['lm']['labels']}
ICON={'pharmacy':'m','hotel':'q','cafe':'e','bar':'r','pub':'r','museum':'u','fuel':'z','viewpoint':'v','ice_cream':'i'}
KIND={'pharmacy':'Apotheke','hotel':'Hotel','cafe':'Café','bar':'Bar','pub':'Pub','museum':'Museum','fuel':'Tankstelle','ice_cream':'Glace','fast_food':'Imbiss','restaurant':'Restaurant','bank':'Bank','guest_house':'Pension','hostel':'Hostel','attraction':'','artwork':'Kunstwerk','viewpoint':'Aussichtspunkt'}
for e in d['elements']:
    if e['type']!='node': continue
    t=e.get('tags',{}); E,N=tr.transform(e['lon'],e['lat'])
    if not AREA.contains(shapely.Point(E,N)): continue
    p=[round(E-E0,1),round(N0-N,1)]
    hw,am,tou=t.get('highway'),t.get('amenity',''),t.get('tourism')
    if hw=='traffic_signals': osm['sig'].append(p)
    if hw=='crossing' and t.get('crossing') not in ('unmarked','no') and t.get('crossing:markings')!='no': osm['zeb'].append(p)
    if 'drinking_water' in am: osm['water'].append(p)
    if am=='fountain': osm['fount'].append(p)
    nm=t.get('name')
    key=am if am in KIND else (tou if tou in KIND else ('shop' if 'shop' in t else None))
    if key in ('shop','fast_food','bank','restaurant','artwork','attraction'): key=key if key in ICON else None   # keep labels only for places people seek out
    if nm and key and nm.lower() not in food_names and nm.lower() not in have:
        kind=KIND.get(key,'') if key!='shop' else ''
        labels.append({'n':(nm+' · '+kind) if kind else nm,'p':p,'r':10 if key!='viewpoint' else 18,'o':1})
    elif key=='viewpoint': labels.append({'n':'Aussichtspunkt','p':p,'r':18,'o':1})
    if key in ICON: poi.append({'t':ICON[key],'p':p,'n':nm or KIND[key]})
w['lm']['osm']=osm
L=w['lm']['labels']; food=[l for l in L if l['n'].endswith('· Restaurant')]; rest=[l for l in L if not l['n'].endswith('· Restaurant')]
small=[l for l in rest if l['n'].startswith(('Bushaltestelle','Bahnhof ·','Schiffsstation'))]; other=[l for l in rest if l not in small]
w['lm']['labels']=food+small+labels+other
w['lm']['poi']=[q for q in w['lm']['poi'] if q['t'] not in ICON.values()]+poi
json.dump(w,open(f'{D}/world.json','w'),separators=(',',':'))
print({k:len(v) for k,v in osm.items()}, 'labels',len(labels),'poi',len(poi))
