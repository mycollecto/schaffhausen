"""Sucht Gebäude, die swissBUILDINGS3D kennt und im Spiel fehlen. python3 tools/bau/luecken.py ORDNER_MIT_CSV"""
import csv,glob,re,sys,gzip,os,collections,numpy as np
from scipy.spatial import cKDTree
csv.field_size_limit(10**9); num=re.compile(r'(-?[\d.]+) (-?[\d.]+) (-?[\d.]+)'); T={}; F=collections.Counter(); A=collections.Counter(); L=[]; S=set(); art=collections.Counter()
def baum(t):
    if t not in T:
        p=f'data/b_{t}.bgz'
        if not os.path.exists(p): T[t]=None
        else:
            b=gzip.open(p).read(); nv=int(np.frombuffer(b[:4],'<u4')[0]); P=np.frombuffer(b[16:16+nv*6],'<i2').reshape(-1,3); a,c=map(int,t.split('_')); T[t]=cKDTree(np.c_[a*1000+500+P[:,0]/20,c*1000+500+P[:,1]/20])
    return T[t]
for f in sorted(glob.glob(sys.argv[1]+'/*.csv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        w=r.get('SHAPE') or next((v for v in r.values() if v and '((' in v),''); typ=w[:w.find('(')].strip()
        q=np.array(num.findall(w),float)
        if len(q)<4: A['leer']+=1; continue
        q=np.unique(q[:,:2].round(1),axis=0); c=q.mean(0); k=tuple(c.round(0))
        if k in S: continue
        S.add(k); t=f'{int(c[0]//1000)}_{int(c[1]//1000)}'; b=baum(t)
        if b is None: continue
        A['geprüft']+=1; d=b.query(q)[0]
        if np.median(d)>1.0: F[t]+=1; art[(typ,r['OBJEKTART'])]+=1; L.append((t,round(c[0]-2689500),round(1283500-c[1]),r['OBJEKTART'],r.get('NAME_KOMPLETT') or '',os.path.basename(f)))
import json; json.dump([l[:6] for l in L],open('/tmp/fehlt.json','w'),ensure_ascii=False)
print(dict(A),'fehlend',sum(F.values())); print(F.most_common(25)); print(art.most_common(12)); [print(x) for x in L if x[4] or 'Sakr' in x[3] or 'Kapelle' in x[3] or 'Turm' in x[3]][:40]
