"""Rheinfall aus der amtlichen Vermessung: Wasseroberfläche und Fels aus den Laserpunkten 2024 (swissSURFACE3D), Lage von Gischt, Fels und Moos aus SWISSIMAGE 2025 (10 cm). © swisstopo, bearbeitet.
Eingabe /home/claude/fall (p.laz -> pts.npy, ortho.png). Ausgabe data/fall.bgz (Höhen, zwei Felsen) und data/fall.webp (R Gischt, G Fels, B Moos)"""
import numpy as np,cv2,gzip,struct
from scipy import ndimage as nd
from skimage import measure
P=np.load('/home/claude/fall/pts.npy'); X0,Z0,X1,Z1=-1216,1936,-1056,2100; S=.5; W,H=int((X1-X0)/S)+1,int((Z1-Z0)/S)+1
def git(q,p,x0=X0,z0=Z0,s=S,w=W,h=H):
    j=np.round((q[:,0]-x0)/s).astype(int); i=np.round((q[:,1]-z0)/s).astype(int); k=(i>=0)&(i<h)&(j>=0)&(j<w); q,i,j=q[k],i[k],j[k]; k=i*w+j; o=np.lexsort((q[:,2],k)); k,z=k[o],q[o,2]; u,a,n=np.unique(k,return_index=True,return_counts=True); g=np.full(w*h,np.nan); g[u]=z[a+np.minimum((n*p).astype(int),n-1)]; return g.reshape(h,w)
def fuell(g):
    a,b=nd.distance_transform_edt(~np.isfinite(g),return_distances=False,return_indices=True); return g[a,b]
c=P[:,3]; ST=[(-1190,-1163.2,1993.5,2014.5),(-1173,-1152,2014.5,2035)]      # grosser Fels mit Fahne, kleiner Fels mit Fenster
xs=X0+np.arange(W)*S; zs=Z0+np.arange(H)*S; XX,ZZ=np.meshgrid(xs,zs)
wa=git(P[np.isin(c,(9,1))&(P[:,2]<9)],.5); bo=git(P[c==2],.5); bod=np.isfinite(bo); st=np.zeros((H,W),bool)
bf=fuell(bo); w=nd.median_filter(fuell(wa),5)
for a,b,d,e in ST:
    m=(XX>a-1)&(XX<b+1)&(ZZ>d-1)&(ZZ<e+1); hoch=m&(np.maximum(np.where(bod,bo,-99),np.nan_to_num(git(P[c==3],.9),nan=-99))>w.min()+1); st|=nd.binary_dilation(hoch,iterations=2)&m
wm=w.copy(); wm[st]=np.nan; wm=nd.gaussian_filter(fuell(wm),1.2); w=np.where(st,wm,w); w=np.where(w<-20.2,-20.5,w)
fest=nd.binary_opening(nd.binary_closing(bod,iterations=2),iterations=1)&~st; h=np.where(fest,np.maximum(nd.median_filter(bf,3),w-.2),w); h=nd.gaussian_filter(h,.6); h=np.where(h<-19,np.minimum(h,-21.8+np.clip((XX-X0-1)/9,0,1)*1.4+np.clip(h+20.5,0,2)),h); sued=nd.binary_erosion(fest&(ZZ>2070),iterations=2)      # Laufener Ufer bleibt Gelände
# Luftbild: 2200 px über x -1260..-1040, z 1900..2120
o=cv2.imread('/home/claude/fall/ortho.png').astype('f4'); f=10; o=o[int((Z0-1900)*f):int((Z1-1900)*f)+5,int((X0+1260)*f):int((X1+1260)*f)+5]; TW,TH=(W-1)*2,(H-1)*2; t=cv2.resize(o,(TW,TH),interpolation=cv2.INTER_AREA); B,G,R=[t[:,:,k] for k in range(3)]; V=t.max(2); hell=t.mean(2)
schatten=(B>R+22)&(V>70); gi=np.clip((hell-95)/90,0,1); gi=np.maximum(gi,np.where(schatten&(np.mgrid[0:TH,0:TW][0]*.25+Z0>2025),np.clip((hell-62)/45,0,1)*.95,0))
warm=(R-B); fe=np.clip((warm-3)/14,0,1)*np.clip((175-hell)/60+.6,0,1); fe=nd.gaussian_filter(fe,1.6); fe=np.clip((fe-.3)/.35,0,1); fb=cv2.resize(nd.gaussian_filter(fest.astype('f4'),1),(TW,TH)); fe=np.maximum(fe,np.clip(fb*1.6-.3,0,1)); gi*=1-fe*.85
zz,xx=np.mgrid[0:TH,0:TW]*.25; xx=xx+X0; zz=zz+Z0; insel=np.clip(1.15-np.hypot((xx+1137)/15,(zz-2010)/20)**4,0,1)*np.clip((90-hell)/30,0,1); insel=nd.gaussian_filter(insel,2.5); fe=np.maximum(fe,np.clip(insel*1.5,0,.95)); mo=np.maximum(np.clip((G-(R+B)/2-1)/14,0,1)*fe,insel*.9); mo=nd.gaussian_filter(mo,1.2)
cv2.imwrite('data/fall.webp',(np.dstack([mo,fe,gi])*255).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,88])
rng=np.random.default_rng(5)
def rausch(sh,k):
    a=nd.gaussian_filter(rng.normal(size=sh),k,mode='wrap'); return a/a.std()
netze=[]
for n,(a,b,d,e) in enumerate(ST):
    s=.4; ww,hh=int((b-a+4)/s),int((e-d+4)/s); q=P[(np.isin(c,(2,3))|((c==1)&(P[:,2]>-7)))&(P[:,0]>a)&(P[:,0]<b)&(P[:,1]>d)&(P[:,1]<e)]; q=q[q[:,2]<(1.35 if n else 1.6)]; g=git(q,.8,a-2,d-2,s,ww,hh); nah=nd.distance_transform_edt(~np.isfinite(g)); g=np.where(nah>1.6,-24,fuell(g)); g=nd.median_filter(g,3); g=nd.gaussian_filter(g,.55)
    y0,y1=-23.5,3.2; ny=int((y1-y0)/s); Y=y0+np.arange(ny)*s; sh=(ny,hh,ww); r1,r2,r3=rausch(sh,(1.1,3,3)),rausch(sh,(1.1,3,3)),rausch(sh,(1.5,1.5,1.5)); JJ,II=np.meshgrid(np.arange(ww),np.arange(hh)); D=np.empty(sh,'f4')
    for k in range(ny): hv=nd.map_coordinates(g,[II+r1[k]*.9,JJ+r2[k]*.9],order=1,mode='nearest'); D[k]=np.clip((hv-Y[k])/1.2,-3,3)+r3[k]*.22
    if n:      # Fenster im kleinen Fels: Lage und Form nach den Fotos des Auftraggebers (r7, r8)
        X=a-2+JJ*s
        for k in range(ny): D[k]=np.minimum(D[k],(np.hypot((X-(-1163.1-(Y[k]+6.4)*.12))/(.95+max(0,-6.4-Y[k])*.25),(Y[k]+6.6)/2.0)-1)*1.6)
    D[:,[0,-1],:]=-1; D[:,:,[0,-1]]=-1; D[-1]=-1; D=nd.gaussian_filter(D,.45); v,F,_,_=measure.marching_cubes(D,0); lab=measure.label(D>0); gr=np.bincount(lab.ravel())[1:].argmax()+1
    D[(lab!=gr)&(D>0)]=-.5; v,F,_,_=measure.marching_cubes(D,0); V3=np.c_[a-2+v[:,2]*s,y0+v[:,0]*s,d-2+v[:,1]*s]
    t0=V3[F]; nn=np.cross(t0[:,1]-t0[:,0],t0[:,2]-t0[:,0]); cen=t0.mean(1); 
    if (nn[:,1]*(cen[:,1]>np.median(cen[:,1]))).sum()<0: F=F[:,::-1]
    netze.append((V3,F)); print('Fels',n,len(V3),len(F),V3.min(0).round(1),V3.max(0).round(1),'Spitze',V3[V3[:,1].argmax()].round(1))
hq=np.round((h+30)*500).astype('<u2'); hq[sued]=0; b=struct.pack('<4i2f',X0,Z0,W,H,S,0)+hq.tobytes()
for V3,F in netze: b+=struct.pack('<2I',len(V3),len(F)*3)+np.round((V3-[X0,-30,Z0])*200).astype('<u2').tobytes()+F.astype('<u4').tobytes()
open('data/fall.bgz','wb').write(gzip.compress(b,9,mtime=0)); import os; print(os.path.getsize('data/fall.bgz'),os.path.getsize('data/fall.webp'),W,H)
v=cv2.resize((np.dstack([mo,fe,gi])*255).astype('u1'),(1000,1025)); gy,gx=np.gradient(h,S); sh=np.clip(.6+(-gx+gy)*.5/np.sqrt(1+gx*gx+gy*gy),0,1)*255; cv2.imwrite('/tmp/fc.jpg',np.hstack([v,cv2.cvtColor(cv2.resize(sh.astype('u1'),(1000,1025)),cv2.COLOR_GRAY2BGR)]))
