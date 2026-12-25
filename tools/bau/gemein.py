"""Gemeinsames für tor.py und abfahren.py: Browser, fester Zufall, Warten bis der Hintergrund wirklich fertig geladen ist."""
ARGS=['--enable-unsafe-webgpu','--enable-features=Vulkan','--use-vulkan=swiftshader','--use-webgpu-adapter=swiftshader','--ignore-gpu-blocklist','--use-angle=swiftshader','--enable-unsafe-swiftshader']
CHROME='/usr/bin/google-chrome'
# __saat(n) stellt den Zufall neu; __offen zählt laufende Ladevorgänge und Baupausen; o.__her merkt sich, wo ein Teil in die Szene kam
INIT="""window.__manual=1;window.__t=100;Error.stackTraceLimit=16;(()=>{let s=1;window.__saat=n=>{s=n|0};Math.random=()=>{s=(s+0x6d2b79f5)|0;let t=Math.imul(s^(s>>>15),1|s);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296};
window.__offen=0;for(const k of['fetch','createImageBitmap']){const f=window[k];window[k]=function(...a){__offen++;const p=f.apply(this,a);p.then(()=>setTimeout(()=>__offen--,0),()=>__offen--);return p}}
const r=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>{const bau=String(f).includes('setTimeout');if(bau)__offen++;return r(t=>{if(bau)__offen--;f(t)})};
const D=window.__THREE_DEVTOOLS__=new EventTarget();D.addEventListener('observe',e=>{const o=e.detail;if(o.isScene){const a=o.add;o.add=function(...l){const st=new Error().stack;for(const x of l)if(x&&!x.__her)x.__her=st;return a.apply(this,l)}}})})();
// Lädt alles rund um (x,z) fertig: nahe Kacheln gebaut, Bauliste leer (ausser weit entfernten Orten), 1,5 s lang keine Änderung mehr
window.__ruhe=async(x,z,max=240)=>{const v=__v3,C=v.C,t0=performance.now(),nah=()=>{for(let a=-700;a<=700;a+=350)for(let b=-700;b<=700;b+=350)if(v.bek(x+a,z+b)&&!v.fertig(x+a,z+b))return 0;return 1},sicht=()=>v.scene.children.reduce((n,o)=>n+(o.visible?1:0),0);v.IN.on=false;C.x=C.ox=x;C.z=C.oz=z;C.vx=C.vz=0;C.y=v.groundAt(x,z,v.hAt(x,z)+3);let alt='',seit=t0;
while(performance.now()-t0<max*1e3){v.lade(.4);for(let i=0;i<6;i++)v.sichtTick();await new Promise(r=>setTimeout(r,25));const k=[v.scene.children.length,sicht(),v.wartet().join(),nah(),__offen].join('|');if(k!==alt||__offen>0||!nah()){alt=k;seit=performance.now()}else if(performance.now()-seit>1500)return{ok:1,s:(performance.now()-t0)/1e3,teile:v.scene.children.length,offen:v.wartet()}}
return{ok:0,s:max,teile:v.scene.children.length,offen:v.wartet(),laeuft:__offen,nah:nah()}};"""
