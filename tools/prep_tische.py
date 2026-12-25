"""Tische und Schirme vor Lokalen, die laut OpenStreetMap draussen bedienen (outdoor_seating=yes): python3 tools/prep_tische.py <osm/export.json>  (nach prep_dinge.py)
Hängt an data/dinge.json an: 6 Tisch mit zwei Stühlen, 7 Sonnenschirm. Anzahl und Anordnung sind angenommen, der Ort stimmt."""
import json,math,sys,collections
from shapely.geometry import LineString,Point
from shapely import STRtree
BEETE=[[188.6,32.5],[195.2,33.6],[203.2,35],[209.5,36.2],[216.4,37.4],[223.8,38.6]]      # wie orte.js
src=open('tools/prep_dinge.py').read(); g={}; exec(src[src.index('import json'):src.index('O=[]; c=')].replace('/home/claude/work/osm/export.json',sys.argv[1]),g)
F=json.load(open('data/fronten.json')); W=[LineString([(f[0],f[1]),(f[0]+f[2]*f[5]*f[7],f[1]+f[3]*f[5]*f[7])]) for f in F]; T=STRtree(W); D=[d for d in json.load(open('data/dinge.json')) if d[0]<6]; n0=len(D); nah_=[(d[1]/10,d[2]/10) for d in D]; c=collections.Counter()
for e in g['E']:
    t=e.get('tags') or {}
    if t.get('outdoor_seating')!='yes' or t.get('amenity') not in('restaurant','cafe','bar','pub','ice_cream','fast_food'): continue
    la=e.get('lat') or (e.get('center') or {}).get('lat'); lo=e.get('lon') or (e.get('center') or {}).get('lon')
    if not la: continue
    E0,N0=g['lv95'](la,lo); x,z=E0-2689500,1283500-N0; b=None; bd=12
    for i,f in enumerate(F):
        w=f[5]*f[7]; u=(x-f[0])*f[2]+(z-f[1])*f[3]; a=-(x-f[0])*f[3]+(z-f[1])*f[2]
        if w<3 or f[9]==9: continue
        d=math.hypot(max(0,-u,u-w),a)
        if d<bd: bd=d;b=i
    if b is None: c['ohne Front']+=1; continue
    f=F[b]; w=f[5]*f[7]; nx,nz=-f[3],f[2]; m=0
    for reihe in (1.55,3.5):
        s=1.95; k=int((w-.6)//s); o=(w-k*s)/2+s/2
        for j in range(k):
            if m>=8: break
            u=o+j*s; px,pz=f[0]+f[2]*u+nx*reihe,f[1]+f[3]*u+nz*reihe; r=LineString([(px,pz),(px+nx*2.8,pz+nz*2.8)])
            if any(q!=b and W[q].distance(r)<.9 for q in T.query(r.buffer(1))): c['eng']+=1; continue
            if any(math.hypot(px-X,pz-Z)<3.0 for X,Z in BEETE): c['Beet']+=1; continue
            q=g['nah'](px,pz)
            if q[3]>=4 and q[0]<q[3]/2+.35: c['Fahrbahn']+=1; continue
            if any(math.hypot(px-X,pz-Z)<1.5 for X,Z in nah_): c['belegt']+=1; continue
            w0=math.atan2(-f[3],f[2])+(.25*math.sin(px*3)); D.append([6,round(px*10),round(pz*10),round(w0%6.2832*100)]); nah_.append((px,pz)); m+=1
            if j%2==0 and j+1<k: D.append([7,round((px+f[2]*s/2)*10),round((pz+f[3]*s/2)*10),0]); c['Schirme']+=1
    c['Lokale' if m else 'Lokale ohne Platz']+=1; c['Tische']+=m
json.dump(D,open('data/dinge.json','w'),separators=(',',':')); print(c,n0,len(D))
