# SPDX-License-Identifier: GPL-3.0-or-later
"""Check all six-scene and detached path files without enabling script execution."""
from pathlib import Path
import sys,math,bpy,numpy as np,time
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pathway as p
start=time.monotonic()
def log(*x):print('PACING',round(time.monotonic()-start,2),*x,flush=True)
d=bpy.data;c=bpy.context
assert not bpy.app.autoexec_fail and not bpy.utils.blend_paths()and not d.libraries and not [t for t in d.texts if t.use_module]
before=c.scene
s=next(q for q in d.scenes if q.name.startswith('06  '))
if s!=before:
 assert len(d.scenes)==6 and before.name.startswith('01  ') and before.frame_current==8 and before.camera.get('view_id')=='inside'
 assert f'全 {len(before.timeline_markers)+49} 台相机'in d.texts['00 · 打开前先读我'].as_string()
 assert f'全部 {len(before.timeline_markers)+49} 台摄影机'in d.texts['01 · 机位目录'].as_string()
 assert '切换六个场景'in d.texts['00 · 打开前先读我'].as_string()
 assert len(set(s.objects).intersection(set(before.objects)))>10000
 assert all(o not in set(before.objects)for o in s.objects if o.name.startswith('随行 · '))
 controls=next(o for o in before.objects if o.name.startswith('00   二层课堂操作台'))
 assert c.view_layer.objects.active==controls and controls.select_get()
 c.window.scene=s
else:assert len(d.scenes)==1
assert s.frame_start==p.START and s.frame_end==p.END and s.frame_current==p.START and s.render.fps==p.FPS
assert len(s.timeline_markers)==len(p.stops)==16
assert [(m.frame,m.name)for m in sorted(s.timeline_markers,key=lambda m:m.frame)]==[(p.at(t),k)for t,k in p.stops]
assert len([m for m in s.timeline_markers if m.camera])==1
assert len([o for o in s.objects if o.type=='CAMERA'])==1
assert d.texts[s['说明文本']] and s.camera['view_id']=='classchange'
def one(n):
 q=[o for o in s.objects if o.name.startswith(n)];assert len(q)==1,(n,len(q));return q[0]
rig=one('00   课间步行')
assert c.view_layer.objects.active==rig and rig.select_get(),c.view_layer.objects.active
ctrls=sorted(k for k in rig.keys()if k[:2].isdigit())
assert len(ctrls)==5
leaves={num:one('随行 · '+str(num)+' 后门')for num in (204,301)}
assert not any(o.name.startswith(('204 · 活动门扇 · 后门','301 · 后门 · 可开启'))for o in s.objects)
cam=s.camera
def close(a,b,dif=.00006):assert abs(a-b)<dif,(n,a,b)
def orientation(yaw,pitch):
 y=math.radians(yaw);r=math.radians(pitch)
 return Vector((math.sin(y)*math.cos(r),math.cos(y)*math.cos(r),math.sin(r)))
def check(n,h=0.,pan=0.,tilt=0.,zoom=1.,heave=1.):
 s.frame_set(n)
 x,y,z,yaw,pitch,f,en,back204,back301=p.sample(n)
 base=p.curve(p.timeof(n),p.SECONDS)[2]
 z=base+(z-base)*heave+h
 # A newly selected secondary scene can have empty source matrices. Test
 # the evaluated dependency graph used by the camera and the renderer.
 dg=c.evaluated_depsgraph_get()
 assert dg.scene==s
 active=cam.evaluated_get(dg)
 eye=active.matrix_world.translation
 assert (eye-Vector((x,y,z))).length<.000072,(n,eye,(x,y,z))
 axis=(active.matrix_world.to_quaternion()@Vector((0.,0.,-1.))).normalized()
 assert (axis-orientation(yaw+pan,pitch+tilt)).length<.00001,(n,axis,orientation(yaw+pan,pitch+tilt))
 close(s.view_settings.exposure,en)
 close(active.data.lens,f)
 close(active.data.sensor_width,36./zoom)
 close(math.degrees(leaves[204].evaluated_get(dg).rotation_euler.z),back204)
 close(math.degrees(leaves[301].evaluated_get(dg).rotation_euler.z),back301)
 assert cam==s.camera
 return eye.copy()
previous=None;length=0.;peak=0.;tot=0
fast='--fast'in sys.argv
subset=sorted(set([p.at(x)for x,k in p.stops]+list(range(p.START,p.END+1,32))+[p.END]))
for n in (subset if fast else range(p.START,p.END+1)):
 eye=check(n)
 if previous is not None:
  travel=(eye-previous).length;length+=travel;peak=max(peak,travel*p.FPS)
 previous=eye;tot+=1
 if tot%192==0:log('READ',n,'frames',tot)
if not fast:
 close(length,s['相机路径长度（米）'],.003)
 assert 57.<length<61. and 1.<peak<1.78,(peak,length)
log('MOTION',tot,'frames','sparse'if fast else(round(length,4),round(peak,3)))
for params in [(0.,0.,0.,1.,0.),(.06,92.,15.,1.28,1.25),(-.12,-120.,11.,.68,.327),(.12,-180.,-34.,2.4,1.76),(.0,.0,.0,1.,1.)]:
 for k,v in zip(ctrls,params):rig[k]=v
 rig.update_tag();c.view_layer.update()
 for t in (4.5,11.4,27.,34.15,47.1,59.4):
  n=p.at(t);check(n,*params)
log('CONTROLS',30)
s.frame_set(p.START)
for ob in (cam,cam.data,one('随行 · 02 视高')):
 assert ob.animation_data and len(ob.animation_data.drivers)>0
 for f in ob.animation_data.drivers:assert f.driver.is_simple_expression and f.driver.is_valid and f.is_valid
if s!=before:
 c.window.scene=before;before.frame_set(8)
 assert c.view_layer.objects.active==controls and controls.select_get()and before.camera['view_id']=='inside'
assert not bpy.app.autoexec_fail
log('PASS')
