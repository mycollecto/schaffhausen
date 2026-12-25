"""Strassen auf der deutschen Seite aus dem Basis-DLM (Datenquelle: LGL, www.lgl-bw.de, dl-de/by-2-0, Daten geändert) in data/roads.json.
Nimmt nur, was swissTLM3D nicht schon hat, und ersetzt die von Hand gezeichneten Strassen in Gailingen. python3 tools/merge_dlm.py ORDNER_MIT_ver01_l.shp"""
import sys,json,os,re,numpy as np,shapely,gzip
from pyogrio import raw
from pyproj import Transformer
TR=Transformer.from_crs(25832,2056,always_xy=True); RT=Transformer.from_crs(2056,25832,always_xy=True); R=json.load(open('data/roads.json')); NAM=R['_names']; NI={n:i for i,n in enumerate(NAM)}; HG={}
def boden(E,N):
    t=f'{int(E//1000)}_{int(N//1000)}'
    if t not in HG: p=f'data/g_{t}.bgz'; HG[t]=np.frombuffer(gzip.open(p).read()[:251*251*2],'<u2').reshape(251,251)/50+300 if os.path.exists(p) else None
    return None if HG[t] is None else float(HG[t][min(250,int(round((1000-N%1000)/4))),min(250,int(round((E%1000)/4)))])
tl=[k for k in os.listdir('data') if re.match(r'g_\d+_\d+\.bgz',k)]; T={k[2:11] for k in tl}
g=open('/home/claude/stein/gailingen.py').read(); ns={}; i=g.index("S=[('8m"); j=g.index("O='work/tlm_sh"); exec(g[i:j],ns); W=lambda p:(2689500+8450+p[0]/2,1283500-(-60+p[1]/2)); HAND=shapely.union_all([shapely.LineString([W(q) for q in p]) for _,p in ns['S']]).buffer(3.5)
weg=0; ALT=[]
for t in [k for k in R if len(k)==9]:
    a,c=map(int,t.split('_')); L=[]
    for r in R[t]:
        q=np.array(r[3],float).reshape(-1,2)/10; ln=shapely.LineString(np.c_[a*1000+500+q[:,0],c*1000+500-q[:,1]])
        if a in(2697,2698,2699) and c==1283 and ln.length>0 and ln.intersection(HAND).length>.9*ln.length: weg+=1; continue
        L.append(r)
        if r[0]!=2: ALT.append(ln)
    R[t]=L
tree=shapely.STRtree(ALT); x0,y0=RT.transform(2678000,1268000); x1,y1=RT.transform(2708500,1297000); m,_,ge,f=raw.read(sys.argv[1]+'/ver01_l.shp',bbox=(x0-500,y0-500,x1+500,y1+500),columns=['BRF','WDM','NAM','BEZ','FKT','ZUS']); fn=list(m['fields']); BR,WD,NA,BZ,FK,ZU=[f[fn.index(k)] for k in('BRF','WDM','NAM','BEZ','FKT','ZUS')]
n=0; km=0; KL={'1301':(11,3),'1303':(8,0),'1305':(7,0),'1306':(6.5,0),'1307':(6,0)}; L=[]
print('Achsen',len(ge),'entfernt',weg)
for i in range(len(ge)):
    s=shapely.from_wkb(ge[i])
    for ln in shapely.get_parts(s):
        c=shapely.get_coordinates(ln); p=shapely.LineString(np.stack(TR.transform(c[:,0],c[:,1]),1)); nah=shapely.union_all([ALT[k].buffer(7) for k in tree.query(p,predicate='dwithin',distance=7)]) if len(ALT) else None
        rest=p.difference(nah) if nah is not None and not nah.is_empty else p
        for q in shapely.get_parts(rest):
            if q.geom_type!='LineString' or q.length<12: continue
            e=[shapely.Point(q.coords[0]),shapely.Point(q.coords[-1])]; cc=list(q.coords)      # abgeschnittene Enden an die vorhandene Achse anschliessen
            for z,pt in((0,e[0]),(-1,e[1])):
                k=tree.query_nearest(pt,max_distance=9)
                if len(k): o=ALT[k[0]]; s_=o.interpolate(o.project(pt)); cc.insert(0,(s_.x,s_.y)) if z==0 else cc.append((s_.x,s_.y))
            L.append((shapely.LineString(cc),i))
for q,i in L:
    wd=str(WD[i] or ''); b,ty=KL.get(wd,(4.6,0)); br=float(BR[i] or 0); b=max(3.4,min(9,br)) if 2.5<br<20 and ty==0 else b; nm=str(NA[i] or BZ[i] or ''); nm='' if nm in('None','nan') else nm
    if nm and nm not in NI: NI[nm]=len(NAM); NAM.append(nm)
    a=q.bounds
    for te in range(int(a[0]//1000),int(a[2]//1000)+1):
        for tn in range(int(a[1]//1000),int(a[3]//1000)+1):
            t=f'{te}_{tn}'
            if t not in T: continue
            pa=q.intersection(shapely.box(te*1000,tn*1000,te*1000+1000,tn*1000+1000)); pa=shapely.line_merge(pa) if pa.geom_type.startswith('Multi') else pa
            for u in shapely.get_parts(pa):
                if u.geom_type!='LineString' or u.length<1: continue
                k=np.array(u.simplify(.3).coords); fl=np.round(np.c_[(k[:,0]-te*1000-500)*10,-(k[:,1]-tn*1000-500)*10]).astype(int).ravel().tolist(); z0,z1=[round(boden(min(max(k[w][0],te*1000+.1),te*1000+999.9),min(max(k[w][1],tn*1000+.1),tn*1000+999.9))-380,1) for w in(0,-1)]
                R.setdefault(t,[]).append([ty,int(b*10),0,fl,NI.get(nm,-1),[z0,z1]]); n+=1; km+=u.length/1000
R['_names']=R.pop('_names'); json.dump(R,open('data/roads.json','w'),separators=(',',':'),ensure_ascii=False); print('neu',n,'Stücke',round(km,1),'km')
import collections; print(collections.Counter(str(v) for v in WD).most_common(8))
