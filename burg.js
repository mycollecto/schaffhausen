// Innenräume und Teile der Burgen als eigene Dateien (Ordner burg/): erst in der Nähe geladen, zählen nicht zum Start.
import * as THREE from 'three/webgpu';
import { select, uv, texture, attribute, positionWorld, vec2, vec3, float, mix, smoothstep, step, fract, floor, sin, dot, length } from 'three/tsl';
import { G, M, T, lin, rnd, scene } from './kit.js';
import { LEICHT } from './geraet.js';
import { uTag } from './himmel.js';
import { MC, MT, SCHACHT, KAPO, TOR } from './munot.js';
const { BufferGeometry, Float32BufferAttribute, Mesh, Group, MeshBasicNodeMaterial, DoubleSide } = THREE;
const WERK = { THREE: { BufferGeometry, Float32BufferAttribute, Mesh, Group, MeshBasicNodeMaterial, DoubleSide }, TSL: { select, uv, texture, attribute, positionWorld, vec2, vec3, float, mix, smoothstep, step, fract, floor, sin, dot, length }, G, M, T, lin, rnd, scene, uTag, LEICHT, MC, MT, SCHACHT, KAPO, TOR };
const DA = {}, holt = {};
export const teil = n => { if (DA[n] || holt[n]) return DA[n] || null; holt[n] = 1; const u = new URL('burg/' + n + '.js', document.baseURI).href; import(u).then(m => { DA[n] = m.baue(WERK); }).catch(e => { console.warn(n, e); setTimeout(() => { holt[n] = 0; }, 8000); }); return null; };
// Munot: Innenraum nur zeigen, wenn jemand zu Fuss dort ist; sonst decken dunkle Flächen die Öffnungen
export const munotTick = (x, z, zuFuss) => { const d = Math.hypot(x - MC[0], z - MC[1]), A = d < 900 ? teil('munot_rest') : DA.munot_rest, I = d < 130 ? teil('munot_innen') : DA.munot_innen; if (!I) return null; const an = zuFuss && d < 60; if (I.g.visible !== an) { I.g.visible = an; } if (A?.deckel) A.deckel.visible = !an; return an ? I : null; };
