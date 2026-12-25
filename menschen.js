// Passanten: Microsoft Rocketbox (MIT, siehe menschen/LICENSE-Rocketbox.md), umgewandelt mit tools/menschen.
// Je Figur ein Netz in zwei Stufen und eine kleine Bewegungstextur (Gehen, Stehen, Reden, Zuhören, Sitzen; die letzten drei aus tools/menschen/haltungen.py); alle Exemplare einer Figur in einem Zug.
import { feststehend } from './himmel.js';
import * as THREE from 'three/webgpu';
import { Fn, attribute, texture, textureLoad, ivec2, int, float, vec2, vec3, vec4, floor, fract, mix, dot, sin, cos, normalize, varyingProperty, cameraViewMatrix, uv } from 'three/tsl';
const NAMEN = ['Female_Adult_01', 'Male_Adult_13', 'Female_Adult_07', 'Male_Adult_03', 'Female_Adult_05', 'Male_Adult_12', 'Female_Adult_11', 'Male_Adult_06', 'Female_Adult_09', 'Male_Adult_05', 'Female_Adult_15', 'Male_Adult_20'], MAX = 12;
const FIG = [];
async function lade(name) {
  const [b, t] = await Promise.all([fetch(`menschen/${name}.bin?v=2`).then(r => r.arrayBuffer()), new THREE.TextureLoader().loadAsync(`menschen/${name}.webp`)]);
  t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = 4;
  const [nv, n0, n1, nb, nf, schritt] = new Uint32Array(b, 0, 6); let o = 24; const nimm = (T, n) => { const a = new T(b, o, n); o += Math.ceil(a.byteLength / 4) * 4; return a; };
  const P = nimm(Float32Array, nv * 3), N = nimm(Int8Array, nv * 4), U = nimm(Uint16Array, nv * 2), S = nimm(Uint8Array, nv * 4), W = nimm(Uint8Array, nv * 4), I = [nimm(Uint16Array, n0), nimm(Uint16Array, n1)], arten = Math.floor((b.byteLength - o) / (nb * nf * 24)), H = nimm(Uint16Array, nb * nf * arten * 12);
  const pose = new THREE.DataTexture(H, nb * 3, nf * arten, THREE.RGBAFormat, THREE.HalfFloatType); pose.needsUpdate = true;
  const nah = varyingProperty('vec3', 'vMenschN'), ort = attribute('ort', 'vec4'), gang = attribute('gang', 'vec4');
  const mat = new THREE.MeshStandardNodeMaterial({ metalness: 0, roughness: .82, alphaTest: .45 }), tx = texture(t, uv());
  mat.mrtNode = feststehend(); mat.positionNode = Fn(() => {
    const f = floor(gang.x), k = fract(gang.x), z0 = int(f.add(gang.y.mul(nf))).toVar(), z1 = int(f.add(1).mod(nf).add(gang.y.mul(nf))).toVar(), si = attribute('si', 'vec4'), sw = attribute('sw', 'vec4');
    const reihe = r => { const s = vec4(0).toVar(); for (const c of ['x', 'y', 'z', 'w']) { const s0 = int(si[c].mul(3).add(r + .25)); s.addAssign(mix(textureLoad(pose, ivec2(s0, z0)), textureLoad(pose, ivec2(s0, z1)), k).mul(sw[c])); } return s; };
    const a = reihe(0).toVar(), b2 = reihe(1).toVar(), c2 = reihe(2).toVar(), p = vec4(attribute('position', 'vec3'), 1), n = attribute('normal', 'vec4').xyz;
    const q = vec3(dot(a, p), dot(b2, p), dot(c2, p)).mul(gang.z), m = vec3(dot(a.xyz, n), dot(b2.xyz, n), dot(c2.xyz, n)), co = cos(ort.w), si2 = sin(ort.w);
    nah.assign(normalize(vec3(m.x.mul(co).add(m.z.mul(si2)), m.y, m.z.mul(co).sub(m.x.mul(si2)))));
    return vec3(q.x.mul(co).add(q.z.mul(si2)), q.y, q.z.mul(co).sub(q.x.mul(si2))).add(ort.xyz);
  })();
  mat.normalNode = normalize(nah).transformDirection(cameraViewMatrix); mat.colorNode = vec4(tx.rgb.mul(gang.w), tx.a);
  const lod = I.map((ix, l) => { const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2, true)); g.setAttribute('si', new THREE.BufferAttribute(Float32Array.from(S), 4)); g.setAttribute('sw', new THREE.BufferAttribute(W, 4, true)); g.setIndex(new THREE.BufferAttribute(ix, 1));
    const A = new THREE.InstancedBufferAttribute(new Float32Array(MAX * 4), 4), B = new THREE.InstancedBufferAttribute(new Float32Array(MAX * 4), 4); A.setUsage(THREE.DynamicDrawUsage); B.setUsage(THREE.DynamicDrawUsage); g.setAttribute('ort', A); g.setAttribute('gang', B); g.instanceCount = 1;
    const m = new THREE.Mesh(g, mat); m.name = 'Mensch'; m.frustumCulled = false; m.matrixAutoUpdate = false; m.castShadow = !l; m.receiveShadow = true; return { m, A, B, n: 0 }; });
  return { lod, nf, arten, schritt: schritt / 1000 };
}
// Eine Figur nach der anderen, im Hintergrund
export async function ladeMenschen(scene, zahl = 12) { for (const n of NAMEN.slice(0, zahl)) { const f = await lade(n); for (const l of f.lod) { l.m.visible = false; scene.add(l.m); } FIG.push(f); await new Promise(r => setTimeout(r, 120)); } }
export class Menge {
  begin() { for (const f of FIG) for (const l of f.lod) l.n = 0; }
  add(p, d) { if (!FIG.length) return; const f = FIG[p.fig % FIG.length], l = f.lod[d > 24 ? 1 : 0]; if (l.n >= MAX || d > 170) return; const i = l.n++ * 4; l.A.array.set([p.x, p.y, p.z, p.yaw], i); l.B.array.set([p.bild, p.steht < f.arten ? p.steht : 1, p.gross, p.hell], i); }
  end() { for (const f of FIG) for (const l of f.lod) { l.m.visible = l.n > 0; l.m.geometry.instanceCount = Math.max(1, l.n); if (l.n) l.A.needsUpdate = l.B.needsUpdate = true; } }
}
let nr = 0;
export class Mensch {
  constructor(r) { this.fig = nr++ % NAMEN.length; this.bild = r() * 36; this.gross = .97 + r() * .06; this.hell = .85 + r() * .25; this.steht = 0; this.x = undefined; }
  update(dt, x, z, yaw, boden) {
    if (!FIG.length) return; const F = FIG[this.fig % FIG.length], neu = this.x === undefined || Math.hypot(x - this.x, z - this.z) > 3, weg = neu ? 0 : Math.hypot(x - this.x, z - this.z), v = weg / Math.max(dt, .001), y = boden(0, x, z);
    if (neu) { this.yaw = yaw; this.y = y; } let e = yaw - this.yaw; e = Math.atan2(Math.sin(e), Math.cos(e)); this.yaw += e * Math.min(1, dt * 6); this.y += (y - this.y) * Math.min(1, dt * 10); this.x = x; this.z = z;
    this.steht = v < .12 && !neu ? 1 : 0; this.bild = (this.bild + (this.steht ? dt * F.nf / 11.7 : weg / (F.schritt * this.gross) * F.nf)) % F.nf;
  }
  // Bleibt an Ort: h 1 Stehen, 2 Reden, 3 Zuhören, 4 Sitzen
  ruhe(dt, x, y, z, yaw, h) { if (!FIG.length) return; const nf = FIG[this.fig % FIG.length].nf; this.x = x; this.y = y; this.z = z; this.yaw = yaw; this.steht = h; this.bild = (this.bild + dt * nf / DAUER[h]) % nf; }
}
const DAUER = [1, 11.7, 6, 8, 9];
