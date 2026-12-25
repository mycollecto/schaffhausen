# Schatten in Ecken als Punktfarbe einbacken, dann als GLB ausgeben
import bpy,math
bpy.ops.wm.open_mainfile(filepath='/home/claude/auto/sport.blend'); sc=bpy.context.scene; D=bpy.data.objects; ZR,ZF,RAD=-1.34,1.36,.36; tmp=[]
for z in(ZR,ZF):
    for s in(1,-1): o=D['rad'].copy(); sc.collection.objects.link(o); o.location=(s*.835,-z,RAD); o.rotation_euler=(0,0,0 if s>0 else math.pi); tmp.append(o)
bpy.ops.mesh.primitive_plane_add(size=20); boden=bpy.context.object; tmp.append(boden)
w=bpy.data.worlds.new('w'); sc.world=w; w.light_settings.distance=1.1
sc.render.engine='CYCLES'; sc.cycles.samples=512; sc.render.bake.target='VERTEX_COLORS'
for n in('auto','rad','zange'):
    o=D[n]; a=o.data.color_attributes.new('Col','BYTE_COLOR','CORNER'); o.data.color_attributes.active_color=a; o.data.color_attributes.render_color_index=0
    if n!='auto': o.location=(6,0,3 if n=='rad' else 6)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='AO')
    # Ecken je Punkt mitteln, damit Punkte nicht unnötig aufgeteilt werden
    import numpy as np; me=o.data; L=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',L); c=np.empty(len(L)*4,np.float32); a.data.foreach_get('color',c); c=c.reshape(-1,4)[:,0]; s=np.bincount(L,c,len(me.vertices))/np.maximum(1,np.bincount(L,minlength=len(me.vertices))); E=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',E); E=E.reshape(-1,2); G=np.bincount(E.ravel(),minlength=len(s))+1.0
    for _ in range(2): s=(s+np.bincount(E[:,0],s[E[:,1]],len(s))+np.bincount(E[:,1],s[E[:,0]],len(s)))/G
    g=s[L]; print(n,g.min(),g.mean()); a.data.foreach_set('color',np.stack([g,g,g,np.ones_like(g)],1).ravel().astype(np.float32)); o.location=(0,0,0)
for o in tmp: bpy.data.objects.remove(o)
for m in bpy.data.materials: pass
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath='/home/claude/auto/sport.glb',export_format='GLB',export_yup=True,export_texcoords=False,export_normals=True,export_materials='EXPORT',export_vertex_color='ACTIVE',export_active_vertex_color_when_no_material=True,export_all_vertex_colors=False)
