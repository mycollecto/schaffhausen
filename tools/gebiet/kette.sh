set -e
idx() { python3 - "$1" <<'PY'
import json,sys,os
k=json.load(open('work/kacheln.json')); old=json.load(open('/home/claude/out/data/index.json')); L=k['neu']+(k['rand'] if sys.argv[1]=='alle' else [])
json.dump({'origin':old['origin'],'tiles':[{'id':t,'b':os.path.exists(f'out/data/b_{t}.bin')} for t in L]},open('out/data/index.json','w'))
PY
}
idx alle
echo roads; [ -f work/area_n.wkt ] && cp work/area_n.wkt work/area.wkt; cp work/area.wkt work/area_n.wkt; cp work/area_w.wkt work/area.wkt; python3 scripts/prep_roads.py > logs/roads.log 2>&1; cp work/area_n.wkt work/area.wkt
echo bld1; python3 scripts/prep_buildings.py work/area.wkt > logs/bld.log 2>&1; idx alle
echo fit1; python3 scripts/prep_fit.py schaffhausen/data > logs/fit1.log 2>&1
echo bld2; python3 scripts/prep_buildings.py work/area.wkt > logs/bld2.log 2>&1
echo fit2; python3 scripts/prep_fit.py schaffhausen/data > logs/fit2.log 2>&1
idx alle
echo FERTIG
