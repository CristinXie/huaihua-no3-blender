# SPDX-License-Identifier: GPL-3.0-or-later
"""Render the numbered gallery and 360-degree images from the finished campus file."""
from pathlib import Path
import math, json, sys, time, bpy
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def option(k,default=None):
 return args[args.index(k)+1] if k in args else default
root=Path(__file__).resolve().parents[1]
scene=bpy.context.scene
cams={m.camera['view_id']:(m.frame,m.camera)for m in scene.timeline_markers if m.camera}
assert len(cams)>=65
main='inside stair corr main campus study gate landing literature english rain nightwalk north'.split()
group2='porch hall board door poem englishboard nightmain nightgate nightstudy view steps return lab library gym cafe auditorium dorm field court'.split()
group3=[i for i in sorted(cams,key=lambda n:cams[n][0]) if i not in main+group2]
assert len(set(main+group2+group3))==len(cams)==len(main+group2+group3)
groups={'focus':main,'second':group2,'rest':group3,'all':main+group2+group3}
group=option('--group','focus')
pano='--pano'in args
if pano:
 entries={item['id']:item for item in json.loads((root/'scripts/stations.json').read_text(encoding='utf8'))}
 # The early campus has 65 presets. Additional study points depend on
 # native cameras from the 190-preset edition.
 keys=[k for k,row in entries.items() if row['light'] in cams]
else:keys=list(groups[group])
if '--keys'in args:keys=option('--keys').split(',')
if '--start'in args:keys=keys[keys.index(option('--start')):]
if '--count'in args:keys=keys[:int(option('--count'))]
out=Path(option('--dir',str(root/'output'/('pano'if pano else'hd'))))
out.mkdir(exist_ok=True,parents=True)
scene.render.image_settings.file_format='PNG'
scene.render.image_settings.color_mode='RGB'
scene.render.image_settings.color_depth='8'
scene.render.image_settings.compression=21
scene.render.resolution_percentage=100
scene.render.use_stamp=False
scene.render.use_persistent_data=True
scene.cycles.use_adaptive_sampling=True
scene.cycles.use_denoising=True
scene.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'
scene.cycles.max_bounces=5
scene.cycles.glossy_bounces=2
scene.cycles.transmission_bounces=2
scene.cycles.diffuse_bounces=3
if '--denoise-quality'in args and hasattr(scene.cycles,'denoising_quality'):
 scene.cycles.denoising_quality=option('--denoise-quality','HIGH')
if '--denoise-pass'in args and hasattr(scene.cycles,'denoising_prefilter'):
 scene.cycles.denoising_prefilter=option('--denoise-pass','ACCURATE')
if '--bounce-limit'in args:
 b=int(option('--bounce-limit','5'))
 scene.cycles.max_bounces=b
 scene.cycles.diffuse_bounces=max(1,min(b-1,3))
 scene.cycles.glossy_bounces=max(1,min(b-2,2))
if '--quick'in args:
 scene.cycles.max_bounces=2;scene.cycles.diffuse_bounces=1;scene.cycles.glossy_bounces=1
if pano:
 d=bpy.data.cameras.new('球面全景 · 临时机位')
 d.type='PANO';d.panorama_type='EQUIRECTANGULAR';d.clip_start=.014;d.clip_end=3000
 o=bpy.data.objects.new(d.name,d);scene.collection.objects.link(o)
 o.rotation_euler=(math.pi/2,0,0)
 print('PANO',d.type,d.panorama_type,flush=True)
 for marker in list(scene.timeline_markers):scene.timeline_markers.remove(marker)
 if scene.animation_data and scene.animation_data.action:
  for channel in scene.animation_data.action.fcurves:
   if 'exposure' in channel.data_path:channel.mute=True
def size(key):
 if pano:return 4096,16,.035
 if key in ('campus','north'):return 3200,22,.026
 if key in ('inside','main','stair','corr'):return 2816,28,.023
 if key in main:return 2560,24,.025
 if key in group2:return 2080,20,.028
 return 1760,16,.033
print('JOB',group,len(keys),'images',flush=True)
for i,key in enumerate(keys):
 t=time.monotonic();tc=time.process_time()
 final=out/(option('--prefix','')+key+'.png')
 target=out/(option('--prefix','')+key+'.tmp.png')
 if final.exists() and '--replace' not in args:
  print('EXISTS',final,flush=True);continue
 wk,pk,nk=size(key)
 w=int(option('--width',wk))
 h=int(w/2 if pano else w*.625)
 spp=int(option('--samples',pk))
 noise=float(option('--noise',nk))
 mrk=entries[key]['light'] if pano else key
 frame,cam=cams[mrk]
 scene.frame_set(frame);scene.camera=cam
 if pano:
  item=entries[key];assert item.get('frame',frame)==frame,(key,frame,item.get('frame'));scene.camera=o;o.location=item['pos']
  o.rotation_euler=(math.pi/2,0,math.radians(-item['yaw']))
  scene.view_settings.exposure=item.get('ev',cam['exposure'])
  bpy.context.view_layer.update()
 scene.render.resolution_x=w;scene.render.resolution_y=h
 scene.cycles.samples=spp;scene.cycles.adaptive_threshold=noise
 scene.render.filepath=str(target)
 print('START',i+1,len(keys),key,w,h,spp,noise,flush=True)
 bpy.ops.render.render(write_still=True)
 target.replace(final)
 info={'type':'pano'if pano else'view','name':key,'width':w,'height':h,'spp':spp,'threshold':noise,'ev':scene.view_settings.exposure,'duration':round(time.monotonic()-t,2),'cpu_seconds':round(time.process_time()-tc,2),'clock':time.time()}
 print('FINISHED',json.dumps(info),flush=True)
 with open(out/'stats.jsonl','a')as f:f.write(json.dumps(info)+'\n')
