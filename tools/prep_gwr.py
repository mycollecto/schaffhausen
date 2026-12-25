"""Baujahr und Geschosse je Gebäude aus dem eidg. Gebäude- und Wohnungsregister (GWR, © BFS) über api3.geo.admin.ch.
python3 tools/prep_gwr.py holen <ordner>   lädt die Gebäudepunkte je Kachel (nur Lage, Baujahr, Klasse, Geschosse; keine Adressen)
python3 tools/prep_gwr.py setzen <ordner>  schreibt epoche.js: je Kachel eine Ziffer pro Wohnhaus (Art 1) in der Reihenfolge von data/b_*.bgz
Epochen: 0 bis 1918 · 1 1919-1945 · 2 1946-1970 · 3 1971-2000 · 4 ab 2001. 5 = kein Eintrag. Das Zerlegen in Häuser muss hier und in world.js (epochen) gleich bleiben."""
import json,sys,os,time,gzip,urllib.request,concurrent.futures as cf
import numpy as np
D='data/'; T=[f'{e}_{n}' for e in range(2687,2694) for n in range(1281,1288) if os.path.exists(f'{D}b_{e}_{n}.bgz')]
def frage(b,o=0):
    u=f'https://api3.geo.admin.ch/rest/services/all/MapServer/identify?geometry={b[0]},{b[1]},{b[2]},{b[3]}&geometryType=esriGeometryEnvelope&layers=all:ch.bfs.gebaeude_wohnungs_register&sr=2056&tolerance=0&returnGeometry=false&limit=200&offset={o}&f=json'
    for k in range(4):
        try: return json.load(urllib.request.urlopen(u,timeout=30))['results']
        except Exception as e: time.sleep(2+3*k)
    raise RuntimeError(u)
def zelle(b):
    r=[]; o=0
    while 1:
        q=frage(b,o); r+=q; o+=200; time.sleep(.15)
        if len(q)<200: return r
def holen(ziel):
    for t in T:
        f=f'{ziel}/{t}.json'
        if os.path.exists(f): continue
        e,n=[int(v)*1000 for v in t.split('_')]; G={}
        with cf.ThreadPoolExecutor(3) as p:
            for r in p.map(zelle,[(e+i*250,n+j*250,e+i*250+250,n+j*250+250) for i in range(4) for j in range(4)]):
                for a in r:
                    a=a['attributes']
                    if a.get('gkode') and a.get('gstat')==1004: G[a['egid']]=[round(a['gkode'],1),round(a['gkodn'],1),a.get('gbauj'),a.get('gbaup'),a.get('gklas'),a.get('gastw')]
        json.dump(list(G.values()),open(f,'w')); print(t,len(G),flush=True)
def epoche(j,p):
    if j: return 0 if j<1919 else 1 if j<1946 else 2 if j<1971 else 3 if j<2001 else 4
    return {8011:0,8012:1,8013:2,8014:2,8015:3,8016:3,8017:3,8018:3,8019:3}.get(p,4 if p and p>=8020 else None)
def setzen(quelle):
    ges=tref=0; Z=[0]*5; A={}
    for t in T:
        G=[(x,y,epoche(j,p)) for x,y,j,p,k,g in json.load(open(f'{quelle}/{t}.json'))]; G=[g for g in G if g[2] is not None]
        roh=open(f'{D}b_{t}.bgz','rb').read(); b=bytearray(gzip.decompress(roh) if roh[:2]==b'\x1f\x8b' else roh)
        nv=int(np.frombuffer(b[:4],np.uint32)[0]); P=np.frombuffer(bytes(b[16:16+nv*6]),np.int16).reshape(-1,3); o=16+nv*10; C=np.frombuffer(bytes(b[o:o+nv*4]),np.uint8).reshape(-1,4).copy()
        e,n=[int(v)*1000 for v in t.split('_')]; X=e+500+P[:,0]/20; Y=n+500+P[:,1]/20
        F=''
        w=np.flatnonzero(C[:,3]!=255); 
        if not len(w): continue
        key=C[w].astype(np.uint32)@np.array([1<<24,1<<16,1<<8,1],np.uint32); s=np.flatnonzero(np.r_[True,key[1:]!=key[:-1]]); s=np.r_[s,len(w)]
        for a,z in zip(s[:-1],s[1:]):
            i=w[a:z]
            if C[i[0],3]!=1: continue
            # gleiche Farbe kann zwei Häuser hintereinander heissen: an Sprüngen über 25 m trennen
            d=np.hypot(np.diff(X[i]),np.diff(Y[i])); br=np.r_[0,np.flatnonzero(d>40)+1,len(i)]
            for p,q in zip(br[:-1],br[1:]):
                j=i[p:q]; x0,x1,y0,y1=X[j].min(),X[j].max(),Y[j].min(),Y[j].max(); ges+=1; mx,my=(x0+x1)/2,(y0+y1)/2
                k=[(np.hypot(g[0]-mx,g[1]-my),g[2]) for g in G if x0-1<g[0]<x1+1 and y0-1<g[1]<y1+1]
                if not k: F+='5'; continue
                F+=str(min(k)[1]); tref+=1; Z[min(k)[1]]+=1
        if F.strip('5'): A[t]=F
    open('epoche.js','w').write('// Bauzeit der Wohnhäuser, erzeugt mit tools/prep_gwr.py. Quelle: Eidg. Gebäude- und Wohnungsregister (GWR), BFS\nexport const EPOCHE = '+json.dumps(A)+';\n')
    print('Wohnhäuser',ges,'zugeordnet',tref,'Epochen',Z)
{'holen':holen,'setzen':setzen}[sys.argv[1]](sys.argv[2])
