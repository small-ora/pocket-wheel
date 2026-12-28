"""Optional Blender 4.3 visualization of exported P1 meshes. Millimetres.
Run after case.py using blender -b -t 6 -P design/render.py.
Materials illustrate the surfaces and are not manufacturing specifications.
"""
from pathlib import Path
import bpy, math, os
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import p1 as d
from mathutils import Vector, Euler
base=Path(__file__).resolve().parents[1]/"build"
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.device='CPU'
scene.cycles.samples=int(os.getenv('SAMPLES',80))
scene.cycles.max_bounces=4
scene.cycles.adaptive_threshold=.025
scene.cycles.sample_clamp_indirect=4.0
scene.render.image_settings.color_mode="RGB"
scene.cycles.use_denoising=False
scene.render.resolution_x=1600
scene.render.resolution_y=1180
scene.render.resolution_percentage=int(os.getenv('SCALE',100))
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.render.filepath=str(base/'study.png')
world=bpy.data.worlds.new('Paper')
scene.world=world
world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.66,.74,.90,1)
world.node_tree.nodes['Background'].inputs[1].default_value=.45

def mat(name, color, metal, rough):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    n=m.node_tree.nodes.get('Principled BSDF')
    n.inputs['Base Color'].default_value=(*color,1)
    n.inputs['Metallic'].default_value=metal
    n.inputs['Roughness'].default_value=rough
    return m

mats=[mat('Frost',(.84,.88,.91),.24,.28),mat('Anodised',(.24,.37,.47),.64,.29),
      mat('Bezel',(.012,.02,.033),.15,.27),mat('Display',(.006,.028,.052),.32,.28),
      mat('Touch',(.42,.53,.6),.24,.34),mat('Shadow',(.018,.029,.04),.04,.5),
      mat('Legends',(.05,.09,.11),.04,.38),mat('Button',(.86,.89,.92),.35,.32)]

def body(name,rot,loc,front=False):
    bpy.ops.wm.stl_import(filepath=str(base/(name+'.stl')))
    o=bpy.context.object
    data=o.data
    for m in mats:
        data.materials.append(m)
    data.set_sharp_from_angle(angle=math.radians(21))
    for p in data.polygons:
        x,y,z=p.center
        y=112-y
        r=math.hypot(x-32.5,y-80.5)
        idx=1
        if name=='grip-P1':
            idx=0
            if z>13.7 and z<14.999 and 4.69<x<60.31 and d.GLASS[1]-.01<y<d.GLASS[1]+d.GLASS[3]+.01:
                idx=3 if z<14.36 else 2
            if z>13.7 and r<23.31:
                idx=7 if r<=8.01 else (4 if 8.64<r<22.66 else 5)
                if 14.2<z<14.67 and 11<r<20:
                    idx=6
            if y>109.89 and ((abs(x-12.5)<3.21 and 1.81<z<8.21) or
                             (abs(x-32.5)<5.21 and 3.99<z<8.41)):
                idx=5
            if x<2.01 and d.SIDE_Y-5<y<d.SIDE_Y+5 and 5.2<z<8.:
                idx=5
        elif name=='front-P1':
            idx=0
        else:
            if .4<z<=2.09 and any(math.hypot(x-u,y-v)<2.21 for u,v in d.HOLES):
                idx=5
        p.material_index=idx
        p.use_smooth=True
    data.update()
    center=Vector((32.5,56,7.5))
    R=Euler(rot,'XYZ').to_matrix()
    if front:
        R=R@Euler((0,math.pi,0)).to_matrix()
    o.rotation_euler=R.to_euler()
    o.location=Vector(loc)-R@center
    return o

def pose(x,tilt,angle,back):
    R=(0,math.pi+tilt if back else tilt,angle)
    loc=(x,0,8*math.cos(tilt)+32.5*abs(math.sin(tilt)))
    if back:
        body('rear-P1',R,loc)
        body('front-P1',R,loc,True)
    else:
        body('grip-P1',R,loc)
pose(-38,.14,-.205,False)
pose(36,-.65,-.205,True)
bpy.ops.mesh.primitive_plane_add(size=2500,location=(0,0,-.5))
bpy.context.object.data.materials.append(mat('Ground',(.65,.71,.78),0,.72))

def look(o,at):
    o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler()
def lamp(at,power,size,color,target=(0,0,0),narrow=None):
    bpy.ops.object.light_add(type='AREA',location=at)
    l=bpy.context.object
    l.data.energy=power
    l.data.color=color
    l.data.shape='RECTANGLE'
    l.data.size=size
    l.data.size_y=narrow if narrow else size
    look(l,target)
lamp((-115,-35,210),440000,158,(1,.93,.86))
lamp((140,90,130),155000,128,(.86,.94,1))
lamp((146,-64,139),119000,155,(.8,.92,1),narrow=36)
lamp((-110,60,70),90000,135,(1,1,1),narrow=15)
bpy.ops.object.camera_add(location=(0,-226,355))
cam=bpy.context.object
cam.data.type='ORTHO'
cam.data.ortho_scale=180
look(cam,(0,0,17))
scene.camera=cam
bpy.ops.render.render(write_still=True)
