"""Hausfronten am Rathausplatz Stein am Rhein: python3 tools/prep_fronten_stein.py <arbeitsordner> -> data/stein.json [x, z, tx, tz, y, Achsbreite, Stockhöhe, Achsen, Stockwerke, Bauart, Zufall]"""
import json,sys,numpy as np,shapely
R=sys.argv[1]; F=json.load(open(f'{R}/work/fronts_raw.json')); E0,N0=2689500,1283500
# freie Fläche: Platz und Understadt; eine Front zählt, wenn ihre Mitte daran liegt und sie dorthin schaut
A=shapely.LineString([(17030+a/4,3560+b/4) for a,b in [(300,280),(420,390),(560,520),(645,630),(690,740),(745,830),(810,890),(835,960),(790,1080),(770,1130)]]).buffer(17).union(shapely.LineString([(17030+a/4,3560+b/4) for a,b in [(810,890),(930,925),(1100,930),(1180,900)]]).buffer(12)); O=[]
from pyogrio import raw
g=raw.read(f'{R}/work/tlm_orig.gpkg',layer='fp',bbox=(2706500,1279550,2706950,1280000))[2]; H=shapely.union_all([shapely.make_valid(shapely.force_2d(shapely.from_wkb(q))) for q in g]).buffer(-.5)
for f in F:
    x,z=f[0]-E0,N0-f[1]; tx,tz=f[2],-f[3]; w=f[4]*f[7]; n=np.array([-tz,tx]); c=np.array([x+tx*w/2,z+tz*w/2])
    if w<3 or not (17030<x<17400 and 3500<z<3900): continue
    if not A.contains(shapely.Point(c+n*3)) or f[5]*f[8]<4.5: continue
    if any(H.contains(shapely.Point(E0+q[0],N0-q[1])) for q in (c+n*1.6,c+n*3,c+n*4.5)) or f[5]*f[8]<6: continue
    if any(abs(o[2]*tx+o[3]*tz)>.98 and o[2]*tx+o[3]*tz>0 and np.hypot(o[0]+o[2]*o[5]*o[7]/2-c[0],o[1]+o[3]*o[5]*o[7]/2-c[1])<min(w,o[5]*o[7])*.6 for o in O): continue
    O.append([round(x,2),round(z,2),tx,round(tz,2),round(f[6]-380,2),f[4],f[5],f[7],f[8],f[9],f[10]])
json.dump(O,open('data/stein.json','w'),separators=(',',':')); print(len(O)); [print(o) for o in O]
