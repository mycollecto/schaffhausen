import re
src=open('/tmp/logo.py').read().split("E1=[]")[0]; exec(src)
import random
u8=lambda m:m.astype(np.uint8); EL=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
rand=cv2.dilate(u8(weiss),EL(45)); rand=cv2.morphologyEx(rand,cv2.MORPH_CLOSE,EL(31))
s_=np.zeros_like(rand); dx,dy=17,13
for t in range(6,18,1): x,y=int(dx*t/17),int(dy*t/17); s_[y:,x:]|=rand[:H-y,:W-x]
burg=((R+G+B)<175)&(rr<668)&(yy<1262); burg|=(lin>0)&(yy<1262)|(rosa&nahw&(yy>930)&(xx>700)&(yy<1262)&(cv2.dilate(rand,EL(3))>0)) 
burg=cv2.morphologyEx(u8(burg),cv2.MORPH_CLOSE,EL(5))>0
# alles neben der Schrift unterhalb der Burg füllen (Reste der alten Schattenlinien)
burg|=(lin>0)&(yy<1262)
random.seed(7)
def linse(x,y,w,h): return f'M{x-w:.0f} {y:.0f}Q{x-w*.3:.0f} {y-h:.0f} {x+w*.15:.0f} {y-h*.9:.0f}T{x+w:.0f} {y:.0f}Q{x+w*.2:.0f} {y+h*1.1:.0f} {x-w*.2:.0f} {y+h*.8:.0f}T{x-w:.0f} {y:.0f}Z'
def feld(n,x0,x1,y0,y1,w0,w1,h): return ''.join(linse(random.uniform(x0,x1),y0+(y1-y0)*(i+.5)/n,random.uniform(w0,w1),h*random.uniform(.8,1.25)) for i in range(n))
wasser='<path fill="url(#w)" d="M360 1254h1330v440H360z"/><path fill="#4d7f9c" d="M360 1254h1330v9H360z"/>'
for c,p in (('#2f6f8a',feld(6,430,640,1290,1450,60,120,7)+feld(6,1400,1620,1290,1450,60,120,7)),('#ff3d8b',feld(5,560,690,1318,1420,60,110,10)+feld(5,1350,1490,1318,1420,50,95,9)),('#ff8f5e',feld(5,590,760,1440,1540,70,130,9)+feld(4,1280,1440,1440,1530,70,120,9)),('#ffb454',feld(4,840,1130,1520,1600,70,130,9)),('#7fd0c6',feld(5,800,1250,1590,1665,60,120,8)+feld(3,620,760,1560,1610,50,90,7)+feld(3,1290,1420,1550,1610,50,90,7))): wasser+=f'<path fill="{c}" d="{p}"/>'
defs='<defs><linearGradient id="s" gradientUnits="userSpaceOnUse" x1="0" y1="400" x2="0" y2="1110"><stop offset="0" stop-color="#ffb14f"/><stop offset=".55" stop-color="#ff7466"/><stop offset="1" stop-color="#ff3d8b"/></linearGradient><linearGradient id="w" gradientUnits="userSpaceOnUse" x1="0" y1="1254" x2="0" y2="1680"><stop offset="0" stop-color="#2b2a54"/><stop offset=".45" stop-color="#3a7690"/><stop offset="1" stop-color="#35b0b8"/></linearGradient><clipPath id="k"><circle cx="1023.5" cy="1023.5" r="657"/></clipPath></defs>'
ringe='<circle cx="1023.5" cy="1023.5" r="771" fill="#1b1024"/><circle cx="1023.5" cy="1023.5" r="758.5" fill="none" stroke="#ff3d8b" stroke-width="25"/><circle cx="1023.5" cy="1023.5" r="706" fill="none" stroke="#ffad4f" stroke-width="27"/>'
bild='<g clip-path="url(#k)"><path fill="url(#s)" d="M360 360h1330v900H360z"/>'+f'<path fill="#1b1024" d="{pfad(burg)}"/>'+wasser+'</g>'
schrift=f'<path fill="#ff3d8b" d="{pfad(s_)}"/><path fill="#1b1024" d="{pfad(rand)}"/><path fill="#fff" d="{pfad(weiss)}"/>'
S=lambda t,b:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b}"><title>Rhy City</title>{t}</svg>'
open('/tmp/logo/logo.svg','w').write(S(defs+ringe+bild+schrift,'250 250 1547 1547'))
# Nur Schriftzug
ys,xs=np.where(s_>0); open('/tmp/logo/schriftzug.svg','w').write(S(schrift,f'{xs.min()-4} {ys.min()-4} {xs.max()-xs.min()+8} {ys.max()-ys.min()+8}'))
# App-Symbol: Turm gross, Sonne, Wasser, ohne Schrift
import json; json.dump([int(ys.min()),int(ys.max())],open('/tmp/logo/z.json','w'))
turm=burg&(yy<1010)&(xx>560)&(xx<1480)
streifen=np.zeros_like(burg)
t2=burg.copy(); 
sym='<rect width="1024" height="1024" fill="#1b1024"/>'
open('/tmp/logo/burg.npy','wb').write(b''); np.save('/tmp/logo/burg.npy',burg)
b2=(burg&(rr<640))|((rand>0)&(yy>925)&(yy<1262)); huegel='M340 1160C560 1010 780 985 1023 985S1500 1010 1710 1160V1270H340Z'
ws='<path fill="url(#w)" d="M340 1200h1370v560H340z"/><path fill="#5b95ad" d="M340 1200h1370v12H340z"/>'
random.seed(3)
for c,p in (('#ff3d8b',linse(1023,1255,230,17)+linse(960,1300,150,14)),('#ff8f5e',linse(1060,1345,190,17)+linse(990,1390,130,14)),('#ffb454',linse(1035,1432,140,15)),('#7fd0c6',linse(700,1330,110,12)+linse(1340,1300,110,12)+linse(1300,1440,90,11)+linse(760,1450,90,11))): ws+=f'<path fill="{c}" d="{p}"/>'
voll='<path fill="url(#s)" d="M340 300h1370v960H340z"/>'
# Streifen über die ganze Breite: Burgmaske links/rechts verlängern
sym=defs+voll+f'<path fill="#1b1024" d="{pfad(cv2.morphologyEx(u8(b2&(xx>585)&(xx<1462)),cv2.MORPH_OPEN,np.ones((3,3)))>0)}"/>'
def zeilen(x):
    v=b2[430:1000,x].astype(int); e=np.flatnonzero(np.diff(v))+431; return [(int(p),int(q)) for p,q in zip(e[::2],e[1::2]) if v[int(p)-430]]
L_=[z for z in zeilen(592) if z[1]-z[0]<34]; R_=[z for z in zeilen(1455) if z[1]-z[0]<34]; print(L_,R_)
sym+=''.join(f'<path fill="#1b1024" d="M340 {a}H594V{b}H340z"/>' for a,b in L_)+''.join(f'<path fill="#1b1024" d="M1453 {a}H1710V{b}H1453z"/>' for a,b in R_)
sym+=f'<path fill="#1b1024" d="{huegel}"/>'+ws
open('/tmp/logo/symbol.svg','w').write(S(sym,'498 345 1050 1050'))
