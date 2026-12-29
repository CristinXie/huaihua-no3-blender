# SPDX-License-Identifier: GPL-3.0-or-later
"""Read the classroom edition with Blender automatic script execution disabled.
Validate its scene, 55 room numbers, 3,080 editable seats, grouped bookbags,
closed/open door poses, camera markers and simple drivers. No file is resaved."""
from pathlib import Path
from math import radians,degrees,hypot
from mathutils import Vector
import argparse,bpy,collections,csv,math,sys,time,numpy as np
args=sys.argv[sys.argv.index('--')+1:]if'--'in sys.argv else[]
tic=time.monotonic()
def opt(k,f):return args[args.index(k)+1]if k in args else f
def log(*a):print('SEATQA',round(time.monotonic()-tic,2),*a,flush=True)
d=bpy.data;c=bpy.context
s=c.scene
campus=len(d.scenes)>1
fixture301=any(m.frame==125 for m in s.timeline_markers)
allrooms={f*100+i for f in range(2,7)for i in range(1,12)}
special={202,203,204,210}
def one(p,items=None):
 hits=[o for o in (items if items is not None else s.objects)if o.name.startswith(p)]
 assert len(hits)==1,(p,len(hits))
 return hits[0]
def touch(*objects):
 for o in objects:o.update_tag()
 s.frame_set(s.frame_current);c.view_layer.update()
def inspect_drivers():
 pools=[d.objects,d.meshes,d.lights,d.cameras,d.shape_keys,d.collections,d.materials,d.worlds,d.scenes]
 ids=[o for p in pools for o in p]+[m.node_tree for p in (d.materials,d.lights,d.worlds,d.scenes) for m in p if m.node_tree]
 n=0
 for o in ids:
  if not getattr(o,'animation_data',None):continue
  for fc in o.animation_data.drivers:
   drv=fc.driver
   assert drv.is_simple_expression and drv.is_valid and fc.is_valid,(o.name,fc.data_path,drv.expression)
   for v in drv.variables:
    assert v.targets[0].id is not None,(o.name,fc.data_path)
    if v.type=='SINGLE_PROP':v.targets[0].id.path_resolve(v.targets[0].data_path)
   n+=1
 log('DRIVERS',n);assert n>=200,n
def inspect_health():
 assert not bpy.utils.blend_paths(absolute=True)and not d.libraries and not d.fonts
 assert not bpy.app.autoexec_fail and not any(t.use_module for t in d.texts)
 assert s.frame_current==(8 if len(d.scenes)in(5,6) else 204) and s.camera['view_id'] in ('class204','inside')
 assert c.view_layer.objects.active.name.startswith('00   二层课堂操作台')
 assert not [i for i in d.images if i.source=='FILE'and not i.packed_file]
 assert len(d.texts)>=(6 if fixture301 else 5) and all(len(t.lines)>0 for t in d.texts),[(t.name,len(t.lines))for t in d.texts]
 if not campus:assert not [col.name for col in d.collections if not col.objects and not col.children]
 assert not [o.name for o in s.objects if o.type=='MESH'and (not o.data or not o.data.materials or any(not k.material for k in o.material_slots))]
 n=0
 for m in d.meshes:
  assert len(m.vertices)and len(m.polygons)and len(m.materials)and all(m.materials),m.name
  v=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',v);assert np.isfinite(v).all(),m.name
  b=np.empty(len(m.polygons),'i');m.polygons.foreach_get('material_index',b);assert 0<=b.min()and b.max()<len(m.materials)
  assert not m.validate(verbose=False),m.name
  n+=len(v)//3
 if not campus:assert len([o for o in s.objects if o.name.startswith('北窗外 · 树荫')])==13
 log('HEALTH',len(d.objects),len(d.meshes),n,len(d.texts))
def inspect_markers():
 markers={m.frame:m.camera for m in s.timeline_markers}
 assert len(markers)==len(s.timeline_markers)==(178 if campus else 134)+(12 if 135 in markers else 10 if fixture301 else 0)
 assert all(markers[no]['房号']==no and markers[no]['课堂'] and markers[no]['对应层']==no//100 for no in allrooms)
 assert not any(k in markers for k in ([212,500]if campus else[14,59,109,212,500]))
 assert len(set(o['view_id']for o in markers.values()))==len(markers)
 assert all(k in markers for k in (1,2,7,8,9,10,11,12,13,29,39,42,43,44,45,46,47,48,49,57,58,60,61,62,63,*range(66,109)))
 for no,o in sorted(markers.items()):
  s.frame_set(no)
  assert s.camera==o,(no,o.name,s.camera.name)
  assert abs(s.view_settings.exposure-o['exposure'])<.0001,(no,s.view_settings.exposure,o['exposure'])
  assert np.isfinite(np.array(o.matrix_world)).all()
  if no not in allrooms:continue
  desk=s.objects[f'{no} 课桌 02']
  rear=s.objects[f'{no} 课桌 01'];front=s.objects[f'{no} 课桌 49']
  forward=(front.location-rear.location).normalized()
  aim=o.matrix_world.to_quaternion()@Vector((0,0,-1))
  assert aim.dot(forward)>.7 and .89<o.location.z-desk.location.z<2.1,(no,o.name)
  assert (o.location-rear.location).dot(forward)<-.245,(no,o.name)
 log('CAMERAS',len(markers),len(allrooms))
 s.frame_set(204)
 return markers
def inspect_positions(markers):
 seat=collections.defaultdict(dict);allitems=collections.Counter()
 parents=collections.defaultdict(set);members=collections.defaultdict(list)
 for col in s.collection.children_recursive:
  for ob in col.objects:members[ob].append(col)
 for q in s.objects:
  if q.parent:parents[q.parent].add(q)
 for o in s.objects:
  if '座位部件'not in o:continue
  room,index,kind=o['教室'],o['席号'],o['座位部件']
  assert room in allrooms and 1<=index<=56
  group=seat[(room,index)]
  assert kind not in group and len(members[o])==1,(o.name,kind)
  group[kind]=o;allitems[kind]+=1
 assert len(seat)==3080 and allitems['课桌']==3080 and allitems['座椅']==3080 and allitems['桌面']>2450 and allitems['书包']==45,allitems
 seat_records=[];span=[]
 for no in sorted(allrooms):
  room=one(str(no)+'   逐席编辑',d.collections)
  assert len([r for r in room.children if r.name.startswith(f'{no}  第 ')])==7
  # Basis directions as the pupil looks toward the board.
  xvec,yvec=(Vector((-1.,0.,0.)),Vector((0.,-1.,0.))) if no%100>=9 else (Vector((0.,-1.,0.)),Vector((1.,0.,0.)))
  z0=6.4+3.72*(no//100-2)
  ground=.003 if no==210 else .002 if no%100>=9 else 0.
  for k in range(1,57):
   group=seat[(no,k)];desk=group['课桌'];ch=group['座椅']
   row,col=divmod(k-1,8)
   assert desk.parent is None and desk.name==f'{no} 课桌 {k:02d}'and ch.name==f'{no} 座位 {k:02d}'
   assert members[desk][0].name.startswith(f'{no}  第 {row+1} 排 ')
   assert abs(desk.location.z-z0-ground)<.0004,(no,k,desk.location)
   assert abs(min(z[2]for z in desk.bound_box))<.00005
   assert (desk.matrix_world.to_quaternion()@Vector((0,1,0))).dot(yvec)>.997
   assert abs(ch.location.x)<.088 and -.43<ch.location.y<-.269,(ch.name,ch.location)
   assert abs(ch.matrix_world.translation.z-z0-ground)<.0004
   assert parents[desk]=={ob for role,ob in group.items()if role not in('课桌','校服')},(desk.name,[a.name for a in parents[desk]])
   for kind,child in group.items():
    if child==desk:continue
    assert child.parent==(ch if kind=='校服'else desk)and members[child][0]==members[desk][0]
    if kind=='桌面':
     assert child.location.length<.015
     assert .762<min(v[2]for v in child.bound_box)<.812,(no,k,child.name,min(v[2]for v in child.bound_box))
   if col:
    delta=desk.location-seat[(no,k-1)]['课桌'].location
    assert .625<delta.dot(xvec)<1.43,(no,k,delta.dot(xvec))
   if row:
    delta=desk.location-seat[(no,k-8)]['课桌'].location
    assert .762<delta.dot(yvec)<.926,(no,k,delta.dot(yvec))
    span.append(delta.dot(yvec))
   if '--csv'in args:
    style=room.name.split(' · ')[-1]
    seat_records.append([no//100,no,markers[no]['课堂'],f'{k:02d}',row+1,col+1,desk.name,ch.name,style,'有'if'桌面'in group else '','有'if'书包'in group else '','有'if'校服'in group else '',*['%.4f'%v for v in desk.location]])
 if fixture301:assert allitems['校服']==25
 log('PARTS',len(seat),dict(allitems),'pitch',round(min(span),4),round(max(span),4))
 if '--csv'in args:
  p=Path(opt('--csv',''))
  p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('w',newline='',encoding='utf-8-sig')as fp:
   writer=csv.writer(fp);writer.writerow(['楼层','示意房号与机位','示意课程','席号','排（从最后排起）','列（面向黑板从左起）','课桌物件','椅子物件','桌面颜色','桌面文具','书包','椅背校服','模型 X (m)','模型 Y (m)','模型 Z (m)'])
   writer.writerows(seat_records)
  log('CSV',len(seat_records),p)
 return seat
def inspect_parents(seat):
 # Move all 3,080 parents in one dependency graph update, using a different
 # offset per desk. Then move just one chair, verify the desk stays put.
 orig={o:o.matrix_world.translation.copy() for group in seat.values()for o in group.values()}
 def delta(n,k):return Vector((.15717+k*.0027,-.7243+n*.0006,.14726))
 for (n,k),group in seat.items():group['课桌'].location+=delta(n,k)
 c.view_layer.update()
 for (n,k),group in seat.items():
  for o in group.values():assert (o.matrix_world.translation-orig[o]-delta(n,k)).length<.00011,o.name
  group['课桌'].location=orig[group['课桌']]
 c.view_layer.update()
 for o,x in orig.items():assert (o.matrix_world.translation-x).length<.000071,o.name
 ch=seat[(204,21)]['座椅'];home=ch.location.copy();ch.location.y+=.027;c.view_layer.update()
 assert (ch.matrix_world.translation-orig[ch]).length>.0265
 assert (ch.parent.matrix_world.translation-orig[ch.parent]).length<.00004
 ch.location=home;c.view_layer.update()
 log('MOTION',len(seat),len(orig),'OK')
def inspect_doors():
 standard=one('00   普通教室操作台');west=one('00   二层课堂操作台');east=one('00   东翼地理课操作台')
 leafs=[o for o in s.objects if '普通教室'in o or o.get('动作')=='门扇'or o.get('教学部件')=='门扇']
 assert len(leafs)==110,len(leafs)
 assert collections.Counter(int(o.name[:3])for o in leafs)==collections.Counter({n:2 for n in allrooms})
 initial={obj:{k:obj[k] for k in obj.keys() if type(obj[k]) in (float,int)}for obj in (standard,west,east)}
 def dial(a,b):
  standard['00  联动']=1.;standard['01  指定楼层']=0.;standard['02  指定房间']=0.;standard['03  普通前门']=float(a);standard['04  普通后门']=float(b)
  for n in (202,203,204):
   west[f'{n}  前门开启']=float(a);west[f'{n}  后门开启']=float(b)
  east['04  教室前门']=float(a);east['05  教室后门']=float(b)
  touch(standard,west,east)
  for o in leafs:
   n=int(o.name[:3]);rot=(-90 if n%100>=9 else 0)+(a if '前门'in o.name else -b)
   assert abs(degrees(o.rotation_euler.z)-rot)<.00015,(o.name,rot,degrees(o.rotation_euler.z))
 for a,b in ((0,0),(31,65),(90,90),(90,0),(0,90)):dial(a,b)
 for ob,properties in initial.items():
  for key,value in properties.items():ob[key]=value
 touch(standard,west,east)
 log('DOORS',len(leafs),5*len(leafs))
inspect_health()
markers=inspect_markers()
seat=inspect_positions(markers)
inspect_parents(seat)
inspect_doors()
inspect_drivers()
log('PASS')
