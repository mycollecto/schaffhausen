"""Startbilder titel/start_*.webp (Goldene Stunde) und titel/tag_*.webp (Tag), je quer und hoch: echte Bilder aus dem Spiel (leichte Stufe), damit das Überblenden ins Live-Bild unsichtbar bleibt.
Die Titelkamera hat je Format einen festen senkrechten Blickwinkel. Darum müssen die Bilder so breit sein wie das breiteste Gerät ihres Formats (quer 2,2:1, hoch 3:4); schmalere schneiden nur die Seiten ab.
flock /tmp/browser.lock python3 tools/titel/start.py   (PORT = Server dieser Arbeitskopie, vorher bauen)"""
import asyncio,cv2,os
from playwright.async_api import async_playwright
GRENZE=98000
def speichern(n,a):
  for q in range(84,40,-3):
    cv2.imwrite(f'titel/{n}.webp',a,[cv2.IMWRITE_WEBP_QUALITY,q]); g=os.path.getsize(f'titel/{n}.webp')
    if g<=GRENZE: break
  print(n,a.shape,'Güte',q,g)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-webgpu','--enable-features=Vulkan','--use-vulkan=swiftshader','--use-webgpu-adapter=swiftshader','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for f,w,h in(('quer',1760,800),('hoch',1050,1400)):
      for z,s in(('start',''),('tag','&tag')):
        pg=await b.new_page(viewport={'width':w,'height':h}); pg.set_default_timeout(0); await pg.add_init_script('window.__manual=1;window.__t=100'); await pg.goto('http://127.0.0.1:'+os.environ.get('PORT','8766')+'/?q=0'+s); await pg.wait_for_function('window.__ready')
        await pg.evaluate("""async()=>{const v=__v3;for(let i=0;i<70;i++){v.lade(.4);await new Promise(r=>setTimeout(r,60))}for(const e of document.querySelectorAll('#title,#hint,#place'))e.style.display='none';const d=v.renderer.backend.device;for(let i=0;i<26;i++){__t+=.0166;v.step1(.0166);v.schatten();v.sichtTick();v.pipe.render();await d.queue.onSubmittedWorkDone()}}""")
        await pg.screenshot(path=f'/tmp/{z}_{f}.png'); speichern(f'{z}_{f}',cv2.imread(f'/tmp/{z}_{f}.png')); await pg.close()
    await b.close()
asyncio.run(main())
