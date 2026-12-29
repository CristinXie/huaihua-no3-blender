# SPDX-License-Identifier: GPL-3.0-or-later
# No paths to reference imagery or custom fonts are required in the delivered .blend.
log('独立几何',*meshcount())
run('native_clean')
for m in list(bpy.data.materials):
 if m.users==0:bpy.data.materials.remove(m)
for ob in sc.objects:ob.select_set(False)
for scr in bpy.data.screens:
 for ar in scr.areas:
  if ar.type=='VIEW_3D':
   v=ar.spaces.active;v.clip_start=.07;v.clip_end=3500
   v.region_3d.view_location=(0,106,7);v.region_3d.view_distance=460
   v.region_3d.view_rotation=Euler((radians(53),0,radians(-19))).to_quaternion()
   v.region_3d.view_perspective='ORTHO'
   v.shading.type='SOLID';v.shading.light='STUDIO';v.shading.studio_light='paint.sl'
   v.shading.color_type='MATERIAL';v.shading.show_cavity=True;v.shading.cavity_type='BOTH'
   v.shading.curvature_ridge_factor=1.14;v.shading.curvature_valley_factor=1.27
   v.overlay.show_overlays=False
   v.shading.show_specular_highlight=True;v.shading.show_object_outline=False
  elif ar.type=='PROPERTIES':ar.spaces.active.context='SCENE'
bpy.context.preferences.filepaths.save_version=0
bpy.context.view_layer.update()
run('onboard')
presentation(sc)
if '--nosave' not in ARGS:
 target=Path(arg('--save',str(TEST/'draft.blend')))
 target.parent.mkdir(exist_ok=True,parents=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(target.resolve()),compress=True)
if '--preview' in ARGS:run('preview')
