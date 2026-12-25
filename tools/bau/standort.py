"""Sucht Dinge, die auf einer Fahrbahn stehen: Brückenpfeiler, Laternen, Bäume, Strassendinge, Blitzer.
flock /tmp/browser.lock python3 tools/bau/standort.py      Ende 0 = nichts gefunden. Anlass: Autobahnpfeiler auf der Strasse Richtung Neuhausen (24.12.2026)."""
import asyncio,sys,os,json
from playwright.async_api import async_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from gemein import ARGS,CHROME
P=os.environ.get('PORT','8766'); ORTE=[(747,165),(-300,450),(-965,1570),(330,-25),(-600,-900),(1300,500),(1200,-1900),(-12440,2915),(-11213,-5667),(5612,-5843),(-4346,12660),(-1648,-10664),(13593,-1427),(-1931,6264),(-1508,13348)]
JS="""async([orte])=>{const v=__v3,N=v.NETZ||null,F=[],seen=new Set();v.IN.on=false;const w=JSON.parse(await (await fetch('data/world.json')).text());
const pf=[];for(const b of w.bridges){if(!b.pf)continue;for(const[s,q,o]of b.pf){let r=s,i=1;const P=b.p;for(;i<P.length-1;i++){const l=Math.hypot(P[i][0]-P[i-1][0],P[i][2]-P[i-1][2]);if(r<l)break;r-=l}const a=P[i-1],c=P[i],l=Math.hypot(c[0]-a[0],c[2]-a[2]),dx=(c[0]-a[0])/l,dz=(c[2]-a[2])/l,x=a[0]+dx*r-dz*o,z=a[2]+dz*r+dx*o;if(a[1]+(c[1]-a[1])*r/l-v.hAt(x,z)<4)continue;for(const e of[-1,0,1])pf.push(['Pfeiler',x-dz*e*q/2,z+dx*e*q/2,b])}}
const dinge=(await (await fetch('data/dinge.json')).json()).map(d=>['Ding '+d[0],d[1]/10,d[2]/10]);for(const k of await (await fetch('data/kirchen.json')).json())for(const o of k[3])if(o[0]==='t')for(const s of[-1.6,0,1.6])dinge.push(['Kirchentreppe',o[1]+o[3]*s-o[4]*1.2,o[2]+o[4]*s+o[3]*1.2]);
for(const[x,z]of orte){const C=v.C;C.x=C.ox=x;C.z=C.oz=z;v.nachladen(x,z,0,0,v.insSG);const a=performance.now();while(performance.now()-a<14e3){v.lade?.(.4);await new Promise(r=>setTimeout(r,200))}}
const K=new Map(),net=v.NETZ;for(const e of net.kanten){if(e.ty===2||e.w<4)continue;const a=net.P[e.a],b=net.P[e.b],n=Math.ceil(e.l/20);for(let i=0;i<=n;i++){const x=a[0]+(b[0]-a[0])*i/n,z=a[1]+(b[1]-a[1])*i/n,k=Math.floor(x/30)+'_'+Math.floor(z/30);let l=K.get(k);if(!l)K.set(k,l=new Set());l.add(e)}}
const eigen=(b,X,Z,ex,ez)=>{for(let i=1;i<b.p.length;i++){const a=b.p[i-1],c=b.p[i],dx=c[0]-a[0],dz=c[2]-a[2],l=Math.hypot(dx,dz)||1,u=Math.max(0,Math.min(1,((X-a[0])*dx+(Z-a[2])*dz)/(l*l)));if(Math.hypot(X-a[0]-dx*u,Z-a[2]-dz*u)<3.5&&Math.abs(dx*ex+dz*ez)/(l*(Math.hypot(ex,ez)||1))>.94)return true}return false};
const auf=(x,z,b_)=>{for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(const e of K.get(Math.floor(x/30+i)+'_'+Math.floor(z/30+j))||[]){const a=net.P[e.a],b=net.P[e.b],dx=b[0]-a[0],dz=b[1]-a[1],u=Math.max(0,Math.min(1,((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz||1))),X=a[0]+dx*u,Z=a[1]+dz*u,d=Math.hypot(x-X,z-Z);if(d<e.w/2-.25&&!(b_&&w.bridges.some(b=>b.w>=5.9&&eigen(b,X,Z,dx,dz)))&&v.groundAt(X,Z,1e4)-v.hAt(X,Z)<1.5)return[+d.toFixed(1),e.w,e.n||'']}return null};
const L=[...pf,...dinge,...v.LAT.alle.map(l=>['Laterne',l.x,l.z]),...v.BL.P.map(b=>['Blitzer',b.px,b.pz])];for(const l of v.STAMM.values())for(let i=0;i<l.length;i+=3)L.push(['Baum',l[i],l[i+1]]);
const zahl={};for(const[n,x,z,b_]of L){const t=n.split(' ')[0];(zahl[t]??=[0,0])[0]++;if(v.hAt(x,z)<-19)continue;const r=auf(x,z,b_);if(r){zahl[t][1]++;F.push([n,Math.round(x*10)/10,Math.round(z*10)/10,...r])}}return{zahl,F}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME,args=ARGS); g=await b.new_page(viewport={'width':640,'height':360}); g.set_default_timeout(0); await g.add_init_script('window.__manual=1'); await g.goto(f'http://127.0.0.1:{P}/?q=0'); await g.wait_for_function('window.__ready')
    r=await g.evaluate(JS,[ORTE]); await b.close()
  for k,(n,f) in r['zahl'].items(): print(('ok  ' if not f else 'ROT '),k,'geprüft',n,'auf der Fahrbahn',f)
  for f in r['F'][:60]: print('  ',f)
  json.dump(r,open('bild/standort.json','w')); sys.exit(1 if r['F'] else 0)
asyncio.run(main())
