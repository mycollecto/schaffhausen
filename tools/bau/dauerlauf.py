"""Dauertest: fährt dieselbe Rundreise mehrmals und vergleicht den Speicher an jedem Ort mit der ersten vollen Runde. Wächst er weiter, läuft etwas voll (Handy: 3D-Grafik bricht ab).
flock /tmp/browser.lock python3 tools/bau/dauerlauf.py [Runden]      Ende 0 = stabil. Grenze: +12 % (Heap 30 %, er schwankt mit dem Aufräumen) von Runde 3 bis zur letzten (bei sieben Orten sind die Zwischenspeicher erst dann voll)."""
import asyncio,sys,os
from playwright.async_api import async_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from gemein import ARGS,CHROME
P=os.environ.get('PORT','8766'); R=int(sys.argv[1]) if len(sys.argv)>1 else 4
ORTE=[('Brücke',747,165),('Rheinfall',-1300,1900),('Stein',17230,3780),('Hallau',-13300,-1200),('Herblingen',1500,-3500),('Schleitheim',-11213,-5667),('Thayngen',5612,-5843)]
JS="""async([x,z])=>{const v=__v3,C=v.C;v.IN.on=false;C.x=C.ox=x;C.z=C.oz=z;C.y=v.hAt(x,z)+.1;C.vx=C.vz=C.sp=0;v.nachladen(x,z,0,0,v.insSG);const a=performance.now();
while(performance.now()-a<11e3){v.lade?.(.4);await new Promise(r=>setTimeout(r,120))}
for(let i=0;i<6;i++){v.step1(1/60);v.schatten();v.sichtTick();v.pipe.render();await v.renderer.backend.device.queue.onSubmittedWorkDone()}
const m=v.renderer.info.memory;let o=0;v.scene?.traverse(()=>o++);return{geo:m.geometries,tex:m.textures,gpu:Math.round((m.total||0)/1e6),obj:o}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME,args=ARGS); g=await b.new_page(viewport={'width':640,'height':360}); F=[]; g.on('pageerror',lambda e:F.append(str(e)[:160])); g.set_default_timeout(0); await g.add_init_script('window.__manual=1'); await g.goto(f'http://127.0.0.1:{P}/?q=0'); await g.wait_for_function('window.__ready'); c=await g.context.new_cdp_session(g); W={}
    for r in range(R):
      for n,x,z in ORTE:
        m=await g.evaluate(JS,[x,z]); await c.send('HeapProfiler.collectGarbage'); h=await c.send('Runtime.getHeapUsage'); m['heap']=round(h['usedSize']/1e6); m['puffer']=round((h.get('backingStorageSize') or 0)/1e6); W.setdefault(n,[]).append(m); print(r+1,n,m,flush=True)
    await b.close(); rot=0
    for n,l in W.items():
      if len(l)<3: continue
      for k in ('heap','puffer','gpu','geo','tex'):
        a,e=l[2 if len(l)>3 else 1][k],l[-1][k]
        if a and e>a*(1.3 if k=='heap' else 1.12) and e-a>3: rot+=1; print('ROT ',n,k,[q[k] for q in l])
    print('Fehler',F); print('STABIL' if not rot and not F else 'WÄCHST'); sys.exit(1 if rot or F else 0)
asyncio.run(main())
