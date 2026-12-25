"""Teilt die Daten in das, was der Start braucht (_a: rund um die Brücke und entlang der Strecke), und den Rest (_b), der im Hintergrund nachkommt."""
import json,gzip,struct,numpy as np,os,glob
D='data/'; R=json.load(open(D+'roads.json')); S=json.load(open('strecke.json'))['route']; B=json.load(open(D+'bahn.json'))
A={f'{e}_{n}' for e in range(2687,2692) for n in range(1281,1286)}
json.dump({k:v for k,v in R.items() if k in A or k=='_names'},open(D+'roads_a.json','w'),separators=(',',':'),ensure_ascii=False); json.dump({k:v for k,v in R.items() if k not in A and k!='_names'},open(D+'roads_b.json','w'),separators=(',',':'))
nah=lambda g:any(abs(p[0]-700)<800 and abs(p[2]-150)<800 for p in g)
json.dump({'gleis':[g for g in B['gleis'] if nah(g)],'weg':B['weg']},open(D+'bahn_a.json','w'),separators=(',',':')); json.dump({'gleis':[g for g in B['gleis'] if not nah(g)],'weg':[]},open(D+'bahn_b.json','w'),separators=(',',':'))
def tile(x,z): return f'{int((x+2689500)//1000)}_{int((1283500-z)//1000)}'
W={tile(p[0]+dx,p[1]+dz) for p in S for dx in(-60,0,60) for dz in(-60,0,60)}-{'2690_1283','2689_1283'}
alt='2690_1282 2689_1282 2688_1282 2688_1281 2687_1281 2689_1281 2688_1283 2687_1282 2690_1284 2689_1284 2688_1280 2687_1280 2691_1283 2691_1282 2686_1281 2686_1282 2690_1281 2687_1283 2688_1284 2691_1284 2692_1283'.split()
def hoehen(T,f):
    o=[struct.pack('<I',len(T)),b''.join(struct.pack('<2H',*map(int,t.split('_'))) for t in T)]
    for t in T:
        h=np.frombuffer(gzip.open(f'{D}g_{t}.bgz').read()[:251*251*2],'<u2').reshape(251,251).astype('i8'); d=np.diff(np.diff(h,axis=0,prepend=0),axis=1,prepend=0)&65535; o+=[(d&255).astype('u1').tobytes(),(d>>8).astype('u1').tobytes()]
    open(D+f,'wb').write(gzip.compress(b"".join(o),9,mtime=0)); print(f,len(T),os.path.getsize(D+f))
hoehen(sorted(W),'hoehen_a.bgz'); hoehen([t for t in alt if t not in W],'hoehen_b.bgz')
b=open(D+'fern.bin','rb').read(); n=struct.unpack('<I',b[:4])[0]; L=26*26*5+4; Q=[b[4+i*L:4+(i+1)*L] for i in range(n)]; X=[],[]
for q in Q: e,k=struct.unpack('<2H',q[:4]); X[0 if 2686<=e<=2693 and 1280<=k<=1287 else 1].append(q)
for f,q in zip('ab',X): open(D+f'fern_{f}.bin','wb').write(struct.pack('<I',len(q))+b''.join(q)); print('fern',f,len(q))
for f in('roads_a','roads_b','bahn_a','bahn_b'): print(f,os.path.getsize(D+f+'.json'),len(gzip.compress(open(D+f+'.json','rb').read())))
