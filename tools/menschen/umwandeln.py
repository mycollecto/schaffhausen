import asyncio,json,base64
from playwright.async_api import async_playwright
L=[f'Female_Adult_{i}' for i in('01','05','07','09','11','15')]+[f'Male_Adult_{i}' for i in('03','05','06','12','13','20')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page(); pg.set_default_timeout(0); pg.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    await pg.goto('http://127.0.0.1:8770/i.html'); await pg.wait_for_function('window.ok'); src=open('c.js').read().replace('__T0__','2600').replace('__T1__','650')
    for i in range(0,len(L),3):
      r,o=json.loads(await pg.evaluate(src.replace('__NAMES__',json.dumps(L[i:i+3])))); print('\n'.join(r),flush=True)
      for n,(a,c) in o.items(): open(f'out/{n}.bin','wb').write(base64.b64decode(a)); open(f'out/{n}.webp','wb').write(base64.b64decode(c))
      await pg.evaluate('window.OUT=null')
    await b.close()
asyncio.run(main())
