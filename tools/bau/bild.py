import asyncio,sys,json,time,os
from playwright.async_api import async_playwright
N='/home/claude/v2/node_modules/three/'
async def main(shots,w,h,q,gl):
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-webgpu','--enable-features=Vulkan','--use-vulkan=swiftshader','--use-webgpu-adapter=swiftshader','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':w,'height':h}); L=[]; pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:900])); pg.on('console',lambda m:L.append(m.type+' '+m.text[:900]) if m.type in('error','warning') else None); pg.set_default_timeout(0)
    async def rt(r):
      u=r.request.url
      if 'three@0.188.0/' in u: await r.fulfill(path=N+u.split('three@0.188.0/')[1],content_type='application/javascript')
      elif '127.0.0.1' in u: await r.continue_()
      else: await r.abort()
    await pg.route('**/*',rt); await pg.add_init_script('window.__manual=1;window.__t=400'); t0=time.time(); await pg.goto(f'http://127.0.0.1:{os.environ.get("PORT","8766")}/?q={q}'+('&gl' if gl else ''))
    try: await pg.wait_for_function('window.__ready',timeout=240000)
    except Exception as e: print('NICHT BEREIT',await pg.evaluate("document.getElementById('lt')?.textContent"))
    else:
      print('bereit',round(time.time()-t0,1),'s')
      for i,s in enumerate(shots):
        if s!='intro' and s.get('klick'): await pg.evaluate("k=>document.getElementById(k).click()",s['klick']); await pg.evaluate("()=>{for(let q=0;q<60;q++){__t+=.03;__v3.step1(.03)}}")
        await pg.evaluate("""async (s)=>{const v=__v3;v.IN.on=s==='intro';v.IN.fly=0;document.getElementById('title').hidden=!v.IN.on;document.body.className=v.IN.on?'intro':'';document.getElementById('hint').classList.add('out');document.getElementById('place').hidden=true;window.__cam=null;if(s.auf||s.fuss){v.IN.on=false;if(s.fuss){if(v.TU.an)v.TU.ende();v.TU.aus();v.TU.stelle(s.fuss[0],s.fuss[1]);}else{v.TU.auf(s.auf);if(s.hier)v.TU.stelle(...s.hier);}if(s.yaw!=null)v.TU.dreh(s.yaw,s.p??-.06);for(let q=0;q<(s.lade||0);q++){v.step1(.4);await new Promise(r=>setTimeout(r,150));}if(s.fuss)v.TU.stelle(s.fuss[0],s.fuss[1]);if(s.vor){dispatchEvent(new KeyboardEvent('keydown',{code:'KeyW'}));for(let i=0;i<s.vor*20;i++){__t+=.05;v.step1(.05)}dispatchEvent(new KeyboardEvent('keyup',{code:'KeyW'}));}if(s.rohr)document.getElementById('rohr').click();}else if(s!=='intro'){if(!s.auto&&s.js){return;}if(s.auto){v.TU.an&&v.TU.ende();const C=v.C;C.x=C.ox=s.auto[0];C.z=C.oz=s.auto[1];C.yaw=s.auto[2];C.vx=C.vz=C.sp=0;for(let q=0;q<(s.lade||0);q++){v.lade(.4);await new Promise(r=>setTimeout(r,250));}C.y=v.groundAt(C.x,C.z,s.auto[3]??30);}if(s.s!=null)v.goto(s.s<0?v.S0-1-s.s:s.s);v.setAuto(!!s.a);if(s.cam)window.__cam=[[s.cam[0][0],s.cam[0][3]?s.cam[0][1]:v.hAt(s.cam[0][0],s.cam[0][2])+s.cam[0][1],s.cam[0][2]],s.cam[1],s.cam[2]];}if(s.nacht!=null){v.zeit(s.nacht?'Nacht':'Abend');}if(s.zeit)v.zeit(s.zeit);if(s.regen!=null)v.wetter(s.regen?"regen":"trocken");for(let i=0;i<(s.tick||0);i++){__t+=.2;v.step1(.5);}v.uFrisch.value=1;for(let i=0;i<(s.n||20);i++){__t+=.03;v.step1(.03);}}""",s)
        if s!='intro' and s.get('js'): print('js',await pg.evaluate(s['js']))
        for _ in range((12 if s=='intro' else s.get("b",12))): await pg.evaluate("(async()=>{if((window.__b=(window.__b||0)+1)%99<3)__v3.uFrisch.value=1;__v3.step1(.016);__v3.schatten();for(let q=0;q<12;q++)__v3.sichtTick?.();__v3.pipe.render();await __v3.renderer.backend.device?.queue.onSubmittedWorkDone?.()})()")
        print(i,await pg.evaluate("JSON.stringify([__v3.TU.wo,__v3.camera.position.toArray().map(v=>+v.toFixed(1))])")); await pg.wait_for_timeout(300); await pg.screenshot(path=f'bild/{i}.png',timeout=200000)
        if i==0: print(await pg.evaluate("JSON.stringify([__v3.renderer.info.render,__v3.renderer.info.memory.geometries,__v3.W.nt])"))
    print('\n'.join(dict.fromkeys(L)) [:5000]); await b.close()
a=sys.argv; asyncio.run(main(json.loads(a[1]),int(a[2]),int(a[3]),int(a[4]),len(a)>5))
