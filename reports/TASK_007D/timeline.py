import bpy as b,os
s=b.context.scene;s.name='01 | A - Wide'
for sc,end in [(s,0),(s.copy(),129),(s.copy(),101)]:
 sc.use_fake_user=True
 if end:sc.name='02 | B - Late' if end==129 else '03 | R1 - Early'
 for j,cam in [(1,'Wide')]+([(74,'Turn'),(end,'Wide')] if end else []):
  marker=sc.timeline_markers.new('CAM '+cam,frame=j);marker.camera=b.data.objects[cam]
 sc.camera=b.data.objects['Wide'];sc.frame_set(1)
 ed=sc.sequence_editor_create()
 strips=getattr(ed,'strips',None) or ed.sequences
 strip=strips.new_sound('Rain and footsteps',os.path.abspath('rain_mix.wav'),channel=1,frame_start=1)
 sc.render.use_sequencer=False
 for obj in sc.objects:obj.select_set(False)
b.ops.file.pack_all()
for screen in b.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.overlay.show_overlays=False;a.spaces.active.shading.color_type='MATERIAL'
b.context.window.scene=b.data.scenes['03 | R1 - Early']
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Rain.blend'))
