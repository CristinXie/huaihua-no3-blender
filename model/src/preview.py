# SPDX-License-Identifier: GPL-3.0-or-later
import bpy,sys,time,os
from pathlib import Path
from mathutils import Vector
sc=bpy.context.scene
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def option(k,f):
 return args[args.index(k)+1] if k in args else f
if '--scene-number' in args:
 ix=int(option('--scene-number','1'))
 sc=next(s for s in bpy.data.scenes if s.name.startswith(f'{ix:02d}  '))
 bpy.context.window.scene=sc
if '--section' in args:
 sc=next(s for s in bpy.data.scenes if '剖视' in s.name)
 bpy.context.window.scene=sc
rootPath=Path(__file__).resolve().parents[1]
savepath=Path(option('--dir',str(rootPath/'test')))
savepath.mkdir(exist_ok=True,parents=True)
width=int(option('--width','960'));height=int(option('--height',str(round(width*.625))))
sc.render.resolution_x=width;sc.render.resolution_y=height;sc.render.resolution_percentage=100
sc.cycles.samples=int(option('--samples','5'))
sc.cycles.adaptive_threshold=float(option('--noise','.04'))
sc.cycles.use_denoising=True
sc.render.use_persistent_data=True
sc.render.image_settings.file_format='PNG'
if '--fast' in args:
 sc.cycles.max_bounces=2;sc.cycles.diffuse_bounces=1;sc.cycles.glossy_bounces=1
sc.render.use_stamp=False
for key in option('--preview','campus').split(','):
 t=time.monotonic()
 dest=savepath/(option('--prefix','')+key+'.png')
 if '--skip-existing' in args and dest.is_file():
  with dest.open('rb')as f:
   f.seek(-8,2)
   if f.read()==bytes.fromhex('49454e44ae426082'):
    print('EXISTS',dest,flush=True);continue
 mrk=next(a for a in sc.timeline_markers if a.camera and a.camera.get('view_id')==key)
 sc.frame_set(mrk.frame);sc.camera=mrk.camera
 cam=sc.camera;d=cam.data
 if '--pos' in args:cam.location=[float(x) for x in option('--pos','').split(',')]
 if '--aim' in args:cam.rotation_euler=(Vector([float(x) for x in option('--aim','').split(',')])-cam.location).to_track_quat('-Z','Y').to_euler()
 if '--lens' in args:d.lens=float(option('--lens',''))
 if '--shift' in args:d.shift_y=float(option('--shift',''))
 if '--ortho' in args:d.ortho_scale=float(option('--ortho',''))
 if '--exp' in args:sc.view_settings.exposure=float(option('--exp',''))
 sc.render.filepath=str(dest.resolve())
 bpy.ops.render.render(write_still=True)
 print('VIEW',key,sc.render.filepath,round(time.monotonic()-t,2),'sec',flush=True)
