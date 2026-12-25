// Himmel und Tageszeit: Goldene Stunde (Himmelsbild) oder Tag; beide Himmelsbilder kommen aus tools/himmel.
import * as THREE from 'three/webgpu';
import { uniform, vec2, vec3, vec4, float, fract, floor, mix, smoothstep, sin, dot, max, min, pow, positionWorld, mrt, velocity, cameraViewMatrix, renderGroup } from 'three/tsl';
export const uZeit = uniform(0).setGroup(renderGroup), uTag = uniform(0).setGroup(renderGroup);
// Bildbewegung für Teile, deren Lage erst im Shader entsteht (Passanten, Gras): wie ein feststehender Punkt in der Welt
export const feststehend = () => { const a = velocity.currentProjectionMatrix.mul(cameraViewMatrix).mul(vec4(positionWorld, 1)), b = velocity.previousProjectionMatrix.mul(velocity.previousCameraViewMatrix).mul(vec4(positionWorld, 1)); return mrt({ velocity: vec4(a.xy.div(a.w).sub(b.xy.div(b.w)), 0, 1) }); };
// Durchsichtiges (Gischt, Schatten) lässt Bewegung und Normalen des Hintergrunds stehen
export const DURCH = mrt({ velocity: vec4(0), normal: vec4(0) });
export const TAGS = new THREE.Vector3(-.62, .62, .48).normalize();
export const envTag = (() => { const w = 64, h = 32, a = new Float32Array(w * h * 4); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const e = 1 - (j + .5) / h * 2, c = e > 0 ? [.62 - .34 * e, .74 - .28 * e, .92 - .10 * e] : [.20, .20, .15]; a.set([...c, 1], (j * w + i) * 4); } const t = new THREE.DataTexture(a, w, h, THREE.RGBAFormat, THREE.FloatType); t.mapping = THREE.EquirectangularReflectionMapping; t.magFilter = t.minFilter = THREE.LinearFilter; t.flipY = true; t.needsUpdate = true; return t; })();
// weicher Wechsel zwischen den beiden Stimmungen; tick() meldet, ob sich das Licht gerade ändert. Beim Start gilt die gemerkte Stimmung sofort, ohne Übergang
export const ZEIT = { ziel: 0, neu: true, tick(dt) { if (this.neu) { this.neu = false; uTag.value = this.ziel; return true; } const v = uTag.value, n = v + Math.sign(this.ziel - v) * Math.min(Math.abs(this.ziel - v), dt / 2.5); uTag.value = n; return n !== v; } };
// ---------- Look: alles, was die beiden Stimmungen färbt, an einem Ort (main.js, world.js und kit.js rufen es nur auf) ----------
// Dunst in der Ferne; k = Blick zur Sonne (0..1)
export const dunst = k => mix(mix(vec3(.37, .33, .42), vec3(.92, .47, .25), k), mix(vec3(.50, .66, .82), vec3(.82, .85, .82), k.mul(.6)), uTag);
// Farbabstimmung vor der Tonwertkurve. Abend: Violett aus den Schatten, Glut in den Lichtern bleibt. Tag: mehr Kontrast und Farbe statt Milchglas
export const farbton = c0 => { const lila = max(min(c0.r, c0.b).sub(c0.g), 0), c1 = c0.add(vec3(0, lila.mul(float(1).sub(uTag)).mul(.34), 0)), l = max(dot(c1, vec3(.2126, .7152, .0722)), 1e-4), c = c1.mul(mix(mix(vec3(.82, .97, 1.10), vec3(1), smoothstep(.01, .30, l)), vec3(1), uTag)).mul(mix(float(1), pow(l.div(.22), .13).clamp(.7, 1.16), mix(.45, 1, uTag))); return mix(vec3(dot(c, vec3(.2126, .7152, .0722))), c, mix(1.14, 1.24, uTag)).mul(mix(vec3(1.03, 1, .97), vec3(1.01, 1, .98), uTag)); };
// Rhein: grünlich klar am Tag, dunkel und warm am Abend; nah = 1 im Becken unter dem Rheinfall
export const rheinfarbe = nah => mix(mix(vec3(.012, .040, .038), vec3(.020, .130, .120), nah), mix(vec3(.020, .062, .043), vec3(.022, .120, .098), nah), uTag);
export const rheinspiegel = c => c.mul(mix(vec3(.92, .94, .90), vec3(.70, .86, .80), uTag));
// Fensterscheiben spiegeln den Himmel: ein Farbverlauf statt schwarzer Löcher. rd = Blickrichtung, n = Wandrichtung
export const scheibe = (rd, n) => { const f = pow(float(1).sub(dot(rd, n).abs()), 3).mul(.5).add(.13), h = smoothstep(-.08, .45, rd.y); return mix(mix(vec3(.80, .46, .32), vec3(.34, .28, .40), h), mix(vec3(.62, .74, .84), vec3(.26, .44, .70), h), uTag).mul(f); };
