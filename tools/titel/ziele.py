"""Bilder der Zielkarten titel/ziel/*.webp: echte Ansichten aus dem Spiel (Stufe Mittel, Goldene Stunde), 360x240.
flock /tmp/browser.lock python3 tools/titel/ziele.py [name ...]   (vorher bauen; dauert ohne Grafikkarte einige Minuten)"""
import asyncio,cv2,os,sys
from playwright.async_api import async_playwright
# Name: Kamera x, y, z, Blickpunkt x, y, z, Blickwinkel (y über Boden am Kamerapunkt)
B={
 'munot':(740,14,196,672,50,-85,22),
 'rheinfall':(-1556,5,1870,-1168,12,2145,44),
 'schwabentor':(322,2.2,-375,333,10,-415,50),
 'ritter':(285,2.2,-43,301,9,-35.5,50),
 'fronwagplatz':(186,2.2,-100,184,11,-48,52),
 'schifflaende':(745,4,95,800,14,30,60),
}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-webgpu','--enable-features=Vulkan','--use-vulkan=swiftshader','--use-webgpu-adapter=swiftshader','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await b.new_page(viewport={'width':720,'height':480}); pg.set_default_timeout(0); await pg.add_init_script('window.__manual=1;window.__t=400'); await pg.goto('http://127.0.0.1:'+os.environ.get('PORT','8766')+'/?q=1'); await pg.wait_for_function('window.__ready')
    await pg.add_style_tag(content='body>*:not(canvas){visibility:hidden!important}')
    for n in sys.argv[1:] or B:
      c=B[n]
      print(n,await pg.evaluate("""async c=>{const v=__v3,C=v.C;v.IN.on=false;document.body.className='';C.x=C.ox=c[0];C.z=C.oz=c[2];C.y=v.hAt(c[0],c[2])+.1;C.vx=C.vz=C.sp=0;v.nachladen(C.x,C.z,0,0,v.insSG);let i=0;const ab=performance.now();for(;performance.now()-ab<22e3;i++){v.lade?.(.4);await new Promise(r=>setTimeout(r,250));}
        const g=v.hAt(c[0],c[2]);window.__cam=[[c[0],c[1]+g,c[2]],[c[3],c[4]+g,c[5]],c[6]];C.x=C.ox=c[0]-(c[3]-c[0])*.6;C.z=C.oz=c[2]-(c[5]-c[2])*.6;
        const d=v.renderer.backend.device;for(let k=0;k<16;k++){__t+=.0166;v.step1(.0166);v.schatten();for(let q=0;q<8;q++)v.sichtTick();v.pipe.render();await d.queue.onSubmittedWorkDone()}return [i,String(v.wartet?.()),window.__cam[0][1]|0]+''}""",list(c)))
      await pg.screenshot(path=f'/tmp/z_{n}.png'); a=cv2.resize(cv2.imread(f'/tmp/z_{n}.png'),(360,240),interpolation=cv2.INTER_AREA); cv2.imwrite(f'titel/ziel/{n}.webp',a,[cv2.IMWRITE_WEBP_QUALITY,78])
    await b.close()
asyncio.run(main())
