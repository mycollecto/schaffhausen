import asyncio,sys,json,time
from playwright.async_api import async_playwright
N='/home/claude/v2/node_modules/three/'
async def main(tag,shots,w,h,q,gl):
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-webgpu','--enable-features=Vulkan','--use-vulkan=swiftshader','--use-webgpu-adapter=swiftshader','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':w,'height':h}); L=[]; pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:900])); pg.on('console',lambda m:L.append(m.type+' '+m.text[:900]) if m.type in('error','warning') else None); pg.set_default_timeout(0)
    async def rt(r):
      u=r.request.url
      if 'three@0.188.0/' in u: await r.fulfill(path=N+u.split('three@0.188.0/')[1],content_type='application/javascript')
      elif '127.0.0.1' in u: await r.continue_()
      else: await r.abort()
    await pg.route('**/*',rt); await pg.add_init_script('window.__manual=1;window.__t=100'); t0=time.time(); await pg.goto(f'http://127.0.0.1:8766/?q={q}'+('&gl' if gl else ''))
    try: await pg.wait_for_function('window.__ready',timeout=240000)
    except Exception as e: print('NICHT BEREIT',await pg.evaluate("document.getElementById('lt')?.textContent"))
    else:
      print('bereit',round(time.time()-t0,1),'s')
      R="(async()=>{if((window.__b=(window.__b||0)+1)%99<3)__v3.uFrisch.value=1;__v3.IN.t=0;__v3.step1(.0001);__v3.schatten();for(let q=0;q<12;q++)__v3.sichtTick?.();__v3.pipe.render();await __v3.renderer.backend.device?.queue.onSubmittedWorkDone?.()})()"
      await pg.evaluate("for(const e of document.body.children)if(e.tagName!='CANVAS'&&e.tagName!='SCRIPT')e.style.display='none'")
      for q in range(24): await pg.evaluate("__v3.IN.t=0;__v3.lade(.4)"); await pg.wait_for_timeout(120)
      for z in ('Abend',):
        await pg.evaluate("async z=>{__v3.zeit(z);for(let i=0;i<14;i++){__v3.IN.t=0;__v3.step1(.5)}}",z)
        for _ in range(26): await pg.evaluate(R)
        await pg.screenshot(path=f'/home/claude/titel/{tag}_{z}.png',timeout=300000)
      d=await pg.evaluate("""async()=>{const T=await import('three/webgpu'),S=await import('three/tsl'),v=__v3,w=innerWidth,h=innerHeight,t=new T.RenderTarget(w,h,{type:T.FloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter}),r=v.renderer;const m=new T.MeshBasicNodeMaterial({side:T.DoubleSide});m.fog=false;m.outputNode=S.vec4(S.positionWorld,1);const bg=v.scene.background,bn=v.scene.backgroundNode,tm=r.toneMapping;v.scene.background=null;v.scene.backgroundNode=null;r.toneMapping=0;v.scene.overrideMaterial=m;const aus=[];v.scene.traverse(o=>{if(o.visible&&o.material&&(o.material.transparent||o.renderOrder<0)){aus.push(o);o.visible=false}});r.setRenderTarget(t);r.setClearColor(0,0);await r.renderAsync?.(v.scene,v.camera);const a=await r.readRenderTargetPixelsAsync(t,0,0,w,h);r.setRenderTarget(null);v.scene.overrideMaterial=null;let b='';const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength);const f=new Blob([u]);return await new Promise(k=>{const q=new FileReader();q.onload=()=>k([a.length,w,h,aus.length,v.camera.position.toArray(),q.result.split(',')[1]]);q.readAsDataURL(f)})}""")
      import base64; print(d[:5]); open(f'/home/claude/titel/{tag}.pos','wb').write(base64.b64decode(d[5]))
    print('\n'.join(dict.fromkeys(L)) [:5000]); await b.close()
a=sys.argv; asyncio.run(main(a[1],json.loads(a[2]),int(a[3]),int(a[4]),int(a[5]),len(a)>6))
