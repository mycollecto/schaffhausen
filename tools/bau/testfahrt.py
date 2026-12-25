"""Automatische Testfahrt: startet echt, fährt im Mitfahrmodus und misst Startzeit, Rechenzeit je Bild und lange Blockaden (Ruckler) samt Verursacher.
python3 testfahrt.py <CPU-Drossel> <Handy 0/1> <Mbit/s> <Sekunden>"""
import asyncio,sys,collections
from playwright.async_api import async_playwright
import os; P_=os.environ.get('PORT','8766')
dr,ph,mb,sek=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-webgpu','--enable-features=Vulkan','--use-vulkan=swiftshader','--use-webgpu-adapter=swiftshader','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    c=await b.new_context(viewport={'width':96,'height':60},has_touch=bool(ph),is_mobile=bool(ph),service_workers='block'); pg=await c.new_page(); pg.set_default_timeout(0); E=[]; by=[0,0]; bei=[]
    pg.on('pageerror',lambda e:E.append('ERR '+str(e)[:400])); pg.on('console',lambda m:E.append(m.text[:300]) if m.type=='warning' and 'preload' not in m.text else None)
    async def f(rq):
      try: s=await rq.sizes(); by[0]+=s['responseBodySize']; by[1]+=1
      except Exception: pass
    pg.on('requestfinished',f)
    await pg.add_init_script("window.__L=[];new PerformanceObserver(l=>{for(const e of l.getEntries())__L.push([Math.round(e.startTime),Math.round(e.duration)])}).observe({entryTypes:['longtask']})")
    s=await c.new_cdp_session(pg); await s.send('Emulation.setCPUThrottlingRate',{'rate':dr}); await s.send('Network.enable'); await s.send('Network.emulateNetworkConditions',{'offline':False,'latency':40,'downloadThroughput':mb*125000,'uploadThroughput':1e6})
    await pg.goto(f'http://127.0.0.1:{P_}/',wait_until='commit'); await pg.wait_for_function('window.__ready'); r=await pg.evaluate("[__start,performance.getEntriesByName('first-contentful-paint')[0]?.startTime]"); n0=list(by); print(f'Start {r[0][0]/1000:.1f} s (davon Grafik {r[0][1]/1000:.1f} s), erstes Bild {(r[1] or 0)/1000:.1f} s, {by[0]/1e6:.1f} MB in {by[1]} Dateien')
    await s.send('Profiler.enable'); await s.send('Profiler.setSamplingInterval',{'interval':2000}); await s.send('Profiler.start'); t0=await pg.evaluate('performance.now()')
    await pg.evaluate("()=>{document.getElementById('go').click();__v3.renderer.setAnimationLoop(null);const v=__v3;window.__T=[];let n=0;const f=()=>{const a=performance.now();v.step1(.033);if(n%30===0)v.schatten();v.sichtTick();if(n++%2===0)v.pipe.render();__T.push(performance.now()-a);setTimeout(f,Math.max(4,33-(performance.now()-a)))};setTimeout(()=>{v.setAuto(true);f()},50)}")
    await asyncio.sleep(sek); P=(await s.send('Profiler.stop'))['profile']; L,T,w,pos=await pg.evaluate("[__L,__T.sort((a,b)=>a-b),__v3.wartet(),[__v3.C.x|0,__v3.C.z|0]]"); g=[x for x in L if x[0]>t0]
    print(f'Fahrt {sek} s bis {pos}: Rechenzeit je Bild Mitte {T[len(T)//2]:.1f} ms, 95% {T[int(len(T)*.95)]:.1f}, 99% {T[int(len(T)*.99)]:.1f}, schlimmstes {T[-1]:.0f} ms; Blockaden >50 ms: {len(g)}, >100 ms: {sum(x[1]>100 for x in g)}, längste {sorted((x[1] for x in g),reverse=True)[:8]}'); print('noch offen',w)
    n={x['id']:x for x in P['nodes']}; par={k:x['id'] for x in P['nodes'] for k in x.get('children',[])}; t=P['startTime']/1000; Z=[]; 
    # Blockaden nach echter Rechenzeit (ohne Warten auf die hier nur nachgebildete Grafikkarte), zurückgerechnet auf ungedrosselte CPU
    off=t0-P['startTime']/1000; B=[[a,a+d,0,collections.Counter()] for a,d in g]; C=collections.Counter(); WARTE={'(idle)','(program)','copyExternalImageToTexture','submit','writeBuffer','writeTexture','createRenderPipeline','createShaderModule','mapAsync','getCurrentTexture','createBindGroup','createBuffer','createTexture'}
    for i,d in zip(P['samples'],P['timeDeltas']):
      t+=d/1000; q=t+off
      for b0 in B:
        if b0[0]<=q<=b0[1]:
          if n[i]['callFrame']['functionName'] in WARTE: break
          b0[2]+=d/1000; k=i; S=set()
          while k:
            m=n[k]['callFrame']['functionName'] or 'anon'
            if m not in S: S.add(m); b0[3][m]+=d/1000; C[m]+=d/1000
            k=par.get(k)
          break
    B.sort(key=lambda b:-b[2]); print('Ruckler (echte Rechenzeit, ms ungedrosselt):',[round(b[2]/dr) for b in B[:12]],'über 25 ms:',sum(b[2]/dr>25 for b in B))
    for b1 in B[:5]: print('  ',round(b1[0]-t0),'ms nach Start:',round(b1[2]/dr),[(k,round(v/dr)) for k,v in b1[3].most_common(16) if k not in('(root)','f')])
    print('gesamt:',[(k,round(v/dr)) for k,v in C.most_common(22)]); print(E[:6]); await b.close()
asyncio.run(main())
