"""Startpaket: alles, was vor dem ersten Bild gebraucht wird, in einer Datei und in der Reihenfolge des Bedarfs.
Aufbau: uint32 Länge des Verzeichnisses, Verzeichnis als JSON [[Pfad, Länge, gepackt 0/1], ...], dann die Dateien hintereinander.
Die Liste entsteht durch Mitschreiben eines echten Starts in der leichten Stufe."""
import asyncio,json,gzip,struct,sys,os,re
from playwright.async_api import async_playwright
import os; P_=os.environ.get('PORT','8766')
async def liste():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-webgpu','--enable-features=Vulkan','--use-vulkan=swiftshader','--use-webgpu-adapter=swiftshader','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    c=await b.new_context(viewport={'width':400,'height':260},service_workers='block'); pg=await c.new_page(); L=[]; fertig=[0]
    pg.on('request',lambda r:L.append(r.url) if not fertig[0] else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    await pg.add_init_script('window.__manual=1;window.__t=100;window.OHNEPAK=1'); await pg.goto(f'http://127.0.0.1:{P_}/?q=0'); await pg.wait_for_function('window.__ready',timeout=60000); fertig[0]=1; await b.close(); return L
RING=('2690_1284','2690_1282','2689_1284','2689_1282')
U=[u.split(P_+'/',1)[1].split('?')[0] for u in asyncio.run(liste()) if P_+'/' in u]; D=[]
for u in U:
    if u not in D and u.split('/')[0] in('data','tex','mdl','strecke.json','v2') and os.path.exists(u) and not any(r in u for r in RING): D.append(u)
# Reihenfolge nach Bedarf: zuerst was das Bauen braucht, Bilder erst danach (sie werden nebenher dekodiert), Fernsicht zuletzt
FOLGE=(r'data/(tank|world|roads_a|bahn_a|blitzer|limiten)|strecke',r'data/(hoehen_a|g_)',r'data/b_2690_1283',r'data/b_',r'data/water',r'data/.*\.json',r'mdl/',r'data/o_|tex/',r'')
D.sort(key=lambda u:next(i for i,m in enumerate(FOLGE) if re.match(m,u)))
V=[];K=[]
for u in D:
    r=open(u,'rb').read(); z=0
    if u.endswith(('.json','.bin','.glb')):
        g=gzip.compress(r,9)
        if len(g)<len(r)*.92: r=g; z=1
    V.append([u,len(r),z]); K.append(r)
h=json.dumps(V,separators=(',',':')).encode(); h+=b' '*(-len(h)%4); open('start.pak','wb').write(struct.pack('<I',len(h))+h+b''.join(K))
for v in sorted(V,key=lambda v:-v[1])[:16]: print(v)
print(len(V),'Dateien',round(os.path.getsize('start.pak')/1e6,2),'MB')
