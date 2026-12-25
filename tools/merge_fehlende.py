"""Fügt Gebäude ein, die in swissBUILDINGS3D stehen und im Spiel fehlen (frühere Kartenblätter waren zugeschnitten).
1. tools/bau/luecken.py ORDNER -> /tmp/fehlt.json  2. merge_fehlende.py csv ORDNER ZIEL (nur die fehlenden als CSV)  3. prep_buildings.py in ZIEL  4. merge_fehlende.py ein ZIEL/out/data"""
import sys,csv,json,glob,re,os,gzip,struct,numpy as np,shapely
csv.field_size_limit(10**9); num=re.compile(r'(-?[\d.]+) (-?[\d.]+) (-?[\d.]+)')
AUS_ART={'Im Bau','Unterirdisches Gebaeude','Gebaeude unsichtbar','Turm'}      # Türme sind eigene Modelle
if sys.argv[1]=='csv':
    F={(l[1],l[2]) for l in json.load(open('/tmp/fehlt.json')) if l[3] not in AUS_ART and not (2688<=int(l[0][:4])<=2691 and 1282<=int(l[0][5:])<=1285)}; n=0
    os.makedirs(sys.argv[3]+'/work/bld',exist_ok=True); W=csv.writer(open(sys.argv[3]+'/work/bld/fehlend.csv','w')); K=['EGID','GEBAEUDE_NUTZUNG','OBJEKTART','GELAENDEPUNKT','DACH_MAX','NAME_KOMPLETT']; W.writerow(['SHAPE']+K)
    for f in sorted(glob.glob(sys.argv[2]+'/*.csv')):
        for r in csv.DictReader(open(f,encoding='utf-8-sig')):
            w=r.get('SHAPE') or r.get('WKT') or next((v for v in r.values() if v and '((' in v),''); q=np.array(num.findall(w),float)
            if len(q)<4: continue
            c=np.unique(q[:,:2].round(1),axis=0).mean(0); k=(round(c[0]-2689500),round(1283500-c[1]))
            if k in F: F.discard(k); w='TIN Z '+w[w.index('((('):] if '(((' in w else w; W.writerow([w]+[r.get(x,'') for x in K]); n+=1
    print(n,'Gebäude, Rest',len(F))
else:
    gb=gt=0
    for p in sorted(glob.glob(sys.argv[2]+'/b_*.bin')):
        t=os.path.basename(p)[2:-4]; z=f'data/b_{t}.bgz'
        def lies(b):
            nv,ni,ns,x=struct.unpack('<4I',b[:16]); o=16; P=np.frombuffer(b,'<i2',nv*3,o).reshape(-1,3); o+=nv*6; U=np.frombuffer(b,'<i2',nv*2,o).reshape(-1,2); o+=nv*4; C=np.frombuffer(b,'u1',nv*4,o).reshape(-1,4); o+=nv*4; S=np.frombuffer(b,'<i2',ns*4,o).reshape(-1,4); o+=ns*8; return P,U,C,S,np.frombuffer(b,'<u2' if nv<65536 else '<u4',ni,o).astype('<u4'),x
        A=lies(gzip.open(z).read()) if os.path.exists(z) else None; B=lies(open(p,'rb').read())
        if A is None: print('neu',t); A=(B[0][:0],B[1][:0],B[2][:0],B[3][:0],B[4][:0],B[5])
        if len(sys.argv)>3 and len(A[0]):      # frühere Platzhalter (CSV) zuerst entfernen
            from scipy.spatial import cKDTree
            q=np.array(num.findall(open(sys.argv[3]).read()),float); a,c=map(int,t.split('_')); w=np.c_[a*1000+500+A[0][:,0]/20.,c*1000+500+A[0][:,1]/20.,A[0][:,2]/20.+300]; weg=cKDTree(q).query(w)[0]<.08; k=~weg[A[4].reshape(-1,3)].all(1); sg=A[3]/20.+np.array([a*1000+500,c*1000+500]*2); q2=cKDTree(q[:,:2]); ks=~((q2.query(sg[:,:2])[0]<.3)&(q2.query(sg[:,2:])[0]<.3)); print(t,'Platzhalter-Dreiecke weg',int((~k).sum())); A=(A[0],A[1],A[2],A[3][ks],A[4].reshape(-1,3)[k].ravel(),A[5])
        P,U,C,S=[np.concatenate([A[i],B[i]]) for i in range(4)]; I=np.concatenate([A[4],B[4]+len(A[0])]); nv=len(P)
        open(z,'wb').write(gzip.compress(struct.pack('<4I',nv,len(I),len(S),A[5])+P.astype('<i2').tobytes()+U.astype('<i2').tobytes()+C.tobytes()+S.astype('<i2').tobytes()+I.astype('<u2' if nv<65536 else '<u4').tobytes(),9,mtime=0)); gb+=len(B[4])//3
        # Bäume und Büsche, die in den neuen Häusern stünden
        T=B[0][B[4].reshape(-1,3)]/20.; q=shapely.polygons(np.concatenate([T[:,:,:2],T[:,:1,:2]],1)); q=q[shapely.area(q)>.05]; tr=shapely.STRtree(q); g=gzip.open(f'data/g_{t}.bgz').read(); o=251*251*2; nT,nS=struct.unpack('<2I',g[o+4:o+12]); a=np.frombuffer(g,'<u2',nT*4,o+12).reshape(-1,4); s=np.frombuffer(g,'<u2',nS*3,o+12+nT*8).reshape(-1,3); rest=g[o+12+nT*8+nS*6:]; R=[]
        for V,d in((a,1.),(s,.5)):
            k=np.ones(len(V),bool)
            if len(V): k[tr.query(shapely.points(V[:,0]/10-500,500-V[:,1]/10),predicate='dwithin',distance=d)[0]]=False
            gt+=(~k).sum(); R.append(V[k])
        open(f'data/g_{t}.bgz','wb').write(gzip.compress(g[:o+4]+struct.pack('<2I',len(R[0]),len(R[1]))+R[0].tobytes()+R[1].tobytes()+rest,9,mtime=0))
    print('Dreiecke dazu',gb,'Bäume und Büsche weg',gt)
