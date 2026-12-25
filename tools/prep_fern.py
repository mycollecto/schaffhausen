"""Fernsicht: grobes Gelände (40 m) mit Luftbildfarbe für alle Kacheln -> data/fern.bin. Wald (Baumpunkte aus dem Vegetationshöhenmodell) wird grün eingefärbt und angehoben."""
import glob,gzip,numpy as np,struct,cv2,os
T=sorted(os.path.basename(f)[2:11] for f in glob.glob('data/g_*.bgz')); out=[struct.pack('<I',len(T))]
for t in T:
    g=gzip.open(f'data/g_{t}.bgz').read(); h=np.frombuffer(g[:251*251*2],'<u2').reshape(251,251)[::10,::10].astype(int)
    o=251*251*2; n,_=np.frombuffer(g[o+4:o+12],'<u4'); b=np.frombuffer(g[o+12:o+12+int(n)*8],'<u2').reshape(-1,4)
    W=np.zeros((26,26),'f4'); np.add.at(W,(np.minimum(25,(b[:,1]/400+.5).astype(int)),np.minimum(25,(b[:,0]/400+.5).astype(int))),np.minimum(1,b[:,3]/45.)); W[[0,-1]]*=2; W[:,[0,-1]]*=2; W=np.clip(W/6,0,1)
    im=cv2.cvtColor(cv2.imread(f'data/o_{t}.webp'),cv2.COLOR_BGR2RGB); c=cv2.resize(im,(26,26),interpolation=cv2.INTER_AREA).astype('f4')
    r=np.random.RandomState(int(t[3])*7+int(t[-1])).rand(26,26,1); c=c*(1-W[...,None])+np.array([60,66,32])*(.75+.55*r)*W[...,None]
    e=np.ones((26,26)); e[[0,-1]]=0; e[:,[0,-1]]=0; h=h+(W*e*14*50).astype(int)
    out+=[struct.pack('<2H',*map(int,t.split('_'))),h.astype('<u2').tobytes(),np.clip(c,0,255).astype('u1').tobytes()]
open('data/fern.bin','wb').write(b''.join(out)); print(len(T),sum(map(len,out)))
