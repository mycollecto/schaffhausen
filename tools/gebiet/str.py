import shutil,numpy as np,json,shapely,pyogrio
from pyogrio import raw
shutil.copy('work/tlm_orig.gpkg','work/tlm_sh.gpkg'); neu=set(json.load(open('work/kacheln.json'))['neu'])
m,_,ga,fa=raw.read('/home/claude/stein/work/tlm_sh.gpkg',layer='str'); m2,_,gb,fb=raw.read('work/tlm_orig.gpkg',layer='str'); n=list(m['fields']); n2=list(m2['fields'])
A=set(str(u).split('|')[0] for u in fa[n.index('uuid')]); U=fb[n2.index('uuid')]; G=shapely.from_wkb(gb); T=shapely.STRtree([shapely.box(int(t[:4])*1000,int(t[5:])*1000,int(t[:4])*1000+1000,int(t[5:])*1000+1000) for t in neu]); ok=np.zeros(len(G),bool); ok[np.unique(T.query(G,predicate='intersects')[0])]=True
pick=np.array([j for j in range(len(G)) if ok[j] and U[j] not in A],dtype=int); print(len(ga),len(gb),'neu',len(pick))
raw.write('work/tlm_sh.gpkg',np.concatenate([ga,gb[pick]]),[np.concatenate([fa[i],fb[n2.index(x)][pick]]) for i,x in enumerate(n)],n,layer='str',driver='GPKG',geometry_type=m['geometry_type'],crs='EPSG:2056')
print(pyogrio.read_info('work/tlm_sh.gpkg',layer='str')['features'])
