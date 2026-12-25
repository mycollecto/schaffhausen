import cv2,numpy as np,potrace
im=cv2.imread('/mnt/user-data/uploads/5ec2e1fe-image.jpg'); a=cv2.bilateralFilter(im,9,35,5).astype(int); B,G,R=a[...,0],a[...,1],a[...,2]; H,W=R.shape
yy,xx=np.mgrid[:H,:W]; rr=np.hypot(xx-1023.5,yy-1023.5); innen=rr<655
def pfad(m,turd=30,tol=.5):
    p=potrace.Bitmap(~m.astype(bool)).trace(turdsize=turd,opttolerance=tol,alphamax=.9); o=[]; f=lambda q:f'{q.x:.0f} {q.y:.0f}'
    for c in p:
        o.append('M'+f(c.start_point))
        for s in c.segments: o.append(('L'+f(s.c)+'L'+f(s.end_point)) if s.is_corner else 'C'+f(s.c1)+' '+f(s.c2)+' '+f(s.end_point))
        o.append('Z')
    return ''.join(o)
weiss=(R>205)&(G>200)&(B>200)&innen
nahw=cv2.dilate(weiss.astype(np.uint8),np.ones((3,3),np.uint8),iterations=42)>0
WASSER=1254
dunkel=((R+G+B)<175)&innen&~((yy>WASSER)&(B>75))
rosa=(R>190)&(G<125)&(B>90)&(B<190)&nahw&innen&~weiss
# nur die Schattenlinien der Schrift: hängen am dunklen Rand der Buchstaben, sind schmal
schmal=rosa&~(cv2.morphologyEx(rosa.astype(np.uint8),cv2.MORPH_OPEN,np.ones((26,26),np.uint8))>0)
n,l,st,_=cv2.connectedComponentsWithStats(schmal.astype(np.uint8)); lin=np.zeros_like(schmal)
for i in range(1,n):
    x,y,w,h,ar=st[i]
    if ar>250 and h>40 and y>930 and x>640: lin|=l==i
lin=cv2.dilate(lin.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))>0; lin&=~weiss
E1=[]
wm=(yy>WASSER)&innen&~dunkel&~weiss; px=a[wm].astype(np.float32); cv2.setRNGSeed(1)
_,lab,cen=cv2.kmeans(px[::7],9,None,(3,40,.5),4,cv2.KMEANS_PP_CENTERS)
full=a.reshape(-1,3).astype(np.float32); d=((full[:,None]-cen[None])**2).sum(2).argmin(1).reshape(H,W); d=cv2.medianBlur(d.astype(np.uint8),9)
gr=[((d==k)&wm).sum() for k in range(9)]; Z=np.argsort(gr)[::-1]; hexf=lambda c:'#%02x%02x%02x'%tuple(int(round(v)) for v in c[::-1])
wz=(yy>WASSER)&(rr<690)
for q,k in enumerate(Z[1:]): E1.append(f'<path fill="{hexf(cen[k])}" d="{pfad(cv2.dilate(((d==k)&wm).astype(np.uint8),np.ones((3,3)))>0,150,.8)}"/>')
def svg(teile,box): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}">{teile}</svg>'
defs='<defs><linearGradient id="s" gradientUnits="userSpaceOnUse" x1="0" y1="430" x2="0" y2="1110"><stop offset="0" stop-color="#ffae4d"/><stop offset=".55" stop-color="#ff6f68"/><stop offset="1" stop-color="#ff3d8b"/></linearGradient><clipPath id="k"><circle cx="1023.5" cy="1023.5" r="657"/></clipPath></defs>'
ringe='<circle cx="1023.5" cy="1023.5" r="771" fill="#1b1024"/><circle cx="1023.5" cy="1023.5" r="758.5" fill="none" stroke="#ff3d8b" stroke-width="25"/><circle cx="1023.5" cy="1023.5" r="706" fill="none" stroke="#ffad4f" stroke-width="27"/>'
bild=lambda mit:f'<g clip-path="url(#k)"><path fill="url(#s)" d="M360 360h1330v900H360z"/><path fill="{hexf(cen[Z[0]])}" d="M360 {WASSER}h1330v440H360z"/>'+''.join(E1)+f'<path fill="#1b1024" d="{pfad(dunkel|lin|(weiss if mit else weiss))}"/></g>'
s=defs+ringe+bild(1)+f'<path fill="#ff3d8b" d="{pfad(lin,60)}"/><path fill="#fff" d="{pfad(weiss)}"/>'
open('logo.svg','w').write(svg(s,'250 250 1547 1547'))
