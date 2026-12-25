import { build } from 'esbuild'; import path from 'path';
const R=(process.env.PROJ||'/home/claude/schaffhausen')+'/', T=path.resolve('node_modules/three');
const r = await build({ entryPoints:[R+'main.js'], bundle:true, minifySyntax:true,minifyWhitespace:true,minifyIdentifiers:!process.env.DEV,keepNames:false, format:'esm', target:'es2022', outfile:R+'spiel.js', legalComments:'linked', metafile:true, logLevel:'warning',
 plugins:[{name:'three',setup(b){ b.onResolve({filter:/^three(\/.*)?$/},a=>{ const p=a.path; return {path: p==='three'||p==='three/webgpu'?T+'/build/three.webgpu.js': p==='three/tsl'?T+'/build/three.tsl.js': T+'/examples/jsm/'+p.replace('three/addons/','')}; }); }}] });
const o=Object.values(r.metafile.outputs).find(x=>x.entryPoint); console.log('spiel.js',o.bytes); console.log(Object.entries(o.inputs).sort((a,b)=>b[1].bytesInOutput-a[1].bytesInOutput).slice(0,12).map(([k,v])=>k.split('/').slice(-2).join('/')+' '+v.bytesInOutput).join('\n'));
