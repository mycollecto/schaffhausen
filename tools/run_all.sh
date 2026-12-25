set -e
cd /home/claude
python3 -I scripts/prep_raster.py work/area.wkt > work/raster.log 2>&1
python3 -I - <<'PY'
import numpy as np, json
D='out/data'; T=json.load(open(f'{D}/raster_tiles.json'))
H={t:np.fromfile(f'{D}/h_{t}.bin','<u2').reshape(251,251).astype('f8') for t in T}
k=lambda e,n: f'{e}_{n}'
for t in T:
    e,n=map(int,t.split('_')); a=H[t]
    r=k(e+1,n)
    if r in H: m=(a[:,-1]+H[r][:,0])/2; a[:,-1]=m; H[r][:,0]=m
    u=k(e,n+1)
    if u in H: m=(a[0,:]+H[u][-1,:])/2; a[0,:]=m; H[u][-1,:]=m
for t in T: np.round(H[t]).astype('<u2').tofile(f'{D}/h_{t}.bin')
print('edges', len(T))
PY
python3 -I scripts/prep_buildings.py work/area.wkt > work/bld.log 2>&1
python3 -I - <<'PY'
import json
D='out/data'; R=json.load(open(f'{D}/raster_tiles.json')); B=json.load(open(f'{D}/building_tiles.json'))
old=json.load(open(f'{D}/index.json'))
idx={'origin':old['origin'],'tiles':[{'id':t,'b':t in B,'tris':B.get(t,{}).get('t',0)} for t in R]}
json.dump(idx,open(f'{D}/index.json','w')); print('index', len(R))
PY
python3 -I scripts/prep_ortho_hr.py > work/ortho_hr.log 2>&1
python3 -I scripts/prep_veg.py > work/veg.log 2>&1
python3 -I scripts/prep_tlm.py > work/tlm.log 2>&1
python3 -I scripts/prep_roads.py > work/roads.log 2>&1
python3 -I scripts/prep_labels.py > work/labels.log 2>&1
echo ALLDONE
python3 scripts/prep_poi.py
python3 scripts/prep_osm.py
