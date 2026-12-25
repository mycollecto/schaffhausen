"""Belegte Hausfronten am Rathausplatz Stein am Rhein: python3 tools/prep_platz_stein.py  (nach prep_fronten_stein.py; ändert data/stein.json, mehrfach aufrufbar)
Je Hausnummer die Hauswand am Platz aus swissBUILDINGS3D (data/b_2706_1279.bgz): Punkte A (links) und B (rechts) vom Platz aus, dazu Traufhöhe absolut minus 380 m.
Zuordnung Nummer -> Wand: Koordinaten des Gebäude- und Wohnungsregisters (api3.geo.admin.ch, ch.bfs.gebaeude_wohnungs_register) liegen je 1 bis 6 m hinter der Wandmitte.
Eintrag: [x, z, tx, tz, y, Breite, Höhe, 1, 1, 5, 0, Schlüssel]; Schlüssel r = Rathausplatz, o = Oberstadt, r1s/r1n = Rathaus Süd- und Nordseite. Quelle © swisstopo, BFS"""
import json,gzip,math,numpy as np
#      Schlüssel  A                      B                      Traufe  Registerpunkt
FRONT={'r1': ((17244.5,3790.6),(17237.75,3803.7),32.19,(17241.9,3797.7)),'r1s':((17237.75,3803.7),(17251.7,3813.1),32.19,(17241.9,3797.7)),'r1n':((17259.45,3795.65),(17244.5,3790.6),32.19,(17241.9,3797.7)),
 'r2': ((17240.7,3777.05),(17248.0,3781.45),33.25,(17243.9,3778.1)),'r3':((17233.65,3811.6),(17227.85,3806.1),33.4,(17230.4,3809.6)),'r4':((17228.5,3769.45),(17240.2,3776.72),32.3,(17233.2,3771.5)),
 'r5': ((17227.85,3806.1),(17224.1,3802.6),33.05,(17226.0,3805.4)),'r6':((17222.7,3764.7),(17228.0,3769.15),30.4,(17226.1,3766.3)),'r7':((17224.25,3802.45),(17220.85,3796.15),34.3,(17222.1,3799.9)),
 'r8': ((17217.25,3757.55),(17222.35,3764.5),30.65,(17220.1,3760.5)),'r9':((17220.45,3795.85),(17216.55,3790.35),32.6,(17218.0,3793.6)),'r10':((17212.85,3749.55),(17217.05,3757.3),30.2,(17215.3,3752.4)),
 'r11':((17216.55,3790.35),(17212.46,3784.54),34.1,(17214.3,3788.2)),'r13':((17212.45,3784.55),(17208.15,3778.6),34.35,(17211.2,3784.0)),'r15':((17208.1,3778.6),(17204.35,3772.7),30.8,(17205.7,3775.9)),
 'r17':((17204.35,3772.7),(17199.4,3763.55),35.7,(17201.1,3768.3)),'r19':((17198.3,3760.75),(17195.55,3753.1),29.6,(17196.2,3757.1)),'r21':((17195.25,3752.4),(17193.35,3747.35),29.85,(17193.9,3750.4)),
 'r23':((17193.25,3746.95),(17190.5,3737.25),32.75,(17191.1,3742.1)),'r25':((17190.35,3736.7),(17188.05,3729.55),32.55,(17188.6,3733.8)),'o1':((17248.35,3781.65),(17254.4,3784.85),33.25,(17251.8,3782.4))}
g=np.frombuffer(gzip.open('data/g_2706_1279.bgz').read()[:251*251*2],'<u2').reshape(251,251)/50-80
def hat(x,z):
    E=x+2689500; N=1283500-z; c=(E%1000)/4; r=(1000-N%1000)/4; i,j=int(r),int(c); v,u=r-i,c-j
    return float(g[i,j]*(1-u)*(1-v)+g[i,j+1]*u*(1-v)+g[i+1,j]*(1-u)*v+g[i+1,j+1]*u*v)
NEU=[]
for k,(A,B,tr,p) in FRONT.items():
    A,B=np.array(A),np.array(B); W=math.dist(A,B); t=(B-A)/W; n=np.array([-t[1],t[0]]); m=(A+B)/2; y=hat(*(m+n*1.2))
    if k in('r1s','r1n'): y=NEU[0][4]
    d=float((np.array(p)-m)@n); assert -14<d<-.2,(k,d)      # Registerpunkt liegt hinter der Wand
    H=(tr-y) if k not in('r1','r1s','r1n') else 11.05
    if k in('r7',): H=13.45
    if k=='r19': H=9.5
    if k=='r25': H=12.0
    if k=='r15': H=10.45
    NEU.append([round(float(A[0]),2),round(float(A[1]),2),round(float(t[0]),4),round(float(t[1]),4),round(y,2),round(W,2),round(H,2),1,1,5,0,k]); print(k,f'{W:5.2f} m breit, Traufe {tr-y:5.2f} m, Platz {y:5.2f}, Register {-d:4.1f} m hinter der Wand')
# Gassen: Schlüssel -> Anfangspunkt der Front in data/stein.json (Zuordnung zur Hausnummer über den Registerpunkt, siehe docs/recherche/stein_altstadt.md) und Traufhöhe über Boden
GASSE={'bl1':(17184.44,3702.88,9.9),'u4':(17180.74,3698.84,8.15),'u6':(17175.16,3692.07,9.4),'u8':(17169.02,3685.17,9.3),'u10':(17162.87,3678.73,9.5),'u12':(17153.32,3669.93,10.0),'u14':(17148.67,3665.86,9.0),'u16':(17144.15,3661.7,10.1),'u18':(17135.01,3654.22,10.35),
 'u20':(17130.89,3650.23,10.5),'u22':(17126.61,3645.84,8.0),'u24':(17121.72,3640.92,8.6),'u26':(17117.72,3637.24,8.0),'u28':(17112.45,3632.45,10.1),'fh1':(17105.47,3628.12,12.4),
 'u1':(17179.77,3714.47,11.05),'u3':(17175.92,3710.16,10.7),'u5':(17171.98,3705.26,8.65),'u7':(17167.86,3700.98,8.95),'u9':(17161.06,3692.61,9.2),'u11':(17155.6,3686.92,9.4),'u13':(17144.06,3676.45,9.3),'u15':(17138.43,3670.06,9.65),'u17':(17133.8,3666.28,8.7),
 'u19':(17130.47,3662.79,9.0),'u21':(17126.95,3659.39,9.2),'u23':(17120.52,3653.33,10.7),'u25':(17116.91,3650.0,7.6),'u27':(17114.26,3647.07,7.25),'u27b':(17110.64,3643.29,7.25),
 'o5':(17271.41,3789.36,12.5),'o7':(17279.01,3790.23,11.05),'o9':(17292.57,3789.8,9.0),'o4':(17272.94,3797.67,12.35),'o6':(17281.88,3798.1,9.3),'o8':(17291.78,3797.54,9.9),'o10':(17297.81,3796.96,7.65),'o12':(17309.27,3795.65,7.7)}
PUNKTE={'o3a':((17254.9,3785.05),(17263.95,3787.55),33.2),'o3b':((17263.95,3787.55),(17271.4,3789.24),33.2),'bg7':((17178.15,3823.45),(17161.3,3809.35),27.7),
 'ots':((17246.8,3637.95),(17252.0,3641.2),37.6),'otn':((17255.7,3635.55),(17250.6,3632.65),37.8),'ht1':((17027.0,3673.65),(17029.85,3679.0),29.5),'ht2':((17029.85,3679.0),(17035.65,3676.25),29.5),'ht3':((17035.65,3676.25),(17032.75,3670.95),29.6),'ht4':((17032.75,3670.95),(17027.0,3673.65),29.6),
 'zw':((17317.0,3819.4),(17312.15,3829.65),34.3),'zs':((17312.15,3829.65),(17329.8,3838.4),34.4),'kg':((17283.2,3898.7),(17295.6,3902.2),25.8),'kr':((17295.6,3902.2),(17301.2,3903.7),25.8),'fm':((17242.2,3880.4),(17253.5,3886.7),24.9)}
FEST={'kg':(15.6,10.2),'kr':(15.6,10.2),'fm':(17.3,7.6),'zw':(23.9,10.4),'ots':(25.0,12.6),'otn':(25.6,12.2),'ht1':(17.55,11.95),'ht2':(17.55,11.95),'ht3':(17.55,11.95),'ht4':(17.55,11.95)}      # Bezugshöhe und Wandhöhe, wo der Boden am Wasser oder am Hang nicht taugt
QUELLE=json.load(open('data/stein.json')); MERK={k:f for f in QUELLE if len(f)>11 and isinstance(f[11],str) for k in[f[11]]}
for k,(x,z,H) in GASSE.items():
    f=next((q for q in QUELLE if (len(q)>11 and q[11]==k) or (len(q)<12 and math.hypot(q[0]-x,q[1]-z)<.3)),None); assert f,k
    t=np.array(f[2:4],float); t/=np.hypot(*t); W=f[5]*f[7]; m=np.array(f[:2])+t*W/2; y=hat(*(m+np.array([-t[1],t[0]])*1.2)); NEU.append([f[0],f[1],round(float(t[0]),4),round(float(t[1]),4),round(y,2),round(W,2),H,1,1,5,0,k])
for k,(A,B,tr) in PUNKTE.items():
    A,B=np.array(A),np.array(B); W=math.dist(A,B); t=(B-A)/W; m=(A+B)/2; y=hat(*(m+np.array([-t[1],t[0]])*1.2)); NEU.append([round(float(A[0]),2),round(float(A[1]),2),round(float(t[0]),4),round(float(t[1]),4),round(y,2),round(W,2),round(tr-y,2),1,1,5,0,k])
    if k in FEST: NEU[-1][4],NEU[-1][6]=FEST[k]; print(k,round(W,2),round(tr-y,2),round(y,2))
# Fronten vor jeden Vorsprung der echten Wand setzen, sonst schaut die gemalte Hauswand durch die Fenster
b=gzip.open('data/b_2706_1279.bgz').read(); nv,ni,ns=[int(q) for q in np.frombuffer(b[:12],np.uint32)]; o=16; P=np.frombuffer(b[o:o+nv*6],np.int16).reshape(-1,3)/20.; o+=nv*10; C=np.frombuffer(b[o:o+nv*4],np.uint8).reshape(-1,4); o+=nv*4+ns*8; I=np.frombuffer(b[o:],np.uint16 if nv<65536 else np.uint32,ni).reshape(-1,3).astype(int)
DR=np.c_[17000+P[:,0],P[:,2]-80,4000-P[:,1]][I]; DR=DR[C[I[:,0],3]!=255]; N3=np.cross(DR[:,1]-DR[:,0],DR[:,2]-DR[:,0]); LG=np.linalg.norm(N3,axis=1); gut=(LG>.02)&(np.abs(N3[:,1])<.2*LG); DR=DR[gut]; N3=N3[gut]/LG[gut][:,None]
for q in NEU:
    t=np.array(q[2:4]); n=np.array([-t[1],t[0]]); A=np.array(q[:2]); d=DR[:,:,[0,2]]-A; u=d@t; w=d@n; W=q[5]*q[7]
    m=(np.abs(N3[:,0]*n[0]+N3[:,2]*n[1])>.9)&(np.minimum(u.max(1),W)-np.maximum(u.min(1),0)>.4)&(np.abs(w).max(1)<1.0)&(DR[:,:,1].max(1)>q[4]+1); v=float(w[m].max()) if m.any() else 0
    if v>.04: q[0]=round(q[0]+n[0]*v,2); q[1]=round(q[1]+n[1]*v,2); print('vorgesetzt',q[11],round(v,2))
ALT=[f for f in json.load(open('data/stein.json')) if len(f)<12 or not isinstance(f[11],str)]
def doppelt(f):
    c=np.array([f[0]+f[2]*f[5]*f[7]/2,f[1]+f[3]*f[5]*f[7]/2])
    for q in NEU:
        a=c-np.array(q[:2]); u=a@np.array(q[2:4]); w=a@np.array([-q[3],q[2]])
        if f[2]*q[2]+f[3]*q[3]>.8 and -.5<u<q[5]+.5 and abs(w)<2.2: return True
    return False
R=[f for f in ALT if not doppelt(f)]+NEU; print(len(ALT),'->',len(R)); json.dump(R,open('data/stein.json','w'),separators=(',',':'))
