"""Himmel mit Volumenwolken: python3 himmel.py <breite> [bedeckung_tag bedeckung_abend] -> tag.webp, sky.webp (Werte / 1.25, sRGB)"""
import numpy as np,cv2,subprocess,sys,os
O='/home/claude/himmel'; here=os.path.dirname(os.path.abspath(__file__)); W=int(sys.argv[1]); H=W*1040//4096; ziel=sys.argv[4] if len(sys.argv)>4 else O
subprocess.check_call(['gcc','-O3','-march=native','-ffast-math','-o',f'{O}/wolken',f'{here}/wolken.c','-lm','-lpthread'])
az=((np.arange(W)+.5)/W-.5)*2*np.pi; el=np.clip(((H-1-np.arange(H))+.5-16*H/1040)/(1024*H/1040),0,1)*np.pi/2; A,E=np.meshgrid(az,el); d=np.stack([np.cos(A)*np.cos(E),np.sin(E),np.sin(A)*np.cos(E)],-1); n=lambda v:np.array(v)/np.linalg.norm(v); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); mix=lambda a,b,t:np.array(a)*(1-t[...,None])+np.array(b)*t[...,None]
y=d[...,1]
# Tag: klares Blau, zum Horizont heller, Schein um die Sonne
s=n([-.62,.62,.48]); sd=np.clip((d*s).sum(-1),0,1); tag=mix([.56,.71,.88],[.085,.225,.60],ss(0,.8,y)**.55)+np.array([1,.92,.78])*(sd**8*.10+sd**90*.30)[...,None]; tag=mix(tag,[.70,.79,.89],ss(.12,0,y)*.75)
# Goldene Stunde: Farbband am Horizont von Gold über Koralle zu Flieder, oben Violettblau
s=n([-.80,.30,.60]); sd=(d*s).sum(-1); w=np.degrees(np.arccos(np.clip(d[...,0]*n([-.8,0,.6])[0]+d[...,2]*n([-.8,0,.6])[2],-1,1)/1)); w=np.degrees(np.abs((A-np.arctan2(.6,-.8)+np.pi)%(2*np.pi)-np.pi))
hor=mix([1.0,.56,.14],[1.0,.29,.13],ss(5,48,w)); hor=hor*(1-ss(48,110,w))[...,None]+np.array([.76,.23,.30])*ss(48,110,w)[...,None]; hor=hor*(1-ss(110,178,w))[...,None]+np.array([.36,.20,.42])*ss(110,178,w)[...,None]
ob=mix([.27,.20,.43],[.11,.12,.32],ss(.35,1,y)); mi=mix([.84,.30,.28],[.36,.19,.42],ss(20,130,w)); ab=mix_=hor*(1-ss(.0,.30,y))[...,None]+mi*ss(.0,.30,y)[...,None]; ab=ab*(1-ss(.16,.72,y))[...,None]+ob*ss(.16,.72,y)[...,None]; c=np.clip(sd,0,1); ab=ab+np.array([1,.62,.26])*(c**10*.26+c**60*.32+c**500*.7)[...,None]
rng=np.random.default_rng(1)
for m,(nm,b) in enumerate((('tag',tag),('sky',ab))):
    b.astype('f4').tofile(f'{O}/bg.f32'); print(subprocess.check_output([f'{O}/wolken',str(m),str(W),str(H),f'{O}/bg.f32',f'{O}/o.f32',sys.argv[2+m] if len(sys.argv)>3 else '.5']).decode().strip())
    o=np.fromfile(f'{O}/o.f32','f4').reshape(H,W,3); o=cv2.GaussianBlur(o,(0,0),.55); k=np.concatenate([o[:,-8:],o,o[:,:8]],1); o=k[:,8:-8]; o=np.clip(o/1.25,0,1); g=np.where(o<.0031308,o*12.92,1.055*o**(1/2.4)-.055)*255+rng.uniform(-.7,.7,o.shape)
    cv2.imwrite(f'{ziel}/{nm}.webp',np.clip(g[...,::-1],0,255).round().astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,92]); print(nm,os.path.getsize(f'{ziel}/{nm}.webp')//1000,'KB')
