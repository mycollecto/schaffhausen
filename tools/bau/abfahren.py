"""Fährt das Strassennetz ohne Zeichnen ab und sucht Mängel, schwerste zuerst.
python3 tools/bau/abfahren.py [--nur=Gebiet,…] [--ohne-fahrt] [--ohne-bilder]     (PORT wie bei tor.py; mit flock /tmp/browser.lock starten)
1. Abtasten: jede Strasse der Gebiete, beide Fahrspuren, jeder Meter, mit den Höhen- und Stossregeln des Spiels (groundAt, SG aus main.js).
2. Fahren: der Autopilot fährt die Hauptstrecken mit der echten Physik (step1), ohne Verkehr.
Ausgabe: bild/abfahren.json und Liste; bild/abfahren_bilder.json ist der Auftrag für bild.sh (die 10 schwersten aus Fahrersicht), die Bilder bild/0.png … entstehen gleich danach."""
import asyncio,sys,os,json,time,math,subprocess
from playwright.async_api import async_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from gemein import ARGS,CHROME,INIT
PORT=os.environ.get('PORT','8766'); NUR=next((a[6:].split(',') for a in sys.argv if a.startswith('--nur=')),None)
GEBIET=[('Schifflände und Munot',745,0,480),('Altstadt',330,-25,520),('Feuerthalen',1010,300,560),('Rheinuferstrasse',60,330,520),('Flurlingen',-290,400,560),('Charlottenfels',-705,900,560),('Neuhausen',-965,1500,560),('Rheinfall',-1420,1870,480),('Rheinau',-1931,6264,700),('Marthalen',1688,7354,600),('Flaach',-1508,13348,600),('Rüdlingen',-4497,13011,600),('Schleitheim',-11156,-5716,700),('Thayngen',5693,-5848,700)]
FAHRT=[('Rheinbrücke → Schifflände → Rheinfall',[[747,165],[733,40],[-1420,1870]]),('Altstadtring',[[733,40],[420,225],[60,60],[200,-200],[480,-260],[733,40]]),('Munot',[[733,40],[895,-293],[640,-200],[733,40]]),('Neuhausen',[[-705,690],[-965,1570],[-1335,1490]]),('Feuerthalen',[[747,165],[1010,300],[1300,500],[747,165]]),('Weg nach Rüdlingen',[[-1190,2300],[1688,7354],[-1508,13348],[-4400,12800]])]
VOR="""()=>{const v=__v3;v.IN.on=false;v.ARR.done=true;v.AI.forEach(a=>a.g.visible=false);v.NA.forEach(a=>a.g.visible=false);v.AI.length=v.NA.length=v.NP.length=v.people.length=0;v.setAuto(false);
let SG=null;const f=Map.prototype.set;Map.prototype.set=function(k,w){if(Array.isArray(w))SG=this;return f.call(this,k,w)};v.insSG([[90000,90000,90001,90001]]);Map.prototype.set=f;window.__SG=SG;window.__M=[];window.__zahl={kanten:0,meter:0,punkte:0,ungeladen:0};window.__weg=new Set();return SG.size}"""
DATEN="""async()=>{const q=async u=>(await fetch(u)).json(),G=window.__PG=new Map(),D=window.__DG=new Map(),t=(m,x,z,o)=>{const k=Math.floor(x/20)+'_'+Math.floor(z/20);(m.get(k)||m.set(k,[]).get(k)).push(o)};for(const[x,z,a]of await q('data/parkplatz.json'))t(G,x/10,z/10,[x/10,z/10,a/100]);for(const[k,x,z]of await q('data/dinge.json'))t(D,x/10,z/10,[x/10,z/10,k])}"""
# Abtasten eines Gebiets. y läuft wie im Spiel mit: groundAt(x,z,y+.4). Knoten ohne Brücke darüber haben eine eindeutige Höhe, die übrigen erben sie vom Nachbarn.
TASTE="""([name,X,Z,R])=>{const v=__v3,N=v.NETZ,P=N.P,SG=__SG,lo=w=>Math.min(2.4,w/4),kan=N.kanten.filter(e=>N.teil[e.a]===N.best&&e.ty!==2&&e.w>=3&&e.l>.5&&Math.hypot((P[e.a][0]+P[e.b][0])/2-X,(P[e.a][1]+P[e.b][1])/2-Z)<R),deck=(x,z,y)=>{const g=v.groundAt(x,z,y);return g>v.hAt(x,z)+.11};
const T=new Map();for(const o of v.scene.children){const k=o.userData.k;if(!k||k==='shr'||!o.isInstancedMesh)continue;const a=o.instanceMatrix.array;for(let i=0;i<o.count;i++){const x=a[i*16+12],z=a[i*16+14];if(Math.hypot(x-X,z-Z)>R+60)continue;const q=Math.floor(x/20)+'_'+Math.floor(z/20);(T.get(q)||T.set(q,[]).get(q)).push([x,z,a[i*16+13],k])}}
const um=(m,x,z)=>{const L=[],a=Math.floor(x/20),b=Math.floor(z/20);for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){const l=m.get((a+i)+'_'+(b+j));if(l)L.push(...l)}return L};
const wand=(x,z,y,r)=>{let b=null,bd=r;const cx=Math.floor(x/16),cz=Math.floor(z/16);for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(const q of SG.get((cx+i)*4096+cz+j)||[]){if(q.length>4&&Math.abs(q[4]-y)>2)continue;if(q.length===4&&y>v.hAt(x,z)+3)continue;const dx=q[2]-q[0],dz=q[3]-q[1],u=Math.max(0,Math.min(1,((x-q[0])*dx+(z-q[1])*dz)/(dx*dx+dz*dz||1))),d=Math.hypot(x-q[0]-dx*u,z-q[1]-dz*u);if(d<bd){bd=d;b=q}}return b&&[bd,b]};
const Y=new Map(),A=new Map();for(const e of kan)for(const[i,j]of[[e.a,e.b],[e.b,e.a]])(A.get(i)||A.set(i,[]).get(i)).push([j,e]);const S=[];for(const i of A.keys()){const[x,z]=P[i];if(v.fertig(x,z)&&!deck(x,z,1e4)){Y.set(i,v.groundAt(x,z,1e4));S.push(i)}}
const lauf=(i,j,e,y,f)=>{const a=P[i],b=P[j],n=Math.max(1,Math.ceil(e.l)),dx=(b[0]-a[0])/e.l,dz=(b[1]-a[1])/e.l;for(let k=0;k<=n;k++){const u=e.l*k/n,x=a[0]+dx*u,z=a[1]+dz*u,o=lo(e.w),lx=x-dz*o,lz=z+dx*o;const g=v.groundAt(x,z,y+.4);f?.(lx,lz,x,z,g,y,dx,dz,k,e.l/n);y=g}return y};
for(let k=0;k<S.length;k++)for(const[j,e]of A.get(S[k])){if(Y.has(j)||!v.fertig(...P[j]))continue;Y.set(j,lauf(S[k],j,e,Y.get(S[k])));S.push(j)}
const mel=(art,x,z,y,yaw,e,h,t)=>__M.push({art,x:+x.toFixed(1),z:+z.toFixed(1),y:+y.toFixed(2),yaw:+yaw.toFixed(2),str:e.n||'(ohne Namen)',w:e.w,ty:e.ty,fv:!!e.fv,mass:h,text:t,gebiet:name});
for(const e of kan){const id=e.a+'_'+e.b;if(__weg.has(id))continue;__weg.add(id);__zahl.kanten++;__zahl.meter+=e.l;for(const[i,j]of[[e.a,e.b],[e.b,e.a]]){if(!Y.has(i)){__zahl.ungeladen++;continue}let ly=null;lauf(i,j,e,Y.get(i),(x,z,mx,mz,g,yv,dx,dz,k,st)=>{__zahl.punkte++;if(!v.fertig(x,z)){__zahl.ungeladen++;ly=null;return}const yaw=Math.atan2(dx,dz),y=v.groundAt(x,z,(ly??g)+.4);
if(ly!==null){const d=y-ly;if(Math.abs(d)>.3){const br=deck(x,z,y+.4)||deck(x-dx*st,z-dz*st,ly+.4);mel(d<-1.5?'Absturz':'Höhensprung',x,z,y,yaw,e,+Math.abs(d).toFixed(2),(d>0?'+':'')+d.toFixed(2)+' m auf '+st.toFixed(1)+' m, '+(br?'Brückenplatte':'Gelände'))}}ly=y;
if(k===0||Math.abs(g-yv)>.3)0;const quer=Math.abs(g-y);if(quer>.8)mel('Quersprung',x,z,y,yaw,e,+quer.toFixed(2),'Spur '+quer.toFixed(2)+' m neben Strassenmitte in der Höhe');
if(v.inWater(x,z)&&!deck(x,z,y+.4))mel('Wasser',x,z,y,yaw,e,5,'Fahrspur im Wasser ohne Brücke');if(!(y>-60))mel('Loch',x,z,y,yaw,e,20,'kein Boden');
const w=wand(x,z,y,1);if(w){let frei=0;const m=Math.max(0,e.w/2-.9);for(let o=-m;o<=m+.01;o+=.3)if(!wand(mx-dz*o,mz+dx*o,y,1)){frei=1;break}mel(frei?'Wand auf Spur':'Strasse zu',x,z,y,yaw,e,+(1-w[0]).toFixed(2),(w[1].length>4?'Geländer/Bahn':'Hauskante')+' '+w[1].slice(0,4).map(q=>q.toFixed(1)).join(','))}
for(const p of um(__PG,x,z)){const d=Math.hypot(p[0]-x,p[1]-z);if(d<1.6)mel('Parkiertes Auto auf Spur',x,z,y,yaw,e,+(1.6-d).toFixed(2),'Auto bei '+p[0]+','+p[1])}
for(const p of um(__DG,x,z)){const d=Math.hypot(p[0]-x,p[1]-z);if(d<.9)mel('Ding auf Spur',x,z,y,yaw,e,+(.9-d).toFixed(2),['Eimer','Briefkasten','Bank','Haltestelle','Infotafel','Wegweiser'][p[2]]+' bei '+p[0]+','+p[1])}
for(const p of um(T,x,z)){const d=Math.hypot(p[0]-x,p[1]-z);if(d<1.1&&Math.abs(p[2]-y)<3)mel('Baum auf Spur',x,z,y,yaw,e,+(1.1-d).toFixed(2),'Stamm ('+p[3]+') bei '+p[0].toFixed(1)+','+p[1].toFixed(1))}})}}return[kan.length,Y.size,A.size]}"""
# Fahren: Zielführung zum nächsten Punkt, Mitfahrmodus; jede Unstimmigkeit zwischen gewollter und wirklicher Bewegung wird notiert
FAHRE="""async([name,W])=>{const v=__v3,C=v.C,warte=async()=>{for(let i=0;i<4000;i++){let ok=1;for(const[a,b]of[[0,0],[250,0],[-250,0],[0,250],[0,-250]])if(v.bek(C.x+a,C.z+b)&&!v.fertig(C.x+a,C.z+b))ok=0;if(ok)return;v.lade(.4);v.sichtTick();await new Promise(r=>setTimeout(r,25))}},L=[],mel=(art,h,t)=>{const q=v.NETZ.nah(C.x,C.z,2)?.e||{};L.push(1);__M.push({art,x:+C.x.toFixed(1),z:+C.z.toFixed(1),y:+C.y.toFixed(2),yaw:+C.yaw.toFixed(2),str:q.n||'(ohne Namen)',w:q.w,ty:q.ty,fv:!!q.fv,mass:+h.toFixed(2),text:t,gebiet:'Fahrt '+name})},E=[];
{const h=v.NETZ.nah(W[0][0],W[0][1],6,true);C.x=C.ox=h.x;C.z=C.oz=h.z;C.vx=C.vz=C.vy=C.sp=0;C.y=v.groundAt(h.x,h.z,v.hAt(h.x,h.z)+15);await warte()}
for(let k=1;k<W.length;k++){v.fuehre({n:'P'+k,x:W[k][0],z:W[k][1]});if(!v.NV.l){E.push([k,'kein Weg']);continue}{const p=v.NV.l.glatt(1);C.yaw=Math.atan2(p[2],p[3])}const len=v.NV.l.L;v.setAuto(true);let t=0,still=0,m0=0,weg=0,max=len/3+120;while(v.NV.l&&t<max){if(m0++%30===0)await warte();const x=C.x,y=C.y,z=C.z,sp=C.sp;__t+=.05;v.step1(.05);t+=.05;const dx=C.x-x,dz=C.z-z,l=Math.hypot(dx,dz),soll=Math.hypot(C.vx,C.vz)*.05;weg+=Math.min(l,3);
if(l>3)mel('Versetzt',l,'Autopilot wurde '+l.toFixed(1)+' m versetzt (steckte fest)');else if(Math.abs(l-soll)>.12&&sp>2)mel('Anprall',Math.abs(l-soll)*10,'bei '+(sp*3.6).toFixed(0)+' km/h, danach '+(C.sp*3.6).toFixed(0));if(l<3&&Math.abs(C.y-y)>Math.max(.25,l*.35))mel('Höhensprung in Fahrt',Math.abs(C.y-y),(C.y-y).toFixed(2)+' m in einem Schritt');if(C.sink){mel('Wasser',9,'Auto versinkt');v.FEST.t=0;for(let i=0;i<120&&C.sink;i++){__t+=.05;v.step1(.05)}}
still=Math.abs(C.sp)<.4?still+.05:0;if(still>2){mel('Steckt fest',10,'steht seit 2 s, noch '+(v.NV.l?(v.NV.l.L-v.NV.s).toFixed(0):0)+' m');still=-4}}
E.push([k,v.NV.l?'nicht angekommen':'angekommen',Math.round(len)+' m',Math.round(t)+' s']);v.setAuto(false)}return E}"""
GEW={'Loch':100,'Wasser':95,'Absturz':90,'Steckt fest':88,'Strasse zu':80,'Versetzt':75,'Höhensprung':55,'Quersprung':45,'Höhensprung in Fahrt':50,'Wand auf Spur':50,'Anprall':45,'Parkiertes Auto auf Spur':35,'Baum auf Spur':38,'Ding auf Spur':15}
def ordne(M):
  """Fundpunkte derselben Art im Umkreis von 14 m zu einem Mangel zusammenfassen und gewichten"""
  G=[]
  for m in sorted(M,key=lambda m:-m['mass']):
    for g in G:
      if g['art']==m['art'] and math.hypot(g['x']-m['x'],g['z']-m['z'])<14 and abs(g['y']-m['y'])<6: g['punkte']+=1; g['strassen'].add(m['str']); break
    else: G.append({**m,'punkte':1,'strassen':{m['str']}})
  for g in G:
    w=GEW[g['art']]+min(20,g['mass']*8)+min(10,g['punkte']/2); w*=.55 if g['fv'] else 1; w*=.75 if g['ty']==1 else 1; w*=1.15 if (g['w'] or 0)>=6 else 1; g['schwere']=round(w,1); g['strassen']=sorted(g['strassen'])
  return sorted(G,key=lambda g:-g['schwere'])
async def main():
  t0=time.time(); J={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME,args=ARGS); pg=await (await b.new_context(viewport={'width':640,'height':360},service_workers='block')).new_page(); pg.set_default_timeout(0); E=[]; pg.on('pageerror',lambda e:E.append(str(e)[:300]))
    await pg.add_init_script(INIT); await pg.goto(f'http://127.0.0.1:{PORT}/?q=0'); await pg.wait_for_function('window.__ready'); print('bereit',round(time.time()-t0),'s, Stosskanten-Felder',await pg.evaluate(VOR),flush=True); await pg.evaluate(DATEN)
    r=await pg.evaluate('__ruhe(745,29)'); print('Hintergrund',r,flush=True)
    for g in GEBIET:
      if NUR and not any(n.lower() in g[0].lower() for n in NUR): continue
      t=time.time(); r=await pg.evaluate('([x,z])=>__ruhe(x,z)',[g[1],g[2]]); t1=time.time(); k=await pg.evaluate(TASTE,list(g)); print(f'{g[0]}: {k[0]} Strassenstücke, Höhe bekannt an {k[1]} von {k[2]} Knoten, laden {t1-t:.0f} s{"" if r["ok"] else " NICHT FERTIG"}, tasten {time.time()-t1:.1f} s',flush=True)
    J['abdeckung']=await pg.evaluate('__zahl')
    if '--ohne-fahrt' not in sys.argv:
      J['fahrten']={}
      for n,w in FAHRT:
        if NUR and not any(q.lower() in n.lower() for q in NUR): continue
        t=time.time(); J['fahrten'][n]=await pg.evaluate(FAHRE,[n,w]); print(n,J['fahrten'][n],round(time.time()-t),'s',flush=True)
    M=await pg.evaluate('__M'); await b.close()
  G=ordne(M); J.update(zeit=time.strftime('%F %T'),dauer_s=round(time.time()-t0),fehler=E,funde=len(M),maengel=G); os.makedirs('bild',exist_ok=True); json.dump(J,open('bild/abfahren.json','w'),ensure_ascii=False,indent=1)
  json.dump(bilder(G[:10]),open('bild/abfahren_bilder.json','w'))
  art={}; [art.__setitem__(g['art'],art.get(g['art'],0)+1) for g in G]; print(f"{J['abdeckung']} in {J['dauer_s']} s; {len(M)} Fundpunkte, {len(G)} Mängel: {art}"); print('\n'.join(E[:5]))
  for i,g in enumerate(G[:40]): print(f"{i:2} {g['schwere']:5} {g['art']:24} [{g['x']}, {g['z']}] y {g['y']} yaw {g['yaw']} {g['str']} (Breite {g['w']}{', Fahrverbot' if g['fv'] else ''}) {g['text']} · {g['punkte']}x · {g['gebiet']}")
def bilder(G,ab=9):
  """Auftrag für bild.sh: 9 m vor dem Mangel stehen und hinschauen"""
  return [{'auto':[round(g['x']-math.sin(g['yaw'])*ab,1),round(g['z']-math.cos(g['yaw'])*ab,1),g['yaw'],g['y']+1],'lade':25,'n':4,'b':8,'zeit':'Tag'} for g in G]
if __name__=='__main__':
  asyncio.run(main())
  if '--ohne-bilder' not in sys.argv: subprocess.run(['python3','-u','tools/bau/bild.py',open('bild/abfahren_bilder.json').read(),'1000','560','0'])      # gleich unter derselben Sperre
