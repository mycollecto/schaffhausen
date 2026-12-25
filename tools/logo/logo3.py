"""Logo mit Altstadt (Münster links, St. Johann rechts; Wahl vom 24.12.2026): zeichnet aus dem Entwurf die Seiten nach und setzt sie in logo/logo.svg.
python3 tools/logo/logo3.py <Entwurf.jpg>   Schrift, Ringe und Wasser bleiben wie in logo2.py."""
import cv2,numpy as np,potrace,re,sys
im=cv2.imread(sys.argv[1]); im=cv2.resize(im,(2048,2048),interpolation=cv2.INTER_AREA) if im.shape[0]!=2048 else im
a=cv2.bilateralFilter(im,7,30,4).astype(int); B,G,R=a[...,0],a[...,1],a[...,2]; H,W=R.shape; yy,xx=np.mgrid[:H,:W]; rr=np.hypot(xx-1023.5,yy-1023.5)
def pfad(m,turd=30,tol=.5):
    o=[]; f=lambda q:f'{q.x:.0f} {q.y:.0f}'
    for c in potrace.Bitmap(~m.astype(bool)).trace(turdsize=turd,opttolerance=tol,alphamax=.8):
        o.append('M'+f(c.start_point))
        for s in c.segments: o.append(('L'+f(s.c)+'L'+f(s.end_point)) if s.is_corner else 'C'+f(s.c1)+' '+f(s.c2)+' '+f(s.end_point))
        o.append('Z')
    return ''.join(o)
seite=((xx<705)|(xx>1300))&(yy>640)&(yy<1258)
summe=R+G+B; dunkel=(summe<145)&(rr<668)&(yy<1262)
# Himmelsfarbe je Höhe: Verlauf des Logos; was davon abweicht, ist Haus oder Turm
st=[(400,(0xff,0xb1,0x4f)),(774,(0xff,0x74,0x66)),(1110,(0xff,0x3d,0x8b))]; y=np.arange(H); S=np.stack([np.interp(y,[p[0] for p in st],[p[1][k] for p in st]) for k in range(3)],1)[:,None,:]
ab=np.sqrt(((np.stack([R,G,B],2)-S)**2).sum(2)); farbe=seite&~dunkel&(rr<662)&(ab>62)&(summe>=145)
px=np.stack([R,G,B],2)[farbe].astype(np.float32); cv2.setRNGSeed(2); _,_,cen=cv2.kmeans(px[::5],5,None,(3,60,.3),6,cv2.KMEANS_PP_CENTERS)
Z=[(0xff,0xa8,0x4c),(0xa0,0x3a,0x68),(0x5d,0x25,0x50),(0xff,0x3d,0x82)]; print('Farben',cen.round())
d=((np.stack([R,G,B],2)[...,None,:]-np.array(Z)[None,None])**2).sum(3).argmin(2)
teile=''
for k,c in enumerate(Z):
    m=cv2.morphologyEx((farbe&(d==k)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m=cv2.dilate(m,np.ones((3,3),np.uint8))>0
    if m.sum()>300: teile+='<path fill="#%02x%02x%02x" d="%s"/>'%(*c,pfad(m,60))
s=open('logo/logo.svg').read(); P=list(re.finditer(r'<path fill="#1b1024" d="([^"]*)"/>',s)); alt=P[0]
# Burg in der Mitte bleibt, aussen gilt der neue Umriss
import subprocess
r=subprocess.run(['rsvg-convert','-w','1547','-h','1547'],input=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="250 250 1547 1547">'+alt[0]+'</svg>').encode(),stdout=subprocess.PIPE).stdout
b=cv2.imdecode(np.frombuffer(r,np.uint8),cv2.IMREAD_UNCHANGED)[...,3]>127; burg=np.zeros((H,W),bool); burg[250:1797,250:1797]=b
aussen=((xx<700)|(xx>1300))&(yy>560); burg=np.where(aussen,dunkel&(rr<664)|(rr>=650),burg); burg=cv2.morphologyEx(burg.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))>0
KREIS='<circle cx="1023.5" cy="1023.5" r="660" fill="none" stroke="#1b1024" stroke-width="9"/>'
neu=teile+f'<path fill="#1b1024" d="{pfad(burg)}"/>'
open(sys.argv[2] if len(sys.argv)>2 else 'logo/logo.svg','w').write((s[:alt.start()]+neu+s[alt.end():]).replace('</g>','</g>'+KREIS,1))
