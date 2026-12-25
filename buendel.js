// Zeichenbefehle aufzeichnen statt jedes Bild neu geben (Idee: «Snapshot Rendering» von Babylon.js, Apache-2.0; hier mit GPURenderBundle von WebGPU, eigener Code).
// Häuser, Boden, Bäume ändern sich nicht. Je Feld von 500 m wird ihr Zeichnen einmal aufgezeichnet und dann nur abgespielt. Neu aufgezeichnet wird ein Feld erst,
// wenn etwas ins Bild kommt, das noch fehlt, oder wenn sich ein Teil ändert. Nur für die Hauptkamera; Schatten und Spiegelung zeichnen wie immer. `?ohneb` schaltet es ab.
import * as THREE from 'three/webgpu';
import { teile } from './sicht.js';
import { stand as licht } from './fest.js';
const FELD = 500, REST = 5; export const bz = { aus: false, neu: 0, spiel: 0, felder: 0 };
export function buendel(renderer, scene, kamera) {
  const be = renderer.backend, pl = renderer.drawingPipeline; if (!be?.isWebGPUBackend || !pl?.project || !renderer._renderBundles || !renderer._bundles || new URLSearchParams(location.search).has('ohneb')) { bz.aus = true; return; }
  const F = new Map(), eng = new THREE.Frustum(), weit = new THREE.Frustum(), M = new THREE.Matrix4(), W = new THREE.Matrix4(), v = new THREE.Vector4(), leer = THREE.Object3D.prototype.onBeforeRender, sy = renderer.coordinateSystem; let lichtAlt = -1, ctx = null, runde = 0;
  const taugt = m => m.isMesh && m.parent === scene && !Array.isArray(m.material) && !m.material.transparent && m.material.visible && m.onBeforeRender === leer && m.frustumCulled;
  const alt = pl.project.bind(pl);
  pl.project = (o, cam, go, liste, clip) => {
    if (bz.aus || cam !== kamera || o !== scene) { if (cam === kamera && o.userData.bd === runde && !bz.aus) return; return alt(o, cam, go, liste, clip); }
    runde++; if (ctx !== renderer._currentRenderContext || lichtAlt !== licht()) { ctx = renderer._currentRenderContext; lichtAlt = licht(); for (const f of F.values()) f.rest = REST; }
    M.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); eng.setFromProjectionMatrix(M, sy); W.copy(cam.projectionMatrix); W.elements[0] *= .72; W.elements[5] *= .72; W.multiply(cam.matrixWorldInverse); weit.setFromProjectionMatrix(W, sy);
    for (const f of F.values()) { f.da = 0; f.fehlt = false; f.w.length = 0; }
    for (const [m, t] of teile) { if (m.userData.bd === undefined && !taugt(m)) { m.userData.bd = -1; continue; } if (m.userData.bd === -1) continue; m.userData.bd = runde; if (!m.visible || m.parent !== scene || !m.layers.test(cam.layers) || !weit.intersectsObject(m)) continue;
      const k = Math.floor(t.x / FELD) * 4096 + Math.floor(t.z / FELD); let f = F.get(k); if (!f) F.set(k, f = { version: 0, S: new Map(), w: [], da: 0, fehlt: true, rest: REST, x: (Math.floor(t.x / FELD) + .5) * FELD, z: (Math.floor(t.z / FELD) + .5) * FELD, isBundleGroup: true });
      f.w.push(m); const s = f.S.get(m); if (s && s.g === m.geometry && s.n === m.count && s.a === m.material) f.da++; else if (s || eng.intersectsObject(m)) f.fehlt = true; }
    const P = cam.position, L = []; bz.neu = bz.spiel = 0;
    for (const [k, f] of F) { if (!f.w.length) { if (f.S.size && (f.leer = (f.leer || 0) + 1) > 600) F.delete(k); continue; } f.leer = 0;
      if (!f.fehlt && f.S.size > f.da * 1.3 + 3) f.fehlt = true; for (const m of f.S.keys()) if (m.parent !== scene) { f.fehlt = true; break; }
      if (f.fehlt) { f.version++; f.S.clear(); for (const m of f.w) f.S.set(m, { g: m.geometry, n: m.count, a: m.material }); f.rest = REST; } else if (f.rest > 0) { f.rest--; f.version++; }
      f.d = Math.hypot(f.x - P.x, f.z - P.z); L.push(f); }
    L.sort((a, b) => a.d - b.d); bz.felder = L.length;
    for (const f of L) { const li = renderer._renderLists.get(f, cam, renderer.lighting), D = be.get(renderer._bundles.get(f, cam, ctx)); if (renderer._bundleNeedsUpdate(f, D)) { bz.neu++; pl.beginRenderList(li); if (D.renderObjects) D.renderObjects.length = 0; else D.renderObjects = [];
        for (const m of f.S.keys()) { const g = m.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); v.set(g.boundingSphere.center.x, g.boundingSphere.center.y, g.boundingSphere.center.z, 1).applyMatrix4(m.matrixWorld).applyMatrix4(M); pl.pushRenderItem(li, m, g, m.material, 0, v.z, null, clip); } pl.finishRenderList(li); } else bz.spiel++;
      liste.pushBundle({ bundleGroup: f, camera: cam, renderList: li }); }
    alt(o, cam, go, liste, clip); };
  // three.js spielt Bündel erst am Ende des Durchgangs ab, nach Glas und Wasser. Darum hier sofort, danach weiss der Durchgang nichts mehr von gesetzten Zuständen
  const rb = renderer._renderBundles; renderer._renderBundles = function (...a) { rb.apply(this, a); const d = be.get(this._currentRenderContext); if (d.renderBundles?.length && d.currentPass?.executeBundles) { d.currentPass.executeBundles(d.renderBundles); d.renderBundles.length = 0; d.currentSets = { attributes: {}, bindingGroups: [], pipeline: null, index: null }; } };
}
