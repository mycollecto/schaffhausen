// Lichtstrahlen im Dunst: vom Bildpunkt zur Sonne abtasten, wo der Himmel frei ist; Bäume, Türme und Häuser werfen dunkle Bahnen. Viertel der Auflösung, ab Stufe Mittel
import * as THREE from 'three/webgpu';
import { uniform, vec2, vec3, vec4, float, mix, smoothstep, exp, fract, sin, dot, step, screenUV, screenCoordinate, rtt, renderGroup } from 'three/tsl';
import { uTag } from './himmel.js';
const uS = uniform(new THREE.Vector2(.5, .5)).setGroup(renderGroup), uK = uniform(0).setGroup(renderGroup), uA = uniform(1.6).setGroup(renderGroup); export const uStark = uniform(.5).setGroup(renderGroup); const v = new THREE.Vector3(), r = new THREE.Vector3();
export const strahlenTick = (camera, sonne) => { const k = camera.getWorldDirection(r).dot(sonne); uK.value = Math.max(0, Math.min(1, (k - .12) / .5)); uA.value = camera.aspect; if (uK.value) { v.copy(sonne).multiplyScalar(4000).add(camera.position).project(camera); uS.value.set(v.x * .5 + .5, .5 - v.y * .5); } };
export const strahlen = (col, dep, zahl = 16) => {
  const zu = uS.sub(screenUV), rausch = fract(sin(dot(screenCoordinate.xy, vec2(12.9898, 78.233))).mul(43758.5453)); let s = float(0), n = 0;
  for (let i = 0; i < zahl; i++) { const p = screenUV.add(zu.mul(float(i).add(rausch).div(zahl).mul(.92))), w = 1 - i / zahl * .55, drin = step(0, p.x).mul(step(p.x, 1)).mul(step(0, p.y)).mul(step(p.y, 1)); s = s.add(mix(float(.35), step(.99999, dep.sample(p.clamp(.001, .999)).r), drin).mul(w)); n += w; }
  const weit = zu.mul(vec2(uA, 1)).length(), licht = rtt(vec4(s.div(n).pow(1.5).mul(exp(weit.mul(-2.4))), 0, 0, 1), null, null, { resolutionScale: .25 });
  return vec4(col.rgb.add(mix(vec3(1.0, .56, .27).mul(uStark), vec3(.95, .93, .82).mul(uStark.mul(.07)), uTag).mul(licht.r).mul(uK)), 1);
};
