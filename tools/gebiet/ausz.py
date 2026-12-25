import pyogrio, sys
from pyogrio import raw
G='/home/claude/dl/tlm/SWISSTLM3D_2026_LV95_LN02.gpkg'; O='work/tlm_orig.gpkg'; B=(2671000,1266000,2709500,1297000)
import os
if os.path.exists(O): os.remove(O)
M={'bb':'tlm_bb_bodenbedeckung','sied':'tlm_namen_siedlungsname','str':'tlm_strassen_strasse','npkt':'tlm_namen_name_pkt','fp':'tlm_bauten_gebaeude_footprint','nutz':'tlm_areale_nutzungsareal','frei':'tlm_areale_freizeitareal','halt':'tlm_oev_haltestelle','bbc':None,'sname':'tlm_strassen_strassenname','snl':'tlm_strassen_strassenname_strasse'}
for l,s in M.items():
    if s is None: s,kw='tlm_bauten_gebaeude_footprint',dict(bbox=(2690600,1286160,2690760,1286270))
    elif l in('sname','snl'): kw=dict(read_geometry=False)
    else: kw=dict(bbox=B)
    m,f,g,fl=raw.read(G,layer=s,**kw); n=list(m['fields']); print(l,len(fl[0]),n[-6:],m.get('geometry_type'),flush=True)
    old=list(pyogrio.read_info('/home/claude/work/tlm_orig.gpkg',layer=l)['fields'])
    miss=[x for x in old if x not in n]; 
    if miss: print('  fehlt',miss)
    cols=[n.index(x) for x in old if x in n]; kw2={} if g is None else dict(geometry=g,geometry_type=pyogrio.read_info('/home/claude/work/tlm_orig.gpkg',layer=l)['geometry_type'],crs='EPSG:2056')
    if g is None: raw.write(O,geometry=None,field_data=[fl[i] for i in cols],fields=[old[k] for k in range(len(cols))],layer=l,driver='GPKG',append=os.path.exists(O))
    else: raw.write(O,field_data=[fl[i] for i in cols],fields=[x for x in old if x in n],layer=l,driver='GPKG',append=os.path.exists(O),**kw2)
