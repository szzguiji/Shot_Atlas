import bpy
print([(i+1,o.name) for i,o in enumerate([o for o in bpy.context.scene.objects if o.type=='MESH' and (o.parent or o.name in ['Foreleg','Body'])])])
