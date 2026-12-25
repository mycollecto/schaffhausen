// Feste Teile der Stadt: three.js gleicht bei Knotenmaterialien jedes Objekt in jedem Bild vollständig ab, auch Häuser, die sich nie ändern. Auf Handys bremst genau das.
// Teile mit userData.fest werden darum nach vier Bildern nicht mehr einzeln abgeglichen, nur noch, wenn sich etwas ändert: Netz, Lage der Kopien, Zielbild oder Stimmung (allesNeu).
// Voraussetzung: Zahlen, die sich im Spiel ändern (Zeit, Tageslicht), liegen in der gemeinsamen Gruppe je Bild (uniform(…).setGroup(renderGroup)).
import * as THREE from 'three/webgpu';
let stand_ = 0; export const stand = () => stand_; const VOLL = 0, WIE_IMMER = 4; export const zahl = { fest: 0, voll: 0 };
export const allesNeu = () => { stand_++; };
const P = THREE.NodeMaterial.prototype, alt = P.setupObserver;
export const festAn = typeof alt === 'function' && !new URLSearchParams(globalThis.location?.search || '').has('voll');
if (festAn) P.setupObserver = function (b) { const o = alt.call(this, b), D = new WeakMap(), nach = o.needsRefresh.bind(o);
  o.needsRefresh = (r, f) => { const q = r.object; if (zahl.aus || !q.userData.fest || !q.isMesh) return nach(r, f);
    const g = r.geometry, ziel = o.getOutputTarget(f.renderer), iv = g.index ? g.index.version : 0, mv = q.isInstancedMesh ? q.instanceMatrix.version : 0, dv = r._geometries.attributes.disposeVersion; let d = D.get(r); if (!d) D.set(r, d = { n: 0 });
    if (d.s !== stand_ || d.g !== g || d.z !== ziel || d.iv !== iv || d.mv !== mv || d.dv !== dv) { d.s = stand_; d.g = g; d.z = ziel; d.iv = iv; d.mv = mv; d.dv = dv; d.n = 0; }
    if (d.n < WIE_IMMER) { d.n++; zahl.voll++; return nach(r, f); }
    zahl.fest++; if (o.renderId !== f.renderId) { o.renderId = f.renderId; return 1; } return VOLL; }; return o; };
