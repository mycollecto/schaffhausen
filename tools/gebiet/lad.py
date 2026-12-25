import shapely,numpy as np
from shapely import wkt
from pyproj import Transformer
TR=Transformer.from_crs(4326,2056,always_xy=True); A=wkt.loads(open('work/area.wkt').read()).buffer(300)
import shutil,json,os,subprocess,glob,zipfile,urllib.request
d=json.load(open('work/items.json'))
for f in d['ch.swisstopo.swissbuildings3d_3_0']:
    k=f['key']; 
    if '-' not in k or not A.intersects(shapely.transform(shapely.box(*f['bbox']),lambda c:np.c_[TR.transform(c[:,0],c[:,1])])): continue
    if glob.glob(f'work/bld/*{k}.csv'): continue
    u=next(v for a,v in f['assets'].items() if 'gdb' in a); os.makedirs(f'dl/{k}',exist_ok=True); urllib.request.urlretrieve(u,f'dl/{k}/a.zip'); zipfile.ZipFile(f'dl/{k}/a.zip').extractall(f'dl/{k}')
    g=glob.glob(f'dl/{k}/*.gdb')[0]; o=f'work/bld/swissBUILDINGS3D_3-0_{k}.csv'
    r=subprocess.run(['ogr2ogr','-f','CSV',o,g,'Building_solid','-lco','GEOMETRY=AS_WKT','-select','EGID,GEBAEUDE_NUTZUNG,OBJEKTART,GELAENDEPUNKT,DACH_MAX,NAME_KOMPLETT'],capture_output=True,text=True); 
    t=open(o).read(); i=t.index('\n'); open(o,'w').write('SHAPE,EGID,GEBAEUDE_NUTZUNG,OBJEKTART,GELAENDEPUNKT,DACH_MAX,NAME_KOMPLETT'+t[i:]); shutil.rmtree(f'dl/{k}'); print(k,os.path.getsize(o),t[:i],r.stderr[:200],flush=True)
