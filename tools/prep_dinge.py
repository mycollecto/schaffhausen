"""Kleine Dinge am Strassenrand aus OpenStreetMap: 0 Abfalleimer, 1 Briefkasten, 2 Sitzbank, 3 Haltestelle, 4 Infotafel, 5 Wanderwegweiser -> data/dinge.json [art, x dm, z dm, Winkel*100]"""
import json,math,collections,os
def lv95(la,lo):
    p=(la*3600-169028.66)/1e4; l=(lo*3600-26782.5)/1e4
    return 2600072.37+211455.93*l-10938.51*l*p-.36*l*p*p-44.54*l**3, 1200147.07+308807.95*p+3745.25*l*l+76.63*p*p-194.56*l*l*p+119.79*p**3
E=json.load(open('/home/claude/work/osm/export.json'))['elements']; R=json.load(open('data/roads.json')); S=collections.defaultdict(list)
for k,L in R.items():
    if k[:1]=='_': continue
    te,tn=map(int,k.split('_')); cx=te*1000+500-2689500; cz=1283500-tn*1000-500
    for r in L:
        f=r[3]
        for i in range(2,len(f),2):
            a=(cx+f[i-2]/10,cz+f[i-1]/10,cx+f[i]/10,cz+f[i+1]/10,r[1]/10,r[0])
            for q in {(int(a[0]//40),int(a[1]//40)),(int(a[2]//40),int(a[3]//40)),(int((a[0]+a[2])//80),int((a[1]+a[3])//80))}: S[q].append(a)
def nah(x,z):
    b=(1e9,)
    for i in(-1,0,1):
        for j in(-1,0,1):
            for a in S.get((int(x//40)+i,int(z//40)+j),()):
                dx,dz=a[2]-a[0],a[3]-a[1]; t=max(0,min(1,((x-a[0])*dx+(z-a[1])*dz)/((dx*dx+dz*dz) or 1))); px,pz=a[0]+dx*t,a[1]+dz*t; d=math.hypot(x-px,z-pz)
                if d<b[0]: b=(d,px,pz,a[4],math.atan2(dx,dz))
    return b
O=[]; c=collections.Counter()
for e in E:
    t=e.get('tags',{}); 
    if e['type']!='node' or t.get('indoor')=='yes' or t.get('level','0') not in('0',): continue
    k={'waste_basket':0,'post_box':1,'bench':2}.get(t.get('amenity'))
    if k is None and t.get('highway')=='bus_stop' and t.get('public_transport')!='stop_position': k=3
    if k is None and t.get('information') in('board','map'): k=4
    if k is None and t.get('information')=='guidepost': k=5
    if k is None: continue
    E0,N0=lv95(e['lat'],e['lon']); x,z=E0-2689500,1283500-N0
    if f'{int(E0//1000)}_{int(N0//1000)}' not in R: continue
    n=nah(x,z); w=0.
    if n[0]<60:
        d,px,pz,b,r=n
        if d<b/2+.7:   # nie auf der Fahrbahn: an den Rand schieben
            s=1 if d<.2 else 0; nx,nz=((x-px)/d,(z-pz)/d) if not s else (math.cos(r),-math.sin(r)); x,z=px+nx*(b/2+1.),pz+nz*(b/2+1.); c['verschoben']+=1
        w=math.atan2(px-x,pz-z)
        if k==3: w+=math.pi/2
    try: w=math.pi-math.radians(float(t['direction']))
    except(KeyError,ValueError): pass
    O.append([k,round(x*10),round(z*10),round((w%6.2832)*100)]); c[k]+=1
json.dump(O,open('data/dinge.json','w'),separators=(',',':')); print(c,len(O),os.path.getsize('data/dinge.json'))
