"""Eigene Blattzweige für nahe Bäume: Linde | Ahorn | Tanne, je 512 px, Ansatz unten in der Mitte -> tex/zweig.webp"""
import cairocffi as cairo, numpy as np, cv2, math
from PIL import Image
rg=np.random.default_rng(12); N=1024; sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,N*3,N); k=cairo.Context(sf); k.set_line_cap(cairo.LINE_CAP_ROUND)
LINDE=[(0,0),(.04,-.30),(.22,-.46),(.48,-.42),(.76,-.22),(1,0)]
AH=[(0,0),(.02,-.30),(-.02,-.46),(.24,-.40),(.40,-.66),(.50,-.34),(.62,-.34),(.80,-.30),(.78,-.16),(1,0)]
def blatt(x,y,a,L,c,art):
    k.save(); k.translate(x,y); k.rotate(a); k.scale(L,L*rg.uniform(.55,1)); P=LINDE if art==0 else AH; Q=P+[(u,-v) for u,v in P[-2:0:-1]]
    k.move_to(*Q[0])
    if art==0:
        for i in range(1,len(Q)+1):
            p0,p1,p2,p3=Q[i-2],Q[i-1],Q[i%len(Q)],Q[(i+1)%len(Q)]; k.curve_to(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
    else:
        for q in Q[1:]: k.line_to(*q)
    k.close_path(); g=cairo.LinearGradient(.3,-.5,.5,.5); d=rg.uniform(.08,.22); g.add_color_stop_rgb(0,*[min(1,v*(1+d)) for v in c]); g.add_color_stop_rgb(.49,*[min(1,v*(1+d*.4)) for v in c]); g.add_color_stop_rgb(.51,*[v*(1-d*.6) for v in c]); g.add_color_stop_rgb(1,*[v*(1-d) for v in c]); k.set_source(g); k.fill()
    k.set_line_width(.022); k.set_source_rgba(min(1,c[0]*1.45),min(1,c[1]*1.28),c[2]*1.3,.75); k.move_to(0,0); k.line_to(.95,0)
    for f in(.2,.42,.62): 
        for s in(-1,1): k.move_to(f,0); k.line_to(f+.22,s*.3*(1-f*.5))
    k.stroke(); k.restore()
def ast(p,w,c=(.24,.17,.10)):
    k.move_to(*p[0]); [k.line_to(*q) for q in p[1:]]; k.set_line_width(w); k.set_source_rgb(*c); k.stroke()
def zweig(art,ox):
    k.save(); k.rectangle(ox,0,N,N); k.clip(); T=[]; B=[]
    def wachs(x,y,a,L,lv):
        n=max(4,int(L/(34 if lv==0 else 40))); p=[(x,y)]
        for i in range(n):
            f=(i+1)/n; a+=rg.uniform(-.13,.13)+(.03*np.sign(math.cos(a)) if lv else (-math.pi/2-a)*.35); x+=math.cos(a)*L/n; y+=math.sin(a)*L/n; p.append((x,y))
            if lv<1 and .1<f<.97 and i%2==0:
                for s in((-1,1) if lv==0 else ((-1)**i,)): wachs(x,y,a+s*rg.uniform(.6,.95),L*(.50-.22*f)*rg.uniform(.8,1.1),lv+1)
            if lv or f>.5:
                for s in(-1,1): B.append((x,y,a+s*rg.uniform(.45,1.15),rg.uniform(58,92),rg.uniform()))
        B.append((x,y,a,96,1)); T.append((p,7-lv*2))
    wachs(ox+N/2,N-6,-math.pi/2,N*.78,0)
    for p,w in T: ast(p,w)
    B=[B[i] for i in rg.permutation(len(B))]; m=len(B)
    for i,(x,y,a,L,t) in enumerate(B):
        if not(ox+70<x<ox+N-70 and 70<y): continue
        s=.42+.58*i/m; g=rg.uniform(); c=((.27+.17*g)*s,(.43+.16*g)*s,(.13+.06*g)*s) if art==0 else ((.25+.14*g)*s,(.40+.15*g)*s,(.15+.05*g)*s); blatt(x+math.cos(a)*7,y+math.sin(a)*7,a,L,c,art)
    k.restore(); print(art,m)
zweig(0,0); zweig(1,N)
def tanne(ox):
    k.save(); k.rectangle(ox,0,N,N); k.clip()
    def nadeln(x,y,a,L,s,lang):
        m=int(L/4.2); ast([(x,y),(x+math.cos(a)*L,y+math.sin(a)*L)],5,(.22*s,.15*s,.09*s))
        for j in range(m):
            f=j/m; X=x+math.cos(a)*L*f; Y=y+math.sin(a)*L*f; l=lang*(1-.4*f)
            for sd in(-1,1):
                b=a+sd*(1.05-.35*f)+rg.uniform(-.2,.2); t=rg.uniform(); q=s*(.8+.35*f); ast([(X,Y),(X+math.cos(b)*l,Y+math.sin(b)*l)],4.6,((.11+.09*t)*q,(.25+.13*t)*q,(.12+.07*t)*q))
    for lay in(.6,1.):
        for i in range(9):
            f=i/8; y=N-60-f*N*.80
            for sd in(-1,1):
                a=-math.pi/2+sd*rg.uniform(.75,1.05); L=(N*.44*(1-f*.80)+36)*rg.uniform(.75,1.05); x=ox+N/2; nadeln(x,y,a,L,lay*rg.uniform(.8,1.1),26)
                for g in(.4,.7): 
                    for s2 in(-1,1): nadeln(x+math.cos(a)*L*g,y+math.sin(a)*L*g,a+s2*.7,L*.34*(1.2-g),lay*rg.uniform(.85,1.15),24)
        nadeln(ox+N/2,N-10,-math.pi/2,N*.93,lay,26)
    k.restore()
tanne(2*N)
b=np.frombuffer(sf.get_data(),'u1').reshape(N,N*3,4); b=cv2.resize(b,(N*3//2,N//2),interpolation=cv2.INTER_AREA).astype('f4')/255; al=b[...,3]; rgb=b[...,2::-1]/np.maximum(al,1e-3)[...,None]; M=N//2
for h in range(3):
    s=np.s_[:,h*M:(h+1)*M]; A=al[s]; q=rgb[s]; w=cv2.GaussianBlur(A,(0,0),10)[...,None]+1e-4; bl=cv2.GaussianBlur(q*A[...,None],(0,0),10)/w; far=(q*A[...,None]).sum((0,1))/A.sum(); bl=np.where(w>.01,bl,far); rgb[s]=np.where(A[...,None]>.5,q,bl); print('Deckung',A.mean())
im=(np.dstack([np.clip(rgb,0,1),al])*255).astype('u1'); Image.fromarray(im,'RGBA').save('tex/zweig.webp',quality=82,method=6,exact=True)
v=im[...,:3]*(im[...,3:]/255.)+np.array([200,215,235])*(1-im[...,3:]/255.); Image.fromarray(v.astype('u1')).save('/tmp/zweig.png')
