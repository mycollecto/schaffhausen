// shared light state read by cars.js and pedestrians.js (small stand-in for the original module of Slop New York, MIT)
import * as THREE from 'three/webgpu';
import { uniform } from 'three/tsl';
export const cityUniforms = { uSkyHorizonColor: uniform(new THREE.Color(0xc8dff5)), uInteriorGlow: uniform(.3) };
