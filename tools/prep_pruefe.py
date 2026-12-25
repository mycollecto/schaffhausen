"""Prüft die Kacheln in data/ gegen das Budget und auf Vollständigkeit: python3 tools/prep_pruefe.py   Rückgabe 0 = in Ordnung"""
import glob,gzip,json,os,struct,sys,numpy as np
D='data/'; T=sorted(os.path.basename(f)[2:11] for f in glob.glob(D+'g_*.bgz')); R=json.load(open(D+'roads.json')); S=lambda f:os.path.getsize(f) if os.path.exists(f) else 0
KB={'g':(200,'Gelände und Bäume'),'b':(1300,'Häuser'),'o':(260,'Luftbild')}; F=[]; W=[]
for a,(g,n) in KB.items():
    v=[(S(f'{D}{a}_{t}.'+('webp' if a=='o' else 'bgz'))/1e3,t) for t in T]; print(f'{n:18} {sum(x for x,_ in v)/1e3:7.1f} MB, je km² {sum(x for x,_ in v)/len(T):6.1f} KB, grösste {max(v)}'); F+=[f'{a}_{t}: {x:.0f} KB über {g} KB' for x,t in v if x>g]
G={}
for t in T:
    b=gzip.open(f'{D}g_{t}.bgz').read(); o=251*251*2
    if b[o:o+4]!=b'VEG2': F.append(f'g_{t}: kein VEG2-Block')
    G[t]=np.frombuffer(b[:o],'<u2').reshape(251,251).astype(int)
    if not S(f'{D}o_{t}.webp'): F.append(f'o_{t}: Luftbild fehlt')
    if t not in R: W.append(f'{t}: keine Strassen in roads.json, wird nie nachgeladen (nur Fernsicht)')
F+=[f'{t}: Strassen, aber kein Gelände' for t in R if t!='_names' and t not in G]
for t in T:
    e,n=map(int,t.split('_'))
    for q,x,y in ((f'{e+1}_{n}',G[t][:,-1],0),(f'{e}_{n-1}',G[t][-1],1)):
        if q in G:
            d=np.abs(x-(G[q][0] if y else G[q][:,0])).max()/50
            if d>.5: W.append(f'Kante {t}/{q}: {d:.2f} m Stufe')
b=open(D+'fern.bin','rb').read(); n=struct.unpack('<I',b[:4])[0]; L=26*26*5+4; X={'%d_%d'%struct.unpack('<2H',b[4+i*L:8+i*L]) for i in range(n)}; F+=[f'{t}: fehlt in fern.bin (tools/prep_fern.py)' for t in T if t not in X]
s=sum(S(f'{D}{a}_{t}.'+('webp' if a=='o' else 'bgz')) for a in KB for t in T); print(f'{len(T)} Kacheln, {s/1e6:.0f} MB, {s/len(T)/1e3:.0f} KB je km² (Budget im Mittel 400)'); F+=['Mittel über 400 KB je km²'] if s/len(T)>4e5 else []
for w in W[:20]: print('Hinweis',w)
for f in F: print('FEHLER ',f)
print('KACHELN GUT' if not F else 'KACHELN FEHLERHAFT'); sys.exit(bool(F))
