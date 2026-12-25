# macht aus dem eigenen Titelbild (Farbe, Nacht, Weltkoordinaten je Bildpunkt) Plakat-Ebenen, die beim Laden nacheinander hochwachsen
import numpy as np, cv2, sys, os
t=sys.argv[1]; A=cv2.imread(f'{t}_Abend.png'); Nn=cv2.imread(f'{t}_Nacht.png'); h,w=A.shape[:2]
P=np.fromfile(f'{t}.pos',np.float32).reshape(-1,w,4)[:h]; x,y,z,a=[P[...,i] for i in range(4)]; d=np.hypot(x-905,z-118); sky=a<.5
# Plakatstil: Flächen beruhigen, Töne stufen, dunkle Kontur
B=A.copy()
for _ in range(3): B=cv2.bilateralFilter(B,9,38,7)
B=cv2.pyrMeanShiftFiltering(B,6,16); L=cv2.cvtColor(B,cv2.COLOR_BGR2LAB).astype(np.float32); l=L[...,0]; q=26.; k=l/q; f=k-np.floor(k); L[...,0]=q*(np.floor(k)+np.clip((f-.5)*5+.5,0,1)); L[...,1:]=128+(L[...,1:]-128)*1.22; B=cv2.cvtColor(np.clip(L,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
g=cv2.GaussianBlur(cv2.cvtColor(B,cv2.COLOR_BGR2GRAY),(0,0),.8).astype(np.float32); e=np.hypot(cv2.Sobel(g,cv2.CV_32F,1,0),cv2.Sobel(g,cv2.CV_32F,0,1)); ld=np.log(np.where(sky,3000,d)+20); ed=np.hypot(cv2.Sobel(ld,cv2.CV_32F,1,0),cv2.Sobel(ld,cv2.CV_32F,0,1))
E=np.clip((e-70)/130,0,1)*.45; E=np.maximum(E,np.clip((ed-.35)/.5,0,1)*.8); E[sky]=0; wasser=(~sky)&(y<11.6)&(y>8)&(x<905)
E[wasser]*=.25; B=(B*(1-E[...,None])+np.array([52,22,40])*E[...,None]).astype(np.uint8)
np.save('wasser.npy',wasser)
# Ebenen von hinten nach vorn; jede deckt nur ab, was hinter der nächsten hervorschaut
rechts=np.arange(w)[None,:]>w*.5; berg=(x>540)&(x<900)&(z<-15)&(~sky)&(y>18)
E_={'huegel':(~sky)&(d>900),'stadt':(~sky)&(d>330)&(d<=900)&~wasser,'munot':berg,'wasser':wasser}
rest=(~sky)&~wasser&~berg&(d<=330)
for n,m in E_.items(): print(n,m.mean())
E_['rechts']=rest&(z<118); E_['links']=rest&(z>=118)
for n,c in zip(E_,[(255,0,0),(0,255,0),(0,0,255),(255,255,0),(0,255,255),(255,0,255)]):
    pass
v=np.zeros_like(A); 
for n,c in zip(E_,[(255,0,0),(0,255,0),(0,0,255),(255,255,0),(0,255,255),(255,0,255)]): v[E_[n]]=c
cv2.imwrite('eb.png',np.vstack([B,v])); np.savez_compressed(f'{t}_eb.npz',B=B,**E_)
from PIL import Image
n,lab,st,_=cv2.connectedComponentsWithStats(wasser.astype(np.uint8)); W=lab==1+np.argmax(st[1:,4]); K=(~sky)&~W
flach=K&(y<13.6)&(y>9)&(d<330); n,lab,st,_=cv2.connectedComponentsWithStats(flach.astype(np.uint8)); gross=np.isin(lab,[i for i in range(1,n) if st[i,4]>w*h*.0012]); boden=W|(flach&gross)
O=K&~boden; huegel=O&(d>900); munot=O&berg; stadt=O&(d>330)&~huegel&~munot; vorn=O&~huegel&~munot&~stadt
# Häuser und Bäume vorn an Tiefensprüngen trennen
kern=(vorn&(ed<.10)).astype(np.uint8); n,lab,st,cen=cv2.connectedComponentsWithStats(kern,connectivity=4); ok=[i for i in range(1,n) if st[i,4]>w*h*.0016]; M=np.where(np.isin(lab,ok),lab,0).astype(np.int32)
# Rest dem nächsten Stück zuschlagen
D,ix=cv2.distanceTransformWithLabels((M==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); lut=np.zeros(ix.max()+1,np.int32); lut[ix[M>0]]=M[M>0]; M=np.where(vorn,lut[ix],0)
S=[(i,np.median(d[M==i]),(M==i).sum()) for i in ok]; S.sort(key=lambda s:-s[1]); print(len(S),'Stücke')
FOLGE=[('huegel',huegel),('boden',boden),('stadt',stadt)]+[(f'h{k}',M==i) for k,(i,_,_) in enumerate(S)]+[('munot',munot)]
def ebene(m,bis):
    # Spalten nach unten verlängern, damit beim Wachsen nichts schwebt; Rand weich
    a=m.astype(np.uint8)*255; R=B.copy()
    if bis:
        # weiche Grundfarbe je Spalte statt Streifen: Mittel der Ebene, waagrecht stark geglättet
        g=m.astype(np.float32); su=np.array([(B[...,k]*g).sum(0) for k in range(3)]); an=g.sum(0); sg=w*.03 if bis=='breit' else 14
        G=lambda v:cv2.GaussianBlur(v.reshape(1,-1).astype(np.float32),(0,0),sg)[0]
        fa=np.stack([G(su[k])/np.maximum(G(an),1e-3) for k in range(3)],1); mi=(su.sum(1)/an.sum()); fa=np.where((G(an)>.5)[:,None],fa,mi)
        sp=np.where(m.any(0))[0]; top=np.full(w,-1.); top[sp]=m.argmax(0)[sp]
        if bis=='breit': top=np.interp(np.arange(w),sp,top[sp]); sp=np.arange(w)
        if bis=='breit': fa=fa*.35+np.array([128.,112,186])*.65; gl_=cv2.GaussianBlur(top.reshape(1,-1).astype(np.float32),(0,0),w*.02)[0]; top=np.where(m.any(0),top,np.minimum(gl_,top+14))
        leer=[np.where(~boden[:,c])[0][-1]+1 for c in range(w)]
        for c in sp:
            o=int(top[c]); u=np.where(m[:,c])[0]; u=u[-1] if len(u) else o; gr=np.where(boden[u:,c])[0]; e=leer[c] if bis=='breit' else u+(gr[0] if len(gr) else h-u); e=max(e,u+1)
            r=np.arange(o,e); f=~m[r,c]; t_=np.clip((r[f]-o)/(h*.30),0,1)[:,None]; R[r[f],c]=np.clip(fa[c]*((.98-.22*t_) if bis=='breit' else (.86-.34*t_)),0,255).astype(np.uint8); a[r,c]=255
    a=cv2.GaussianBlur(a,(0,0),.6); q=np.dstack([cv2.cvtColor(R,cv2.COLOR_BGR2RGB),a]); return q
T=[]; 
for nme,m in FOLGE:
    q=ebene(m,'breit' if nme=='huegel' else '' if nme=='boden' else 'eng'); q[...,3][q[...,3]<8]=0; ys,xs=np.where(q[...,3]>0); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; T.append((nme,q[y0:y1,x0:x1],x0,y0,float(np.median(d[m]))))
# Fensterlichter aus dem Nachtbild
N=Nn.astype(np.float32); warm=np.clip((N[...,2]-105)/90,0,1)*np.clip((N[...,2]-N[...,0]-28)/50,0,1); warm[~K]=0; warm[boden]*=.3; warm[munot]*=.55; gl=np.clip(warm+.55*cv2.GaussianBlur(warm,(0,0),5)+.0,0,1); q=np.dstack([np.full((h,w),255,np.uint8),np.full((h,w),206,np.uint8),np.full((h,w),112,np.uint8),(gl*245).astype(np.uint8)]); q[...,3][q[...,3]<8]=0
ys,xs=np.where(q[...,3]>0); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; T.append(('licht',q[y0:y1,x0:x1],x0,y0,0))
# Himmel klein und weich
hi=cv2.resize(cv2.inpaint(cv2.resize(A,(w//4,h//4),interpolation=cv2.INTER_AREA),cv2.dilate(cv2.resize((~sky).astype(np.uint8),(w//4,h//4)),np.ones((5,5))),5,cv2.INPAINT_TELEA),(w//4,h//4)); hi=cv2.GaussianBlur(hi,(0,0),2)
aus='/home/claude/schaffhausen/titel'; os.makedirs(aus,exist_ok=True); cv2.imwrite(f'{aus}/{t}_himmel.webp',hi,[cv2.IMWRITE_WEBP_QUALITY,82])
# Bogen: Stücke regalweise packen
order=sorted(range(len(T)),key=lambda i:-T[i][1].shape[0]); BW=2048 if w>h else 1024; px=py=rh=0; pos={}
for i in order:
    hh,ww=T[i][1].shape[:2]
    if px+ww+2>BW: px=0; py+=rh+2; rh=0
    pos[i]=(px,py); px+=ww+2; rh=max(rh,hh)
BH=py+rh; Bo=np.zeros((BH,BW,4),np.uint8)
for i,(px,py) in pos.items(): q=T[i][1]; Bo[py:py+q.shape[0],px:px+q.shape[1]]=q
Image.fromarray(Bo).save(f'{aus}/{t}.webp',quality=80,method=6,alpha_quality=88); import json
json.dump({'w':w,'h':h,'bw':BW,'bh':BH,'t':[[T[i][0],int(T[i][2]),int(T[i][3]),T[i][1].shape[1],T[i][1].shape[0],pos[i][0],pos[i][1]] for i in range(len(T))]},open(f'{t}.json','w')); print(BW,BH,os.path.getsize(f'{aus}/{t}.webp'),os.path.getsize(f'{aus}/{t}_himmel.webp'),[(q[0],q[1].shape[:2],q[2],q[3],round(q[4])) for q in T])
