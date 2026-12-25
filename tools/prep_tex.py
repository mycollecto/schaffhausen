"""Own procedural textures: detail.webp (asphalt | slabs | cobbles | clouds, grey heights), grass.webp, leaf.webp (leaf cluster | fir spray, alpha)."""
import numpy as np, cv2, cairocffi as cairo, math
from PIL import Image
O='out/data/tex/'; N=512; rg=np.random.default_rng(7)
def noise(lo,hi,seed=0,slope=0.):      # tileable band-limited noise, 0..1
    r=np.random.default_rng(seed); f=np.fft.fftfreq(N)*N; R=np.hypot(*np.meshgrid(f,f)); F=np.fft.fft2(r.normal(size=(N,N)))
    F*=((R>=lo)&(R<=hi))/np.maximum(R,1)**slope; a=np.real(np.fft.ifft2(F)); a/=a.std()+1e-9; return np.clip(a*.18+.5,0,1)
def wrapblur(a,s): p=int(s*4)+2; return cv2.GaussianBlur(np.pad(a,p,mode='wrap').astype('f4'),(0,0),s)[p:-p,p:-p]
# asphalt: chippings in bitumen, worn patches, a few hairline cracks (tile = 2.5 m)
chip=noise(70,190,1); as_=.44+.30*(np.clip((chip-.5)*2.6,-.6,1))+.16*(noise(2,9,2,1)-.5)+.12*(noise(20,60,3)-.5)
cr=np.abs(noise(1,7,4,1.2)-.5); as_-=.22*np.exp(-(cr/.0035)**2)*(noise(1,3,5)>.56)
# concrete slabs 50 cm (tile = 2 m)
y,x=np.mgrid[0:N,0:N]; S=128; row=y//S; xx=(x+(row%2)*S//2)%N; u=xx%S; v=y%S; e=np.minimum(np.minimum(u,S-1-u),np.minimum(v,S-1-v))
idv=rg.uniform(-.09,.09,(4,4))[row,xx//S]; pl=.62+idv+.10*(noise(60,200,11)-.5)+.16*(noise(2,12,12,1)-.5); pl*=.35+.65*np.clip((e-1.5)/3.5,0,1)
# cobbles 11 cm (tile = 2 m)
C=N/18; ro=np.floor(y/C).astype(int); jx=rg.uniform(-2.5,2.5,(18,1))[ro%18,0]; xs=(x+(ro%2)*C/2+jx)%N; cx=np.floor(xs/C).astype(int)%18; uu=xs/C%1-.5; vv=y/C%1-.5
q=(np.abs(uu)**3.2+np.abs(vv)**3.2)**(1/3.2); dome=np.clip(1-(q/.47)**5,0,1)**.6; cb=.16+dome*(.42+rg.uniform(-.12,.16,(18,18))[ro%18,cx])+.10*(noise(60,200,21)-.5)*dome
# clouds
c=noise(1,120,31,1.75); c=(c-c.min())/(c.max()-c.min()); 
Image.fromarray((np.clip(np.hstack([as_,pl,cb,c]),0,1)*255).astype('u1')).save(O+'detail.webp',quality=86,method=6)
# grass: thousands of blades, painted dark to light (tile = 1.6 m)
g=np.zeros((N*2,N*2,3),'f4')+(.05,.085,.03)
M=N*2
for k in range(26000):
    d=k/26000; px,py=rg.uniform(0,M,2); a=rg.uniform(0,2*math.pi); L=rg.uniform(14,46); b=a+rg.uniform(-.6,.6)
    p=np.array([[px,py],[px+math.cos(a)*L*.5,py+math.sin(a)*L*.5],[px+math.cos(a)*L*.5+math.cos(b)*L*.5,py+math.sin(a)*L*.5+math.sin(b)*L*.5]])
    t=rg.uniform(); col=np.array([.13+.20*t,.24+.20*t,.055+.06*t])*(.35+.85*d); 
    if rg.uniform()<.05: col=np.array([.42,.38,.20])*(.5+.6*d)
    for ox in(-M,0,M):
        for oy in(-M,0,M):
            r=p+(ox,oy)
            if r[:,0].max()<0 or r[:,0].min()>M or r[:,1].max()<0 or r[:,1].min()>M: continue
            cv2.polylines(g,[np.round(r*8).astype('i4')],False,tuple(map(float,col)),2,cv2.LINE_AA,3)
g=cv2.resize(g,(N,N),interpolation=cv2.INTER_AREA); g*=(.85+.3*noise(1,5,41,1))[...,None]
Image.fromarray((np.clip(g,0,1)**(1/2.2)*255).astype('u1')).save(O+'grass.webp',quality=84,method=6)
# leaf cluster and fir spray with alpha
W=512; sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W*2,W); k=cairo.Context(sf); k.set_line_cap(cairo.LINE_CAP_ROUND)
def leaf(x,y,a,L,col):
    k.save(); k.translate(x,y); k.rotate(a); k.move_to(0,0); k.curve_to(L*.25,-L*.34,L*.72,-L*.30,L,0); k.curve_to(L*.72,L*.30,L*.25,L*.34,0,0); k.set_source_rgb(*col); k.fill()
    k.move_to(L*.05,0); k.line_to(L*.9,0); k.set_line_width(1.1); k.set_source_rgba(col[0]*1.35,col[1]*1.25,col[2]*1.2,.8); k.stroke(); k.restore()
k.rectangle(0,0,W,W); k.clip()
for i in range(16):
    a=i/16*6.283+rg.uniform(-.2,.2); r=rg.uniform(110,178); k.move_to(256,256); k.curve_to(256+math.cos(a)*r*.4,256+math.sin(a)*r*.4,256+math.cos(a+.3)*r*.7,256+math.sin(a+.3)*r*.7,256+math.cos(a+.2)*r,256+math.sin(a+.2)*r); k.set_line_width(3.5); k.set_source_rgb(.23,.17,.11); k.stroke()
n=560
for i in range(n):
    d=i/n; a=rg.uniform(0,6.283); lob=1+.16*math.sin(a*5+1)+.10*math.sin(a*9+2); r=(rg.uniform()**.55)*184*lob; t=rg.uniform(); s=.34+.66*d
    col=((.30+.20*t)*s,(.46+.17*t)*s,(.14+.08*t)*s); leaf(256+math.cos(a)*r*.98,256+math.sin(a)*r*.98,a+rg.uniform(-1.2,1.2),rg.uniform(24,40),col)
k.reset_clip(); k.rectangle(W,0,W,W); k.clip(); k.translate(W,0)
def spray(x0,y0,a,L,lv,s):
    m=int(L/3.2)
    for j in range(m):
        f=j/m; x=x0+math.cos(a)*L*f; y=y0+math.sin(a)*L*f; nl=(20 if lv else 24)*(1-.45*f)
        for sd in(-1,1):
            b=a+sd*(1.0-.3*f)+rg.uniform(-.15,.15); t=rg.uniform(); k.move_to(x,y); k.line_to(x+math.cos(b)*nl,y+math.sin(b)*nl); k.set_line_width(3.); k.set_source_rgb((.13+.10*t)*s,(.27+.13*t)*s,(.12+.07*t)*s); k.stroke()
for lay in(.6,1.):
    for i in range(13):
        f=i/12
        for sd in(-1,1): spray(256+rg.uniform(-3,3),40+f*400,math.pi/2+sd*(1.15-.35*f)+rg.uniform(-.12,.12),(205*(1-f*.72)+20)*(.85 if lay<1 else 1),1,lay*rg.uniform(.8,1.1))
    spray(256,30,math.pi/2,460,0,lay)
b=np.frombuffer(sf.get_data(),'u1').reshape(W,W*2,4).astype('f4')/255; al=b[...,3]; rgb=b[...,2::-1]/np.maximum(al,1e-3)[...,None]
for h in(0,1):  # bleed colour under the transparent area so no dark fringe appears in the mip maps
    s=np.s_[:,h*W:(h+1)*W]; A=al[s]; q=rgb[s]; w=cv2.GaussianBlur(A,(0,0),12)[...,None]+1e-4; bl=cv2.GaussianBlur(q*A[...,None],(0,0),12)/w; far=(q*A[...,None]).sum((0,1))/A.sum(); bl=np.where(w>.01,bl,far); rgb[s]=np.where(A[...,None]>.5,q,bl)
im=np.dstack([np.clip(rgb,0,1),al]); Image.fromarray((im*255).astype('u1'),'RGBA').save(O+'leaf.webp',quality=84,method=6,exact=True)
