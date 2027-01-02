import bpy as b,json,os,math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
b.ops.wm.read_factory_settings(use_empty=True)
C=b.context
palette=['ff9547','48dcdf','ef4959','f9de66','b592fd','87df86','ff86ce','89acc7','344657']
mats=[]
for i,h in enumerate(palette):
 m=b.data.materials.new('Ink'+str(i));m.diffuse_color=tuple((int(h[k:k+2],16)/255)**2.2 for k in (0,2,4))+(1,);mats.append(m)
def mesh(kind,pos,sz,index,tag):
 if kind=='box':b.ops.mesh.primitive_cube_add(size=2,location=pos)
 elif kind=='ring':b.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.04,location=pos,major_segments=32,minor_segments=6)
 else:b.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=pos)
 o=C.object;o.name=tag;o.scale=sz;o.data.materials.append(mats[index]);return o
def line(points,index,tag):
 c=b.data.curves.new(tag,'CURVE');c.dimensions='3D';c.bevel_depth=.018;c.bevel_resolution=1
 l=c.splines.new('POLY');l.points.add(len(points)-1)
 for p,v in zip(l.points,points):p.co=(*v,1)
 c.materials.append(mats[index]);o=b.data.objects.new(tag,c);C.scene.collection.objects.link(o);o.hide_render=True
for s in json.load(open('space.json')):
 for sign in [1,-1]:
  n=s['n'];name='J%02d_%s'%(n,'A' if sign==1 else 'B')
  sc=C.scene if name=='J01_A' else b.data.scenes.new(name);C.window.scene=sc;sc.name=name
  sc.frame_start=1;sc.frame_end=97;sc.render.fps=24;sc.render.resolution_x=1280;sc.render.resolution_y=720;sc.render.resolution_percentage=100
  sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.color_type='MATERIAL';sc.display.shading.light='STUDIO';sc.world=b.data.worlds.new(name);sc.world.color=(.02,.03,.05)
  mesh('box',(0,0,-.12),(8,6,.12),8,'Ground')
  for x in range(-8,9,2):line([(x,-6,.01),(x,6,.01)],7,'grid')
  for y in range(-6,7,2):line([(-8,y,.01),(8,y,.01)],7,'grid')
  if n==1:
   for x,y in [(-5,0),(5,sign)]:mesh('box',(x,y,1.1),(1.6,1.4,1.1),7,'Ridge')
  obs=[]
  for j,track in enumerate(s['tracks']):
   cam=j==len(s['tracks'])-1
   pts=[(x,y if cam else y*sign,z) for x,y,z in track]
   if cam:
    b.ops.object.camera_add();o=C.object;o.data.lens=32;o.data.sensor_width=36;sc.camera=o;o.name='Camera';o.rotation_mode='QUATERNION'
   elif j in (0,1):
    r=2.8 if j==1 and n in (8,9) else .8
    o=mesh('ball',pts[0],(.38*r,.38*r,.64*r),j,s['labels'][j])
    for off,sz in [((0,0,.85),(.24,.24,.24)),((.2,0,-.72),(.13,.16,.35)),((-.2,0,-.72),(.13,.16,.35)),((.44,0,.08),(.1,.15,.45)),((-.44,0,.08),(.1,.15,.45))]:
     a=mesh('ball',pts[0],tuple(k*r for k in sz),j,'Proxy');a.parent=o;a.matrix_parent_inverse=o.matrix_world.inverted();a.location=Vector(pts[0])+Vector(off)*r
   else:o=mesh('ring' if j==3 else 'ball',pts[0],(.53,)*3 if j==3 else (.19,)*3,j,s['labels'][j])
   line(pts,7 if cam else j,'Path_'+s['labels'][j])
   obs.append(o)
   for f in range(97):
    k=min(3,f//24);o.location=Vector(pts[k]).lerp(Vector(pts[k+1]),f/24-k);o.keyframe_insert('location',frame=f+1)
    if cam:o.rotation_quaternion=(Vector(s['target'])-o.location).to_track_quat('-Z','Y');o.keyframe_insert('rotation_quaternion',frame=f+1)
  for k in range(5):sc.timeline_markers.new('K'+str(k+1),frame=1+k*24)
  for f in range(1,98):
   sc.frame_set(f)
   for o in obs[:-1]:
    x,y,z=world_to_camera_view(sc,sc.camera,o.matrix_world.translation);assert 0<x<1 and 0<y<1 and z>0,(name,f,x,y,z)
  sc.frame_set(1);print(name,'PASS')
C.window.scene=b.data.scenes['J04_A'];C.scene.frame_set(49)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('TASK_005J.blend'),compress=True)
