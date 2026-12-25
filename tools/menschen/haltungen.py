"""Weitere Haltungen (Reden, Zuhören, Sitzen) aus Microsoft Rocketbox an die Bewegungstexturen in menschen/*.bin anhängen.
Aufruf im Ordner mit A -> Rocketbox/Assets, three, i.html und einem Webserver auf 8770: python3 haltungen.py <Projektordner>"""
import asyncio,json,base64,sys,struct
import numpy as np
from playwright.async_api import async_playwright
Z=sys.argv[1]; L=[f'Female_Adult_{i}' for i in('01','05','07','09','11','15')]+[f'Male_Adult_{i}' for i in('03','05','06','12','13','20')]
JS="""async n=>{const main=['Pelvis','Spine','Spine1','Spine2','Neck','Head','L_Clavicle','L_UpperArm','L_Forearm','L_Hand','R_Clavicle','R_UpperArm','R_Forearm','R_Hand','L_Thigh','L_Calf','L_Foot','L_Toe0','R_Thigh','R_Calf','R_Foot','R_Toe0'].map(b=>'Bip01_'+b),s=n[0]=='M'?'m':'f',st='A/Animations/all_animations_max_motextr_static/'+s+'_',cl=[['A/Animations/all_animations_max_motextr_xy/'+s+'_walk_neutral_01'],[st+'idle_neutral_01'],[st+'gestic_talk_neutral_01',6],[st+'gestic_listen_neutral_01',8],[st+'sit_chair_idle_neutral_01',9]];
const g=await F(`A/Avatars/Adults/${n}/Export/${n}.fbx`);let m;g.traverse(q=>{if(q.isSkinnedMesh)m=q});const sk=m.skeleton,B=sk.bones,NF=36,bi=main.map(b=>B.findIndex(q=>q.name===b)),mix=new T.AnimationMixer(g),out=[];const info=[];
for(const [u,max] of cl){const c=(await F(u+'.max.fbx')).animations[0].clone();c.tracks=c.tracks.filter(t=>/quaternion$/.test(t.name)&&!/Footsteps/.test(t.name)||t.name==='Bip01.position');const pt=c.tracks.find(t=>t.name==='Bip01.position'),dz=pt.values.at(-1)-pt.values[2],D=max?Math.min(max,c.duration-.8):c.duration;info.push([c.duration,dz]);mix.stopAllAction();mix.clipAction(c).play();
 const bild=t=>{mix.setTime(t);g.updateMatrixWorld(true);return bi.map(i=>new T.Matrix4().multiplyMatrices(B[i].matrixWorld,sk.boneInverses[i]).multiply(m.bindMatrix))};
 for(let f=0;f<NF;f++){const t=D*f/NF;let R=bild(t*.99999);
  if(max&&f>=NF-7){const k=(f-(NF-7)+1)/8,w=k*k*(3-2*k),S=bild(Math.max(0,.001));R=R.map((M,b)=>{const p=new T.Vector3(),q=new T.Quaternion(),e=new T.Vector3(),p2=new T.Vector3(),q2=new T.Quaternion();M.decompose(p,q,e);S[b].decompose(p2,q2,e);
    /* Gelenk statt Ursprung überblenden, sonst reissen Glieder */const J=new T.Vector3().setFromMatrixPosition(new T.Matrix4().copy(sk.boneInverses[bi[b]]).invert()),bm=m.bindMatrix.clone().invert();J.applyMatrix4(bm);const j=J.clone().applyMatrix4(M).lerp(J.clone().applyMatrix4(S[b]),w);q.slerp(q2,w);const N=new T.Matrix4().compose(new T.Vector3(),q,e),o=J.clone().applyMatrix4(N);N.setPosition(j.sub(o));return N})}
  for(const M of R){const e=M.elements,off=out.length<NF*22*12?dz*f/NF:0;out.push(e[0],e[4],e[8],e[12]/100,e[1],e[5],e[9],e[13]/100,e[2],e[6],e[10],(e[14]-off)/100)}}}
return [out,info]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(); pg.set_default_timeout(0); await pg.goto('http://127.0.0.1:8770/i.html'); await pg.wait_for_function('window.ok')
    for n in L:
      o,info=await pg.evaluate(JS,n); M=np.array(o,np.float32).reshape(5,36,22,3,4); d=open(f'{Z}/menschen/{n}.bin','rb').read(); nv,n0,n1,nb,nf,st=struct.unpack('<6I',d[:24]); k=24+nv*(12+4+4+4+4)+((n0*2+3)//4)*4+((n1*2+3)//4)*4; alt=np.frombuffer(d,np.float16,nb*nf*2*12,k).reshape(2,36,22,3,4).astype(np.float32)
      dy=float(np.median(alt[0,:,:,1,3]-M[0,:,:,1,3])); M[...,1,3]+=dy; err=np.abs(M[:2]-alt).max(); assert err<.02,(n,err)
      becken=M[4,0,0]; open(f'{Z}/menschen/{n}.bin','wb').write(d[:k]+np.concatenate([alt,M[2:]]).astype(np.float16).tobytes()); print(n,'Abweichung',round(float(err),4),[round(x[0],1) for x in info],'Grösse',k+M.size*2,flush=True)
    await b.close()
asyncio.run(main())
