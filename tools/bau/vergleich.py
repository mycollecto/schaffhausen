"""Bildvergleich an festen Orten (Idee aus Playwright): zeigt ungewollte Änderungen, die man beim Hinsehen verpasst.
flock /tmp/browser.lock python3 tools/bau/vergleich.py          vergleicht mit tools/bau/soll/*.webp, Ende 1 bei Abweichung (Bilder in bild/v_*.png: soll | ist | Unterschied)
… vergleich.py neu        legt neue Sollbilder ab (nur nach Ansehen)      … vergleich.py voll   vergleicht mit ?voll (ohne fest.js), beide frisch"""
import asyncio,sys,os,io
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from gemein import ARGS,CHROME
P=os.environ.get('PORT','8766'); S='tools/bau/soll'; ART=sys.argv[1] if len(sys.argv)>1 else ''
# Name, Auto (x,z,Richtung), Zeit
ORTE=[('bruecke',676,116,-2.2,'Abend'),('altstadt',204,-69,1.0,'Tag'),('schifflaende',760,100,-1.2,'Tag'),('neuhausen',-965,1570,.6,'Abend'),('rheinfall',-1500,1960,-1.6,'Tag'),('randen',-600,-900,.8,'Abend')]
ZUFALL="window.__manual=1;window.__t=400;(()=>{let s=7;Math.random=()=>(s=s*16807%2147483647)/2147483647})()"
async def lauf(b,frage):
  g=await b.new_page(viewport={'width':640,'height':360}); g.set_default_timeout(0); await g.add_init_script(ZUFALL); await g.goto(f'http://127.0.0.1:{P}/?q={os.environ.get("STUFE","0")}{frage}'); await g.wait_for_function('window.__ready'); R={}
  await g.add_style_tag(content='body *{visibility:hidden!important}body>canvas,#c{visibility:visible!important}')
  for n,x,z,yaw,zeit in ORTE:
    await g.evaluate("""async([x,z,yaw,zeit])=>{const v=__v3,C=v.C;v.IN.on=false;v.IN.fly=0;C.x=C.ox=x;C.z=C.oz=z;C.yaw=yaw;C.vx=C.vz=C.sp=0;v.nachladen(x,z,0,0,v.insSG);v.zeit(zeit);v.uTag.value=zeit==='Tag'?1:0;v.licht();const a=performance.now();while(performance.now()-a<11e3){v.lade?.(.4);await new Promise(r=>setTimeout(r,150))}const ok=v.NETZ?.nah(x,z,1,true)||v.NETZ?.nah(x,z,1,false);const h=ok||{x,z,e:null};if(!ok)console.log("ohne Strasse",x,z);const a0=ok?v.NETZ.P[h.e.a]:[0,0],b0=ok?v.NETZ.P[h.e.b]:[Math.sin(yaw),Math.cos(yaw)],r=Math.atan2(b0[0]-a0[0],b0[1]-a0[1]),w=Math.cos(r-yaw)<0?r+Math.PI:r,gy=v.groundAt(h.x,h.z,v.hAt(h.x,h.z)+2);C.x=C.ox=h.x;C.z=C.oz=h.z;C.y=gy;C.yaw=w;window.__t=400;for(const l of [v.NA,v.NP])for(const o of l){o.e=null;if(o.g)o.g.visible=false}
      for(let i=0;i<4000&&(i<5||v.hlStand().laeuft);i++)v.HL(C,40);for(let i=0;i<10;i++){v.step1(.016);v.camera.position.set(h.x-Math.sin(w)*7,gy+3.2,h.z-Math.cos(w)*7);v.camera.lookAt(h.x+Math.sin(w)*40,gy+4,h.z+Math.cos(w)*40);v.camera.updateMatrixWorld();v.schatten();for(let q=0;q<12;q++)v.sichtTick();v.uFrisch.value=i<2?1:0;v.pipe.render();await v.renderer.backend.device.queue.onSubmittedWorkDone();await new Promise(requestAnimationFrame)}}""",[x,z,yaw,zeit])
    R[n]=Image.open(io.BytesIO(await g.screenshot())).convert('RGB')
  await g.close(); return R
def anders(a,b):
  f=lambda i:np.asarray(i.resize((160,90),Image.BOX)).astype(float); d=np.abs(f(a)-f(b)).mean(2); return float((d>22).mean()*100),float(d.mean())
async def main():
  rot=0; os.makedirs('bild',exist_ok=True)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME,args=ARGS); ist=await lauf(b,'')
    if ART=='neu':
      os.makedirs(S,exist_ok=True); [i.save(f'{S}/{n}.webp',quality=80) for n,i in ist.items()]; print('Sollbilder abgelegt'); await b.close(); return 0
    soll=await lauf(b,'&voll') if ART=='voll' else {n:Image.open(f'{S}/{n}.webp').convert('RGB') for n in ist}; await b.close()
  for n,i in ist.items():
    q,m=anders(soll[n],i); schlecht=q>4 or m>7; rot|=schlecht; print('ROT ' if schlecht else 'ok  ',n,f'{q:.1f} % der Fläche anders, Mittel {m:.1f}')
    d=Image.fromarray(np.clip(np.abs(np.asarray(soll[n]).astype(int)-np.asarray(i))*3,0,255).astype(np.uint8)); c=Image.new('RGB',(1920,360)); [c.paste(x,(k*640,0)) for k,x in enumerate((soll[n],i,d))]; c.save(f'bild/v_{n}.png')
  return rot
sys.exit(asyncio.run(main()))
