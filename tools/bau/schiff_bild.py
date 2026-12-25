"""Bilder und Messungen der Schifffahrt in einem Browserlauf: flock /tmp/browser.lock python3 tools/bau/schiff_bild.py '<JSON-Liste>' <Stufe> [breit hoch] [ordner]
Eintrag: {"s":Meter,"dir":1,"ort":0|1|2,"dreh":w,"neig":n} an Bord · {"rf":"runde|ueber|fels","s":Meter,...} Boot am Rheinfall · {"auto":[x,z,yaw]} Auto · {"cam":[[x,y,z],[x,y,z],fov]} freie Kamera (dazu "auto" zum Laden)
· {"js":"…"} vorher ausführen, Rückgabe wird gedruckt · "lade": Runden Nachladen (0.25 s) · "zeit":"Tag"|"Abend" · "ohne":1 kein Bild"""
import asyncio, sys, json, time, os
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gemein import ARGS, CHROME
S = json.loads(sys.argv[1]); Q = sys.argv[2] if len(sys.argv) > 2 else '0'; W, HH = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1000, 560); O = sys.argv[5] if len(sys.argv) > 5 else 'bild/schiff'
async def main():
  os.makedirs(O, exist_ok=True)
  async with async_playwright() as p:
    b = await p.chromium.launch(executable_path=CHROME, args=ARGS); g = await b.new_page(viewport={'width': W, 'height': HH}); L = []; g.set_default_timeout(0)
    g.on('pageerror', lambda e: L.append('ERR ' + str(e)[:600])); g.on('console', lambda m: L.append(m.type + ' ' + m.text[:500]) if m.type in ('error', 'warning') else None)
    await g.add_init_script('window.__manual=1;window.__t=400'); t0 = time.time(); await g.goto(f'http://127.0.0.1:{os.environ.get("PORT", "8766")}/?q={Q}'); await g.wait_for_function('window.__ready')
    print('bereit', round(time.time() - t0, 1), flush=True); print(await g.evaluate("(async()=>{const v=__v3;v.IN.on=false;v.IN.fly=0;document.getElementById('title').hidden=true;document.body.className='';document.getElementById('hint').classList.add('out');await v.fahrtLaden();return !!v.FA})()"), flush=True)
    for i, s in enumerate(S):
      r = await g.evaluate("""async s=>{const v=__v3,A=v.FA,schl=ms=>new Promise(r=>setTimeout(r,ms));window.__cam=null;if(s.zeit)v.zeit(s.zeit);let aus;const js=s.js?new Function('v','A','schl','return (async()=>{'+s.js+'})()'):null;if(js&&!s.nach)aus=await js(v,A,schl);
if(s.auto){if(A.an){A.F.was.aus();for(let q=0;q<60;q++){__t+=.05;v.step1(.05)}}v.TU.an&&v.TU.ende();const C=v.C;C.x=C.ox=s.auto[0];C.z=C.oz=s.auto[1];C.yaw=s.auto[2]||0;C.vx=C.vz=C.sp=0;C.y=v.groundAt(C.x,C.z,30)}
const stell=()=>{if(s.rf){const R=A.RF;R.hole();if(!A.an)R.einsteigen();R.los(s.rf==='fels'?R.da.gelb:R.da.blau,s.rf);const k=s.rf==='fels'?R.da.gelb:R.da.blau;return k}if(s.s!=null)A.setze(s.s,s.dir||1)};
if(s.s!=null&&!s.rf)stell();for(let q=0;q<(s.lade||0);q++){v.lade(.4);for(let k=0;k<4;k++)v.sichtTick();await schl(250);if(s.s!=null&&!s.rf)A.Z.s=s.s}
if(s.rf){if(!A.an){A.RF.einsteigen();for(let q=0;q<40;q++){__t+=.05;v.step1(.05)}}const k=s.rf==='fels'?A.RF.da.gelb:A.RF.da.blau;A.RF.los(k,s.rf);for(let q=0;q<50;q++){__t+=.05;v.step1(.05)}k.s=s.s||0;k.lage.yaw=Math.atan2(...k.l.kurs(k.s,4))}
if(s.ort!=null){while(A.F.ort!==s.ort)document.querySelector('#bord button:not([hidden])')&&[...document.querySelectorAll('#bord button')].find(b=>/deck|aussen|Bord/.test(b.textContent)).click()}if(s.dreh!=null)A.F.dreh=s.dreh;if(s.neig!=null)A.F.neig=s.neig;
if(s.cam)window.__cam=s.cam;for(let q=0;q<(s.n||16);q++){__t+=.03;v.step1(.03)}for(let q=0;q<12;q++)v.sichtTick();v.uFrisch.value=1;if(js&&s.nach)aus=await js(v,A,schl);return aus??null}""", s)
      if r is not None: print(i, 'js', json.dumps(r, ensure_ascii=False)[:3000], flush=True)
      if s.get('ohne'): continue
      for _ in range(s.get('b', 10)): await g.evaluate("(async()=>{const v=__v3;if((window.__b=(window.__b||0)+1)%99<3)v.uFrisch.value=1;__t+=.016;v.step1(.016);v.schatten();for(let q=0;q<8;q++)v.sichtTick();v.pipe.render();await v.renderer.backend.device?.queue.onSubmittedWorkDone?.()})()")
      print(i, await g.evaluate("JSON.stringify([__v3.FA.an,Math.round(__v3.FA.Z.s),__v3.FA.Z.phase,__v3.camera.position.toArray().map(v=>+v.toFixed(1)),__v3.renderer.info.render.drawCalls,__v3.renderer.info.render.triangles])"), round(time.time() - t0), flush=True)
      await g.wait_for_timeout(700); await g.screenshot(path=f'{O}/{i}.png')
    print('\n'.join(dict.fromkeys(L))[:4000]); await b.close()
asyncio.run(main())
