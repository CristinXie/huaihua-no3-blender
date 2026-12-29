# SPDX-License-Identifier: GPL-3.0-or-later
"""Open saved film data, sample the actual view-layer camera before and after each landmark."""
import bpy,json,math,sys,time
from pathlib import Path
from mathutils import Vector,Quaternion
C=bpy.context;D=bpy.data
S={int(q.name[:2]):q for q in D.scenes}
assert len(S)==9 and len(D.actions)==648
assert C.scene==S[8] and C.scene.frame_current==4
s=S[9]
track=json.loads(Path(__file__).with_name("curves.json").read_text(encoding='utf8'))
assert (s.frame_start,s.frame_end,s.frame_current,s.render.fps,s.render.fps_base)==(3001,5000,3001,25,1.)
assert s.sync_mode=='FRAME_DROP'
assert len(s.timeline_markers)==15
assert len({m.frame for m in s.timeline_markers})==15
k={m.frame:m.camera for m in s.timeline_markers if m.camera}
assert set(k)=={3001,4001} and s.camera==k[3001]
assert {q for q in s.objects if q.type=='CAMERA'}==set(k.values())
assert s['说明文本']=='13 · 实景漫游' and '3001' in D.texts[s['说明文本']].as_string()
C.window.scene=s; s.frame_set(3001);C.view_layer.update()
assert C.scene==s and C.view_layer.name=='沿途建筑与环境'
assert any(a.type=='VIEW_3D' and a.spaces.active.region_3d.view_perspective=='CAMERA'for a in C.screen.areas)
space=next(a.spaces.active for a in C.screen.areas if a.type=='VIEW_3D')
assert not space.use_local_camera and space.shading.type=='SOLID'
print('ROUTES viewport',space.region_3d.view_perspective,space.shading.type,space.shading.color_type,space.region_3d.view_camera_zoom,space.camera.name if space.camera else 'local disabled',flush=True)
def excluded(layer):
 for q in layer.children:
  if q.exclude:yield q.name
  else:yield from excluded(q)
skipped=list(excluded(C.view_layer.layer_collection))
assert len(skipped)==57 and len(C.view_layer.objects)==3803+sum(1 for o in C.view_layer.objects if o.get('场所')=='知味堂一层')
assert all(o.name in C.view_layer.objects for o in D.objects if o.get('场所')=='知味堂一层')
assert all('逐席编辑 ·'in p or p.startswith(('04  观众席与评委桌','K5   沪昆铁路')) for p in skipped)
for each in ('知味堂','桐林书屋','倒计时 · 291','外场线 · 南场','誓词 01 · 志气恢宏，心雄万方；'):
 assert each in C.view_layer.objects
for j,(base,cam) in enumerate(sorted(k.items())):
 assert cam.data.clip_start<.1 and cam.data.clip_end>1000 and cam.data.type=='PERSP'
 assert abs(cam.data.lens-[21.821,21.4][j])<.001
 assert cam.rotation_mode=='QUATERNION'
 action=cam.animation_data.action
 assert len(action.fcurves)==7 and set(action.frame_range)=={base,base+999}
 for c in action.fcurves:
  assert not c.mute and len(c.keyframe_points)==1000
  assert all(round(key.co.x)==i+base and key.interpolation=='LINEAR'for i,key in enumerate(c.keyframe_points))
print("ROUTES",s.name,'navigation',sorted(x.frame for x in s.timeline_markers),'layers',len(skipped),len(C.view_layer.objects),flush=True)
frames=set(range(3001,5001,1 if '--all' in sys.argv else 31))
for m in s.timeline_markers:
 for f in [-1,0,1]:
  if m.frame+f>=3001:frames.add(m.frame+f)
frames.update((3998,3999,4000,4001,4002,4003,4999,5000))
maxdist=maxangle=maxerr=0.
start=time.monotonic()
for n,f in enumerate(sorted(frames)+[3001,4001,4000,4998,3027,3987,4100,3001]):
 s.frame_set(f)
 q=3001 if f<4001 else 4001
 assert s.camera==k[q],(f,s.camera,k[q])
 g=C.evaluated_depsgraph_get();assert g.scene.original==s
 M=s.camera.evaluated_get(g).matrix_world.copy()
 x,y,z,yaw,pitch,bank,floor=track['book'if f<4001 else 'east'][f-q]
 assert 1.596<z-floor<1.637
 a,b=math.radians(yaw),math.radians(pitch)
 front=Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b)))
 orientation=front.to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(bank))
 desired_up=orientation@Vector((0,1,0))
 quat=M.to_quaternion()
 dist=(M.translation-Vector((x,y,z))).length
 angle=(front-quat@Vector((0,0,-1))).length
 err=(desired_up-quat@Vector((0,1,0))).length
 assert dist<.0001 and angle<.00001 and err<.00001,(f,dist,angle,err)
 maxdist=max(dist,maxdist);maxangle=max(angle,maxangle);maxerr=max(err,maxerr)
 if n in [9,99,499,999,1499,1999]:
  print('ROUTES samples',n+1,f,round(time.monotonic()-start,2),flush=True)
print('ROUTES PASS',len(frames),'unique tagged and intermediate frames, 8 random seeks, position/forward/up errors',maxdist,maxangle,maxerr,'autoexec',bpy.app.autoexec_fail,flush=True)
assert not bpy.app.autoexec_fail
