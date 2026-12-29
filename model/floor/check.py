# SPDX-License-Identifier: GPL-3.0-or-later
"""Blender readback tests for the exploded classroom model. No mesh is changed."""
import sys, math, bpy, numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree as BVH
from pathlib import Path
from collections import Counter,defaultdict
c=bpy.context;s=c.scene
strict='--strict'in sys.argv
def log(*a):print('FLOORCHECK',*a,flush=True)
def one(name):
 a=[o for o in s.objects if o.name.startswith(name)]
 assert len(a)==1,(name,len(a))
 return a[0]
def step(n):
 s.frame_set(n);c.view_layer.update()
def near(a,b,eps=.00008):assert abs(a-b)<eps,(a,b)
def bbox(o):
 t=np.asarray(o.matrix_world)
 p=np.array(o.bound_box)
 q=p@t[:3,:3].T+t[:3,3]
 return q.min(0),q.max(0)
def tri(o,mask=None,eval=False):
 obj=o.evaluated_get(c.evaluated_depsgraph_get())if eval else o
 mesh=obj.data
 co=np.empty((len(mesh.vertices),3),'f')
 mesh.vertices.foreach_get('co',co.ravel())
 mesh.calc_loop_triangles();cells=np.empty((len(mesh.loop_triangles),3),'i')
 mesh.loop_triangles.foreach_get('vertices',cells.ravel())
 m=np.asarray(obj.matrix_world)
 co=co@m[:3,:3].T+m[:3,3]
 if mask is not None:cells=cells[mask(co)[cells].all(1)]
 if not len(cells):return None
 return BVH.FromPolygons(co.tolist(),cells.tolist(),all_triangles=True)
def intersects(a,b,tol=.0001):
 return (np.minimum(a[1],b[1])-np.maximum(a[0],b[0])>tol).all()
def sweep_value(sliders,values):
 for k,v in values.items():
  code=next(q for q in sliders.keys()if q.startswith(k))
  sliders[code]=float(v)
 sliders.update_tag()
def assign(**values):sweep_value(desk,values)
def verify(cond,*parts):
 if cond:return
 issue_list.append(parts)
 if len(issue_list)<=12:log('WARNING',*parts)
issue_list=[]
assert not bpy.app.autoexec_fail and not bpy.utils.blend_paths(absolute=True) and not bpy.data.libraries and not bpy.data.fonts and not any(t.use_module for t in bpy.data.texts)
assert len(bpy.data.scenes)==1 and s.frame_start==s.frame_current==1 and s.frame_end==255 and s.render.fps==24
desk=one('00   拆解');master=one('01   课堂');track=one('02   时间');state=one('03   解析')
assert c.view_layer.objects.active==desk and len(desk.keys())==9 and len([k for k in master.keys()if isinstance(master[k],float)])==17
rooms=['204','203','西梯','202']
roots=[one(k+' · 柱网定位')for k in rooms]
centres=[-10.845,-1.725,4.56,10.845]
# camera-independent validation of all native materials and driver properties
all_drivers=[]
for pool in [bpy.data.cameras,bpy.data.objects,bpy.data.materials,bpy.data.lights,bpy.data.shape_keys]:
 for obj in pool:
  if not obj.animation_data:continue
  for fc in obj.animation_data.drivers:
   for var in fc.driver.variables:
    assert var.targets[0].id is not None
    var.targets[0].id.path_resolve(var.targets[0].data_path)
   assert fc.driver.is_simple_expression and fc.driver.is_valid and fc.is_valid
   all_drivers.append(fc)
for m in bpy.data.meshes:
 assert len(m.polygons)>0 and len(m.materials)>0 and all(mat is not None for mat in m.materials),m.name
 a=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',a)
 assert np.isfinite(a).all()
 p=np.empty(len(m.polygons),'i');m.polygons.foreach_get('material_index',p)
 assert p.min()>=0 and p.max()<len(m.materials)
assert len(s.timeline_markers)==16
meshes=[o for o in s.objects if o.type=='MESH' and o.get('模组')in rooms]
act=Counter(o['动作']for o in meshes if '动作'in o)
for k,n in [('布帘',12),('旋转',20),('平移',4),('门扇',6),('下拉',2),('投影',1)]:assert act[k]==n,(k,act)
for k in ('204','203','202'):
 for label in [' 课桌 ',' 座位 ']:
  assert len([o for o in meshes if o.name.startswith(k+label)])==56,(k,label)
log('NATIVE',len(bpy.data.meshes),'meshes',len(all_drivers),'drivers','autoexecFail',bpy.app.autoexec_fail,'paths',len(bpy.utils.blend_paths()))
log('ACTORS',act,'desk+chair pairs',168)
def framing(cam,objects):
 # Orthographic frame fractions, negative is outside the recorded picture.
 m=np.asarray(cam.matrix_world.inverted())
 d=cam.data
 margin=np.zeros(2)+1000
 for obj in objects:
  t=m@np.asarray(obj.matrix_world)
  xy=np.array(obj.bound_box)@t[:2,:3].T+t[:2,3]
  xy=xy/d.ortho_scale-np.array([d.shift_x,d.shift_y])
  margin=np.minimum(margin, (.5-np.abs(xy)*[1.,1.6]).min(0))
 return margin
def check_poses():
 over=[]
 for n in range(1,256):
  step(n);cam=s.camera
  expected=min(n,16)
  assert cam['机位索引']==expected
  near(cam['exposure'],s.view_settings.exposure)
  el=state['angle'];svc=state['service'];sp=state['space'];detail=int(state['detail']+.5)
  for i,k in enumerate(rooms):
   r=roots[i]
   near(r.location.x,centres[i]+sp*(i-1.5))
   if k=='西梯':continue
   u=one(k+' · 顶板转轴');h=one(k+' · 吊装架法向')
   near(math.degrees(u.rotation_euler.x),-el)
   near(h.location.z,-svc*min(1,max(0,(el-60.)/40.)))
  assert -1.e-4<=el<=110.01 and -1.e-4<=svc<=(1.122 if n==14 else .92),(n,el,svc)
  if n<=16 or n%6==0 or n in [31,75,109,135,153,177,210,237,255]:
   for o in meshes:
    name=o['分层']
    solo={'西梯':1,'204':2,'203':3,'202':4}[o['模组']]
    visible=not detail or detail==solo
    if name=='half':visible=visible and not state['window']
    if name=='window':visible=visible and state['window']
    if name in ('hinge','cover','gear','lining'):visible=visible and state['roof']
    if name=='lining':visible=visible and el>=70 and svc*min(1,(el-60.)/40.)>=.186 and state['label']
    if name=='back':visible=visible and not state['slice']
    if name=='lowback':visible=visible and state['slice']
    if name=='label':visible=visible and state['label']
    assert bool(visible)==(not o.hide_render)==(not o.hide_viewport),(n,o.name,visible,o.hide_viewport,o.hide_render)
   if cam.data.type=='ORTHO':
    selected=[o for o in meshes if not o.hide_render and (n!=14 or o['分层']in('gear','lining','cover','hinge'))]
    rem=framing(cam,selected)
    over.append((float(rem.min()),n))
    if n<=16 or n in (46,75,109,135,210,255):log('FRAMING',n,cam['view_id'],list(map(lambda x:round(float(x),4),rem)))
   else:
    eye=np.asarray(cam.location)
    aim=cam.matrix_world.to_quaternion()@Vector((0,0,-1))
    close=1000.;first=1000.
    for o in [a for a in meshes if not a.hide_render]:
     if not intersects(bbox(o),(eye-2.,eye+2.)):continue
     tree=tri(o,eval=o.get('动作')=='布帘')
     pt,_,_,dist=tree.find_nearest(cam.location)
     if pt:close=min(close,dist)
     pt,_,_,dist=tree.ray_cast(cam.location,aim,2.)
     if pt:first=min(first,dist)
    log('EYE',n,cam['view_id'],round(close,3),round(first,3))
    verify(close>.045 and first>.12,'blocked camera',n,close,first)
 assert not bpy.app.autoexec_fail
 log('MOTION',255,'frames','lowest margin',min(over))
 verify(min(over)[0]>.012,'clipping',min(over))
def check_stair():
 step(1)
 t=tri(one('二层至三层 · 上下行'))
 l=tri(one('西梯 · 踏步高程'))
 y0=155.64-157.146;xc=roots[2].location.x
 rr=[]
 for i in range(22):
  sign=-1 if i<11 else 1
  y=y0+5.03*((i+.49)/11 if i<11 else 1.-(i-11+.49)/11)
  x=xc+sign*.843;z=.014+(i+1)*3.72/22
  p,_,_,_=t.ray_cast((x,y,z+.081),(0.,0.,-1.),.14)
  assert p is not None,(i,x,y,z)
  near(p[2],z,.00024)
  a,_,_,_=l.ray_cast((xc+sign*1.283,y,z+.18),(0.,0.,-1.),.19)
  assert a and .0001<(a[2]-z)<.016,(i,a,z)
  rr.append(p[2])
 near(float(np.mean(np.diff(rr))),3.72/22.)
 log('STAIR',len(rr),'treads, two flights, labels above risers, step',round(1000*3.72/22.,2),'mm')
def check_master():
 step(5)
 for o in meshes:
  if o.hide_render:continue
  a,b=bbox(o);bay=roots[rooms.index(o['模组'])]
  verify(a[1]>-7.75 and b[1]<6.4 and a[2]>-1. and b[2]<5. and max(abs(a[0]-bay.location.x),abs(b[0]-bay.location.x))<4.65,'detached',o.name,a,b)
 default={k:master[k]for k in master.keys()if isinstance(master[k],float)}
 body=one('203 · 投影幕布');hem=one('203 · 卷幕下缘');image=one('203 · 课件')
 lights=[o for o in s.objects if o.type=='LIGHT'and o.get('分层')=='light']
 assert len(lights)==36
 # The separate daylight fills simulate the sky through the windows.
 lights=[o for o in lights if o.data.animation_data and len(o.data.animation_data.drivers)>0]
 assert len(lights)==32,len(lights)
 start={o:o.data.energy for o in lights}
 for i in range(21):
  t=i/20.
  for row in default:master[row]=t*(90. if '开启'in row else 80. if '转速'in row else 100.)
  master.update_tag();step(5)
  for o in meshes:
   action=o.get('动作')
   if action=='门扇':near(o.rotation_euler.z,math.radians(t*90)*o['转向'])
   if action=='平移':near(o.location.y,1.584-o['左右']*o['水平行程']*(.5+t),.00013)
   if action=='布帘':near(o.data.shape_keys.key_blocks['合帘'].value,t)
   if action=='旋转':near(o.rotation_euler[o['转轴']],-4*math.tau*80*t*o['相对转速']/(60*s.render.fps))
  for o in lights:
   near(o.data.energy,start[o]*t,.002)
   assert not o.hide_render
  near(body.scale.z,.001+.999*t)
  near(image.scale.x,1. if t>=.998 else .0001)
  low=bbox(body)[0][2]
  verify(abs(low-hem.location.z)<.055,'separated hem',t,low,hem.location.z)
 sweep_value(master,default);step(5)
 log('CONTROL',len(default),'sliders, 21 positions each. full control restored')
 for i in range(5):
  sweep_value(desk,{'00':0,'01':1.38,'02':112.,'03':1.6,'04':1,'05':0,'06':0,'07':i,'08':1})
  step(1)
  near(state['angle'],112.);near(state['service'],1.6)
  a={o['模组']for o in meshes if not o.hide_render}
  assert a==(set(rooms)if not i else {['','西梯','204','203','202'][i]})
  assert not any(not o.hide_render and o.get('分层')in('window','label','lining','back')for o in meshes)
 sweep_value(desk,{'00':1});step(1)
 log('SOLO','all four modules separated, optional walls and labels checked')
if '--clearance'not in sys.argv:
 if '--manual'not in sys.argv:check_poses()
 check_stair();check_master()
 for fc in all_drivers:assert fc.driver.is_simple_expression and fc.driver.is_valid and fc.is_valid
if '--skip-clearance'not in sys.argv:
 src=Path(__file__).resolve().parent/'clearance.py'
 exec(compile(src.read_text(encoding='utf8'),str(src),'exec'),globals())
assert not bpy.app.autoexec_fail
log('COMPLETE',len(issue_list),'issues')
if strict:assert not issue_list
