"""Prüftor: misst die leichte Stufe gegen die Budgets aus docs/SYSTEM.md. Rückgabe 0 = darf ins Produkt.
python3 tools/bau/tor.py [Port] [--liste] [--ursache]     (Server muss auf den Projektordner zeigen, spiel.js und start.pak gebaut)
Wiederholbar: fester Zufall, zuerst alles fertig geladen, dann je Ort 3 Verkehrslagen zu je 4 Bildern (zwei volle Schattenwechsel, bei Schön/Film einer).
--liste    grösste Verursacher je Ort (steht immer auch in bild/tor.json)      --ursache  zeigt an der Schifflände, was die alte Messung schwanken liess"""
import asyncio,sys,os,gzip,json,time
from playwright.async_api import async_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from gemein import ARGS,CHROME,INIT; from herkunft import Herkunft
A=[a for a in sys.argv[1:] if not a.startswith('--')]; PORT=A[0] if A else os.environ.get('PORT','8766'); LISTE='--liste' in sys.argv; URS='--ursache' in sys.argv
HOOK="""(()=>{const S=window.__S={p:0,z:0},R=window.__R=[],D=GPUDevice.prototype;window.__wer=null;window.__W=null;for(const k of['createRenderPipeline','createRenderPipelineAsync']){const f=D[k];D[k]=function(d){S.p++;return f.call(this,d)}}const g=D.createShaderModule;D.createShaderModule=function(d){S.z+=d.code.length;return g.call(this,d)};const b=GPUCommandEncoder.prototype.beginRenderPass;GPUCommandEncoder.prototype.beginRenderPass=function(d){R.push([0,0]);return b.call(this,d)};const P=GPURenderPassEncoder.prototype;for(const k of['draw','drawIndexed']){const f=P[k];P[k]=function(n,i=1,...a){const r=R[R.length-1];if(r){r[0]++;r[1]+=n*i/3}if(__W&&__wer){const e=__W.get(__wer.k)||__W.set(__wer.k,{...__wer,a:0,t:0}).get(__wer.k);e.a++;e.t+=n*i/3}return f.call(this,n,i,...a)}}
// wer zeichnet: Teil und Material, getrennt nach Bild und Schatten
window.__zaehler=()=>{const v=__v3,F=['s','d','v','eng','t','da','n','yy','yaw','y'],Z=[...v.AI,...v.people,...v.velos],A=Z.map(o=>F.map(k=>o[k]));window.__anfang=()=>Z.forEach((o,i)=>F.forEach((k,j)=>{o[k]=A[i][j]}));const B=__v3.renderer.backend,f=B.draw;B.draw=function(ro,info){const o=ro.object;let w=o;while(w.parent&&!w.parent.isScene)w=w.parent;const m=o.material&&!Array.isArray(o.material)?o.material:ro.material,s=ro.camera===__v3.sun.shadow.camera||ro.camera?.isOrthographicCamera&&!o.isQuadMesh&&!!o.castShadow,n=o.name||w.name||'';window.__wer={k:o.uuid+(s?'s':'b'),s:s?1:0,mat:(m?.name||m?.type||'?').replace('NodeMaterial',''),mu:m?.uuid,n,art:o.userData?.k||'',her:w.__her||'',quad:!!o.isQuadMesh};const r=f.call(this,ro,info);window.__wer=null;return r}}})()"""
ORTE=(('Brücke','v.C.x=747;v.C.z=165;v.C.yaw=-2.356;v.C.y=v.groundAt(747,165,15);v.C.s=v.S0'),('Schifflände','v.goto(v.S0)'),('Altstadt','v.C.x=330;v.C.z=-25;v.C.yaw=-1.57;v.C.y=v.groundAt(330,-25,25)'))
# Ein Ort: Verkehr auf Anfang, Kamera weit weg und zurück (sonst wirkt der vorige Ort über die Sichtprüfung nach), Wagen festhalten, Zufall und Uhr stellen, Verkehr einspielen (ohne Zeichnen), Sicht einschwingen, dann messen
MESSE="""async([j,saat,lagen])=>{const v=__v3,stell=new Function('v',j),d=v.renderer.backend.device,fest=()=>{stell(v);v.C.ox=v.C.x;v.C.oz=v.C.z;v.C.vx=v.C.vz=v.C.vy=v.C.sp=v.C.st=0},ruhig=()=>{for(let i=0;i<60;i++)v.sichtTick()},bild=async()=>{__t+=.03;v.step1(.03);fest();v.schatten();for(let i=0;i<3;i++)v.sichtTick();__R.length=0;v.pipe.render();await d.queue.onSubmittedWorkDone();return[__R.length,__R.reduce((a,x)=>a+x[0],0),__R.reduce((a,x)=>a+x[1],0)]};
__saat(saat);__t=100;__anfang();for(const o of[...v.NA,...v.NP]){o.e=null;o.eng=o.warte=0}const cp=v.camera.position;cp.set(3000,400,3000);v.sichtTick();fest();for(let i=0;i<9;i++){v.step1(.4);fest()}__anfang();__saat(saat);const B=[];__W=new Map();for(let l=0;l<lagen;l++){for(let i=0;i<60;i++){__t+=.05;v.step1(.05);fest()}for(let i=0;i<14;i++)v.schatten();ruhig();const W=__W;__W=null;await bild();await bild();__W=W;for(let i=0;i<4;i++)B.push(await bild())}const W=[...__W.values()];__W=null;return{B,W}}"""
ALT="""async([j,warte])=>{const v=__v3,s=new Function('v',j);v.IN.on=false;s(v);for(let i=0;i<warte;i++){v.lade(.4);v.sichtTick();await new Promise(r=>setTimeout(r,40))}s(v);v.C.vx=v.C.vz=0;const d=v.renderer.backend.device,f=async n=>{for(let i=0;i<n;i++){__t+=.03;v.step1(.03);v.schatten();v.sichtTick();v.pipe.render();await d.queue.onSubmittedWorkDone()}};await f(3);__R.length=0;await f(4);return[__R.reduce((a,x)=>a+x[0],0)/4,v.scene.children.length]}"""
mit=lambda l:sum(l)/len(l)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME,args=ARGS)
    c=await b.new_context(viewport={'width':480,'height':240},service_workers='block'); pg=await c.new_page(); pg.set_default_timeout(0); E=[]; N=[0]; fertig=[0]
    pg.on('pageerror',lambda e:E.append(str(e)[:200])); pg.on('response',lambda r:E.append(f'{r.status} {r.url[-60:]}') if r.status>=400 else None); pg.on('request',lambda r:N.__setitem__(0,N[0]+1) if not fertig[0] and r.url.startswith('http') else None)
    pg.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' else None)
    await pg.add_init_script(INIT+HOOK); await pg.goto(f'http://127.0.0.1:{PORT}/?q=0&ohneb'); await pg.wait_for_function('window.__ready'); fertig[0]=1; t0=time.time(); U=[]
    if URS: U.append(('alte Messung, 0,8 s geladen',await pg.evaluate(ALT,[ORTE[1][1],20]))); U.append(('alte Messung, weitere 2,4 s',await pg.evaluate(ALT,[ORTE[1][1],60])))
    L=[await pg.evaluate('([x,z])=>__ruhe(x,z)',o) for o in ([745,29],[330,-25],[745,29])]; await pg.evaluate('__zaehler()'); print(f"geladen nach {time.time()-t0:.0f} s, {L[-1]['teile']} Teile",flush=True)
    if URS:
      U.append(('alte Messung, alles geladen',await pg.evaluate(ALT,[ORTE[1][1],3])))
      for s in (1,2,3,4): r=await pg.evaluate(MESSE,[ORTE[1][1],s,2]); U.append((f'neue Messung, Zufall {s}',[mit([x[1] for x in r['B']]),[x[1] for x in r['B']]]))
      U.append(('neue Messung, Zufall 1 nochmals',[mit([x[1] for x in (await pg.evaluate(MESSE,[ORTE[1][1],1,2]))['B']])]))
    M=[(n,await pg.evaluate(MESSE,[js,7,3])) for n,js in ORTE]
    s=await pg.evaluate('[__S.p,__S.z]'); await b.close()
  gr=(os.path.getsize('start.pak')+len(gzip.compress(open('spiel.js','rb').read(),9))+os.path.getsize('titel/start_quer.webp'))/1e6
  T=[('Startgrösse MB',round(gr,2),6.5),('Dateien vor Start',N[0],12),('Shader MB',round(s[1]/1e6,2),1.1),('Pipelines',s[0],80),('Fehler',len(E),0),('Nicht fertig geladen',sum(not l['ok'] for l in L),0)]
  H=Herkunft(os.getcwd()); J={'zeit':time.strftime('%F %T'),'herkunft':H.ok,'orte':{}}
  for n,r in M:
    B=r['B']; d,a,t=(mit([x[i] for x in B]) for i in range(3)); T+=[(n+' Durchgänge',round(d,1),5),(n+' Aufrufe',round(a),320),(n+' Dreiecke Mio.',round(t/1e6,2),1.5)]
    G={}
    for w in r['W']:
      k=('Nachbearbeitung' if w['quad'] else H.name(w['her']))+' · '+(w['art'] or w['n'] or w['mat'])+(' #'+w['mu'][:4] if w['mu'] and not w['quad'] else ''); g=G.setdefault(k,[0,0,0,0,set()]); g[w['s']]+=w['a']/len(B); g[2+w['s']]+=w['t']/len(B); g[4].add(w['k'][:-1])
    O=sorted(([k,round(g[0]+g[1],1),round(g[1],1),round(g[2]+g[3]),round(g[3]),len(g[4])] for k,g in G.items()),key=lambda x:-x[1])
    J['orte'][n]={'aufrufe':a,'dreiecke':t,'je_bild':B,'schatten_aufrufe':sum(o[2] for o in O),'schatten_dreiecke':sum(o[4] for o in O),'verursacher':O}
  ok=True
  for n,w,g in T: gut=w<=g; ok&=gut; print('ok  ' if gut else 'ROT ',n,w,'von',g)
  for e in E[:8]: print('   ',e)
  for l in L:
    if not l['ok']: print('   ',l)
  for n,j in J['orte'].items():
    print(f"{n}: Aufrufe je Bild {[x[1] for x in j['je_bild']]}, davon Schatten im Mittel {j['schatten_aufrufe']:.0f}")
    if LISTE or j['aufrufe']>320 or j['dreiecke']>1.5e6:
      print('   Aufrufe (Schatten)  Dreiecke (Schatten)  Teile  Wer')
      for o in list({x[0]:x for x in j['verursacher'][:12]+sorted(j['verursacher'],key=lambda x:-x[3])[:6]}.values()): print(f'   {o[1]:7} ({o[2]:5})  {o[3]:9} ({o[4]:8})  {o[5]:4}  {o[0]}')
  for n,w in U: print('URSACHE',n,w)
  if not H.ok: print('Hinweis: Herkunft unbekannt,',getattr(H,'fehler','spiel.js passt nicht zu den Quellen (bauen.sh js)'))
  os.makedirs('bild',exist_ok=True); J['werte']=T; json.dump(J,open('bild/tor.json','w'),ensure_ascii=False,indent=1)
  print('TOR OFFEN' if ok else 'TOR ZU'); sys.exit(0 if ok else 1)
asyncio.run(main())
