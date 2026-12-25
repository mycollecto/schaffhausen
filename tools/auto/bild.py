import bpy,math,sys
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/home/claude/auto/sport.blend'); sc=bpy.context.scene; R=bpy.data.objects['rad']; Z=bpy.data.objects['zange']; ZR,ZF,RAD=-1.34,1.36,.36
for z in(ZR,ZF):
    for s in(1,-1):
        for q in(R,Z): o=q.copy(); sc.collection.objects.link(o); o.location=(s*.835,-z,RAD); o.rotation_euler=(0,0,0 if s>0 else math.pi)
R.hide_render=Z.hide_render=True
bpy.ops.mesh.primitive_plane_add(size=60); m=bpy.data.materials.new('b'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.10,.10,.11,1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.5; bpy.context.object.data.materials.append(m)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.80,.95,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
l=bpy.data.lights.new('s','SUN'); l.energy=4; l.angle=.1; l.color=(1,.85,.65); o=bpy.data.objects.new('s',l); o.rotation_euler=(.8,.35,.6); sc.collection.objects.link(o)
a=bpy.data.lights.new('a','AREA'); a.energy=350; a.size=6; o=bpy.data.objects.new('a',a); o.location=(0,3,6); sc.collection.objects.link(o)
c=bpy.data.cameras.new('c'); c.lens=50; k=bpy.data.objects.new('c',c); sc.collection.objects.link(k); sc.camera=k
sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=True; sc.render.resolution_x=800; sc.render.resolution_y=450; sc.view_settings.view_transform='AgX'
for n,p in enumerate(((2.6,5.6,2.1),(-4.6,-5.0,1.5),(6.6,.2,1.2),(0,6.6,2.4))):
    k.location=p; k.rotation_euler=(Vector((0,0,.55))-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'/home/claude/auto/b{n}.png'; bpy.ops.render.render(write_still=True)
