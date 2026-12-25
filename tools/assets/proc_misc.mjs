import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { prune, dedup, meshopt, resample } from '@gltf-transform/functions';
import { MeshoptEncoder } from 'meshoptimizer';
await MeshoptEncoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder });
for (const [src, dst, keep] of [['raw/Smooth_Male_Casual.glb', 'ped_m.glb', /_(Idle|Walk|Run|Jump|Sitting)$/], ['raw/Smooth_Female_Casual.glb', 'ped_f.glb', /_(Idle|Walk|Run|Jump|Sitting)$/],
  ['raw/NormalCar1.glb', 'ai_car1.glb'], ['raw/NormalCar2.glb', 'ai_car2.glb'], ['raw/SUV.glb', 'ai_suv.glb'], ['raw/Taxi.glb', 'ai_taxi.glb'], ['raw/SportsCar2.glb', 'ai_coupe.glb'], ['raw/Bus.glb', 'ai_bus.glb']]) {
  const doc = await io.read(src);
  if (keep) for (const a of doc.getRoot().listAnimations()) if (!keep.test(a.getName())) a.dispose();
  await doc.transform(dedup(), resample(), prune(), meshopt({ encoder: MeshoptEncoder, level: 'medium' }));
  await io.write(dst, doc);
}
