"""Fährt durch jeden Tunnel hinein und prüft, dass das Auto am anderen Ende auf der Strasse herauskommt und weiterfährt.
flock /tmp/browser.lock python3 tools/bau/tunnel.py"""
import asyncio,sys,os,json
from playwright.async_api import async_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from gemein import ARGS,CHROME
P=os.environ.get('PORT','8766')
JS="""async i=>{const v=__v3,C=v.C,p=v.TUN.P[i];if(!p.nach)return null;v.IN.on=false;v.IN.fly=0;v.HILF.aus=1;const s=(ms)=>new Promise(r=>setTimeout(r,ms));C.x=C.ox=p.x-p.dx*13;C.z=C.oz=p.z-p.dz*13;C.yaw=Math.atan2(p.dx,p.dz);C.vx=C.vz=C.sp=0;v.nachladen(p.x,p.z,0,0,v.insSG);for(let q=0;q<90&&!v.fertig(p.x,p.z);q++){v.lade(.4);await s(200)}for(let q=0;q<12;q++){v.lade(.4);await s(150)}
C.y=v.groundAt(C.x,C.z,p.y+1.5)+.05;C.vx=p.dx*16;C.vz=p.dz*16;C.sp=16;C.sink=0;v.NA.forEach(o=>{o.e=null});let drin=0,n=0;for(;n<900;n++){v.step1(1/60);if(v.TUN.an)drin=1;if(drin&&!v.TUN.an)break;if(v.TUN.an&&n%3==0)await s(30)}
const q=p.nach,x0=C.x,z0=C.z,y0=C.y,sp=C.sp;for(let k=0;k<60;k++)v.step1(1/60);const h=v.NETZ.nah(C.x,C.z,1);return{name:p.name||'(ohne Namen)',drin,raus:+Math.hypot(x0-q.x,z0-q.z).toFixed(1),hoehe:+(y0-q.y).toFixed(2),tempo:+(sp*3.6).toFixed(0),gefahren:+Math.hypot(C.x-x0,C.z-z0).toFixed(1),strasse:h&&+h.d.toFixed(1),y1:+(C.y-q.y).toFixed(2)}}"""
async def main():
  rot=0
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME,args=ARGS); g=await b.new_page(viewport={'width':160,'height':90}); F=[]; g.on('pageerror',lambda e:F.append(str(e)[:200])); g.set_default_timeout(0); await g.add_init_script('window.__manual=1'); await g.goto(f'http://127.0.0.1:{P}/?q=0'); await g.wait_for_function('window.__ready')
    for i in range(await g.evaluate('__v3.TUN.P.length')):
      r=await g.evaluate(JS,i)
      if not r: continue
      gut=r['drin'] and r['raus']<9 and abs(r['hoehe'])<1 and r['gefahren']>7 and (r['strasse'] or 99)<6; rot|=not gut; print('ok  ' if gut else 'ROT ',i,json.dumps(r,ensure_ascii=False),flush=True)
    print('Fehler',F); await b.close()
  return 1 if rot or F else 0
sys.exit(asyncio.run(main()))
