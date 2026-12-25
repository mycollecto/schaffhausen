set -e
cd /home/claude; python3 scripts/prep_ramps.py; python3 scripts/prep_cover0.py
for k in 1 2; do python3 scripts/prep_roads.py; cp out/data/roads.json schaffhausen/data/; python3 scripts/prep_fit.py schaffhausen/data; python3 scripts/prep_tunnel.py schaffhausen/data/world.json; cp schaffhausen/data/world.json out/data/; done
python3 scripts/prep_buildings.py work/area.wkt > work/bld.log; python3 scripts/prep_fit.py schaffhausen/data > work/fit.log; python3 scripts/prep_fronts.py schaffhausen/data/world.json; cp schaffhausen/data/world.json out/data/
