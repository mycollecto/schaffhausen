import json,shapely
from shapely.ops import unary_union
have={k for k in json.load(open('/home/claude/schaffhausen/data/roads.json')) if k[:1]=='2'}
F=json.load(open('/tmp/fehlt.json')); neu=[t for t in F if t not in have]
rand=sorted({f'{int(t[:4])+i}_{int(t[5:])+j}' for t in neu for i in(-1,0,1) for j in(-1,0,1)}&have)
json.dump({'neu':neu,'rand':rand},open('work/kacheln.json','w')); bx=lambda L:unary_union([shapely.box(int(t[:4])*1000,int(t[5:])*1000,int(t[:4])*1000+1000,int(t[5:])*1000+1000) for t in L])
open('work/area.wkt','w').write(bx(neu).buffer(-256,join_style=2).wkt); open('work/area_w.wkt','w').write(bx(neu+rand).buffer(-256,join_style=2).wkt); print(len(neu),len(rand))
