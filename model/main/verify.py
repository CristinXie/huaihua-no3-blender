# SPDX-License-Identifier: GPL-3.0-or-later
"""Reopen the integrated .blend without automatic script execution and verify
all embedded cameras, dependencies, meshes, drivers and layer switches."""
import sys,bpy,numpy as np,math,hashlib,json,itertools
from pathlib import Path
from collections import Counter
def log(*a):print('NATIVE',*a,flush=True)
def one(sc,s):
 z=[o for o in sc.objects if o.name.startswith(s)]
 assert len(z)==1,(s,len(z));return z[0]
def refresh(sc,n=None):
 if bpy.context.scene!=sc:bpy.context.window.scene=sc
 if n is None:n=sc.frame_current
 sc.frame_set(n)
 bpy.context.view_layer.update()
def near(a,b,eps=.000125):assert abs(a-b)<eps,(a,b)
def setc(c,**fields):
 for i,value in fields.items():
  key=next(o for o in c.keys()if o.startswith(i[1:]))
  c[key]=float(value)
 c.update_tag()
def numbers(obj):return [x for x in obj.keys() if x[:2].isdigit()]
D=bpy.data;C=bpy.context
log('FILE',D.filepath)
assert len(D.scenes)in(5,6)
extra=int(len(D.scenes)==6)
scenes=sorted(D.scenes,key=lambda s:s.name)
if extra:
 route=scenes.pop()
 assert route.name.startswith('06  ') and len(route.timeline_markers)==16
 assert route.frame_start==1001 and route.frame_end==2536 and route.frame_current==1001
 assert route.camera.get('view_id')=='classchange'
 assert D.texts.get('12 · 课间连续步行') and route['说明文本']=='12 · 课间连续步行'
 assert len(numbers(one(route,'00   课间步行')))==5
primary,stack,four,section,walk=scenes
assert C.scene==primary and C.scene.frame_current==8
assert [s.name[:2]for s in scenes]==['01','02','03','04','05']
assert not bpy.utils.blend_paths(absolute=True)and not bpy.app.autoexec_fail
assert not D.libraries and not D.fonts and not any(t.use_module for t in D.texts)
assert not [q for q in D.images if q.source=='FILE' and not q.packed_file]
log('TEXT',[(q.name,len(q.lines))for q in D.texts])
for text in D.texts:
 assert len(text.lines)>0 and not text.library and not text.filepath,(text.name,text.filepath)
totals=Counter()
number=len(primary.timeline_markers)
assert number in (87,100,118,188,190)
if number>=100:
 assert D.texts.get('08 · 地理课堂与教具')
 assert (f'全 {number+48} 个'if not extra else f'全 {number+49} 台')in D.texts['00 · 打开前先读我'].as_string()
 assert '100     沿东翼往回走'in D.texts['01 · 机位目录'].as_string()
 assert len(numbers(one(primary,'00   东翼地理课操作台')))==10
if number>=118:
 assert D.texts.get('09 · 普通教室与报告厅')
 assert '118     图书馆'in D.texts['01 · 机位目录'].as_string()
 assert len(numbers(one(primary,'00   学术报告厅操作台')))==6
 assert len(numbers(one(primary,'00   普通教室操作台')))==6
 assert sum('普通教室'in o and '门位'in o for o in primary.objects)==102
 assert sum('报告厅座面'in o for o in primary.objects)==144
if number>=188:
 assert D.texts.get('10 · 入座与逐席编辑') and D.texts.get('11 · 301 与走廊自习桌')
 assert len(numbers(one(primary,'00   入座视角')))==7
 assert len(numbers(one(primary,'00   301 语文课堂')))==(9 if number==190 else 4)
 assert sum(o.get('座位部件')=='课桌'for o in primary.objects)==3080
 assert sum(o.get('座位部件')=='座椅'for o in primary.objects)==3080
 assert sum(o.get('座位部件')=='校服'for o in primary.objects)==25
 assert all(x in D.texts['01 · 机位目录'].as_string()for x in ['120     入座','125     301','301     301','611     611'])
for i,(s,count,fr,act) in enumerate(zip(scenes,(number,17,16,5,10),(8,2,1,1,1),('00   二层课堂','00   主楼分层','00   拆解',None,None))):
 assert s.frame_current==fr and s.frame_start==1 and s.render.fps==24,(s.name,s.frame_current,s.frame_start,s.render.fps)
 assert s.render.engine=='CYCLES' and s.render.filepath.startswith('//renders/'),s.name
 assert D.texts.get(s['说明文本']),(s.name,s['说明文本'])
 assert len(s.timeline_markers)==count
 assert len({k.frame for k in s.timeline_markers})==count
 assert len({k.camera for k in s.timeline_markers})==count
 refresh(s,fr)
 active=C.view_layer.objects.active
 log('SCENE',s.name,'objects',len(s.objects),'cameras',count,fr,s.camera.name,'active',active and active.name)
 if act:assert active and active==one(s,act)and active.select_get(),(s.name,active and active.name,active and active.select_get())
 for q in s.timeline_markers:
  refresh(s,q.frame)
  assert s.camera==q.camera and s.camera.name in s.objects and s.camera.type=='CAMERA',(s.name,q.frame,s.camera.name,q.camera.name)
  assert all(np.isfinite(v)for row in s.camera.matrix_world for v in row)
  assert not s.camera.hide_viewport and math.isfinite(s.view_settings.exposure)
  assert s.camera.data.clip_end>s.camera.data.clip_start>0
  totals['cameras']+=1
 for o in s.objects:
  if o.type=='MESH':
   assert len(o.material_slots) and all(p.material for p in o.material_slots),o.name
   totals['drawn']+=len(o.data.polygons)
   totals['mesh_objects']+=1
 refresh(s,fr)
for m in D.meshes:
 assert len(m.vertices)>0 and len(m.polygons)>0 and len(m.materials)>0 and all(m.materials),m.name
 v=np.empty(len(m.vertices)*3,np.float32);m.vertices.foreach_get('co',v);assert np.isfinite(v).all(),m.name
 a=np.empty(len(m.polygons),'i');m.polygons.foreach_get('material_index',a)
 assert a.min()>=0 and a.max()<len(m.materials),(m.name,len(m.materials),a.max())
 assert not m.validate(verbose=False),m.name
 totals['verts']+=len(m.vertices);totals['faces']+=len(m.polygons)
log('MESH',len(D.meshes),totals)
pools=[D.objects,D.meshes,D.lights,D.cameras,D.shape_keys,D.collections,D.materials,D.worlds,D.scenes]
driveids=[o for pool in pools for o in pool]+[m.node_tree for group in (D.materials,D.lights,D.worlds,D.scenes)for m in group if m.node_tree]
for o in driveids:
 if not getattr(o,'animation_data',None):continue
 for fc in o.animation_data.drivers:
  drv=fc.driver
  assert drv.is_simple_expression and drv.is_valid and fc.is_valid,(o.name,fc.data_path,drv.expression)
  for var in drv.variables:
   assert var.targets[0].id is not None,(o.name,fc.data_path)
   if var.type=='SINGLE_PROP':var.targets[0].id.path_resolve(var.targets[0].data_path)
  totals['drivers']+=1
log('DRIVE',totals['drivers'])
assert totals['drivers']>=1652
refresh(stack,2)
handle=one(stack,'00   主楼分层');state=one(stack,'02   当前展示')
assert len(numbers(handle))==9
marks=[o for o in stack.objects if '平面注记'in o]
assert len(marks)==2
members=[o for o in stack.objects if '展示组'in o]
fixed={o['楼层序号']:o for o in members if o['展示组']=='固定'}
assert set(fixed)==set(range(1,8))
orig={}
def check_view(n,a,b,g,r,low,lbl,tow,annotation):
 assert a<=b
 for prop,z in zip(['gap','offset','low','labels','tower'],[g,r,low,lbl,tow]):near(state[prop],z)
 assert round(min(state['first'],state['last']))==a and round(max(state['first'],state['last']))==b
 for o in marks:assert (not o.hide_render)==(not o.hide_viewport)==annotation,(o.name,n,annotation)
 copies=0
 for o in members:
  j=o['楼层序号'];kind=o['展示组']
  seen=a<=j<=b
  if kind=='铭牌':seen=seen and g>=3 and bool(lbl)
  if kind=='切边'and g<.01 and a!=b:seen=False
  if kind.startswith('整'):seen=seen and not low
  if kind.startswith('低'):seen=seen and bool(low)
  if '塔'in kind:seen=seen and bool(tow)
  assert (not o.hide_render)==(not o.hide_viewport)==seen,(o.name,n,seen,o.hide_render,o.hide_viewport)
  if n==1:orig[o]=tuple(o.location)
  near(o.location[0],orig[o][0]);near(o.location[1],orig[o][1]+r*(j-a));near(o.location[2],orig[o][2]+g*(j-a))
  if seen and o.instance_collection:
   assert len(o.instance_collection.objects)
   copies+=len(o.instance_collection.objects)
 totals['displays']+=1
 assert copies>0
 if n in [1,2,3,14,15]:log('PLATE',n,a,b,g,r,'sources',copies,'notes',annotation)
for n in range(1,18):
 refresh(stack,n)
 a,b,g,r,low,lbl,tow=1,7,0,0,0,0,1
 if n==2:g,r,lbl=9.65,6.17,1
 if 3<=n<=7:a=b=2;low=1;tow=int(n!=5)
 if 8<=n<=14:a=b=n-7;low=int(n!=14)
 if n==15:g,r,b,low,lbl=11.46,10.94,2,1,1
 if n==16:g,r,b,lbl=6.04,3.479,3,1
 if n==17:b=2
 check_view(n,a,b,g,r,low,lbl,tow,n==3)
refresh(stack,3)
setc(handle,p08=0);refresh(stack);check_view(30,2,2,0,0,1,0,1,False)
setc(handle,p08=1);refresh(stack);check_view(31,2,2,0,0,1,0,1,True)
setc(handle,p00=0)
for i,(a,b)in enumerate(itertools.product(range(1,8),repeat=2)):
 g=(0.,1.52,3.,9.65,15.)[i%5];r=(0.,6.17,16.)[i%3];low=(i//2)%2;lbl=(i//5)%2;tow=i%2
 setc(handle,p01=g,p02=r,p03=a,p04=b,p05=low,p06=lbl,p07=tow)
 refresh(stack,2)
 check_view(32+i,min(a,b),max(a,b),g,r,low,lbl,tow,False)
 assert math.isfinite(stack.camera.data.ortho_scale) and stack.camera.data.ortho_scale>0.
setc(handle,p00=1,p01=9.65,p02=6.17,p03=1,p04=7,p05=0,p06=1,p07=1)
refresh(stack,2)
check_view(82,1,7,9.65,6.17,0,1,1,False)
refresh(primary,8)
assert primary.camera['view_id']=='inside'
assert not bpy.app.autoexec_fail
log('INTEGRATED PASS',len(D.objects),len(D.meshes),len(D.materials),dict(totals))
