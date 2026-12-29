# SPDX-License-Identifier: GPL-3.0-or-later
"""Grab the sixteen marked positions in the native single-take scene.
Use from Blender with HH3-Journey or HH3-Edition."""
from pathlib import Path
import sys,json,time,bpy
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pathway
scene=next(s for s in bpy.data.scenes if s.frame_start==1001 and s.frame_end==2536)
bpy.context.window.scene=scene
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def option(k,d):return args[args.index(k)+1]if k in args else d
out=Path(option('--dir',root/'output/path')).resolve();out.mkdir(exist_ok=True,parents=True)
sc=scene.render
sc.resolution_x=int(option('--width',1312))
sc.resolution_y=round(sc.resolution_x*9/16)
sc.resolution_percentage=100
sc.image_settings.file_format='PNG';sc.image_settings.color_mode='RGB'
sc.image_settings.color_depth='8';sc.image_settings.compression=13
sc.use_persistent_data=True;sc.use_stamp=False
scene.cycles.samples=int(option('--samples',10))
scene.cycles.adaptive_threshold=.035
scene.cycles.use_denoising=True
if '--lite' in args:
 scene.cycles.max_bounces=3;scene.cycles.diffuse_bounces=2;scene.cycles.glossy_bounces=1
paths=[(k,pathway.at(t),t,title)for k,(t,title)in enumerate(pathway.stops,1)]
if '--frames'in args:paths=[(k+1,n,None,'')for k,n in enumerate(map(int,option('--frames','').split(',')))]
if '--pick'in args:
 indexes=list(map(int,option('--pick','').split(',')))
 paths=sorted([p for p in paths if p[0]in indexes],key=lambda p:indexes.index(p[0]))
for i,fr,t,title in paths:
 assert 1001<=fr<=2536
 file=out/('step-'+str(i).zfill(2)+'.png')
 if file.exists() and '--replace'not in args:continue
 clock=time.monotonic();cpu=time.process_time()
 scene.frame_set(fr);bpy.context.view_layer.update()
 cam=scene.camera
 assert cam.type=='CAMERA'
 pos=cam.matrix_world.translation
 assert sum((x-y)**2 for x,y in zip(pos,pathway.sample(fr)[:3]))<1e-7
 tmp=file.with_suffix('.part.png')
 sc.filepath=str(tmp)
 print('READ',i,fr,t,title,tuple(round(a,2)for a in pos),flush=True)
 bpy.ops.render.render(write_still=True)
 tmp.replace(file)
 stat=dict(name=file.stem,frame=fr,loc=list(pos),title=title,width=sc.resolution_x,height=sc.resolution_y,spp=scene.cycles.samples,cpu_seconds=round(time.process_time()-cpu,3),duration=round(time.monotonic()-clock,3))
 print('FINISHED',json.dumps(stat,ensure_ascii=False),flush=True)
 with open(out/'stats.jsonl','a',encoding='utf8')as f:f.write(json.dumps(stat,ensure_ascii=False)+'\n')
