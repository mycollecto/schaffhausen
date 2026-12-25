import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { prune, dedup, resample, textureCompress, meshopt, weld, simplify } from '@gltf-transform/functions';
import sharp from 'sharp';
import { MeshoptEncoder, MeshoptSimplifier } from 'meshoptimizer';
await MeshoptEncoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder });
const doc = await io.read('/tmp/ks/Models/CarConcept/glTF-WEBP/CarConcept.gltf');
const root = doc.getRoot();
// which materials use the Khronos logo texture?
for (const t of root.listTextures()) {
  if (/khronos/i.test(t.getURI() || t.getName())) {
    for (const m of root.listMaterials()) for (const slot of ['getBaseColorTexture','getEmissiveTexture','getNormalTexture']) if (m[slot]?.() === t) console.log('logo tex in material', m.getName(), slot);
  }
}
// drop logo-bearing parts: license plate, steering emblem
for (const n of root.listNodes()) if (/License Plate|SteeringEmblem/.test(n.getName())) { console.log('drop', n.getName()); n.dispose(); }
for (const t of root.listTextures()) if (/khronos/i.test(t.getURI() || t.getName())) { for (const m of root.listMaterials()) if (m.getEmissiveTexture() === t) m.setEmissiveFactor([0,0,0]); t.dispose(); }
// drop interior details invisible from the chase camera
for (const n of root.listNodes()) if (/Pedal|Engine|Floormats/.test(n.getName())) n.dispose();
await MeshoptSimplifier.ready;
await doc.transform(dedup(), weld(), simplify({ simplifier: MeshoptSimplifier, ratio: .45, error: .0006 }), prune(), textureCompress({ encoder: sharp, targetFormat: 'webp', resize: [1024, 1024], quality: 82 }), meshopt({ encoder: MeshoptEncoder, level: 'medium' }));
await io.write('/home/claude/assets/car_sport.glb', doc);
console.log('ok');
