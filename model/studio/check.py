# SPDX-License-Identifier: GPL-3.0-or-later
"""Reopen the saved studio without script permissions. Test the controls, 10 paired
cameras, and sweep moving surfaces against the real mesh geometry in world metres."""
import bpy, os, sys, json, itertools, numpy as np, math, re
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from collections import Counter,defaultdict
from pathlib import Path
c=bpy.context
s=c.scene
argv=sys.argv
strict='--strict'in argv
def say(*items):print('REVIEW',*items,flush=True)
say('FILE',bpy.data.filepath,len(s.objects),s.frame_current,'fps',s.render.fps)
def pick(prefix):
 v=[o for o in s.objects if o.name.startswith(prefix)]
 if len(v)!=1:raise ValueError((prefix,[o.name for o in v]))
 return v[0]
def goto(n):
 s.frame_set(n);c.view_layer.update()
master=pick('00   二层课堂操作台')
assert master==c.view_layer.objects.active
assert c.scene.camera.name[:2]=='08'
assert not bpy.data.fonts and not bpy.data.libraries and not bpy.utils.blend_paths(absolute=True)
assert not bpy.app.autoexec_fail,bpy.app.autoexec_fail_message
assert not any(t.use_module for t in bpy.data.texts)
assert len(master.keys())==18
assert len(s.timeline_markers)in (75,87,100,118)
assert len(bpy.data.scenes)==2
default={k:master[k]for k in master.keys()}
drivers=[]
for datablocks in [bpy.data.objects,bpy.data.lights,bpy.data.shape_keys]:
 for ob in datablocks:
  a=ob.animation_data
  if a:drivers.extend(a.drivers)
assert len(drivers)>=70
for n in range(1,len(s.timeline_markers)+1):
 goto(n);o=s.camera
 assert int(o.name.split()[0])==n and abs(s.view_settings.exposure-o['exposure'])<1.e-4
 for f in drivers:
  assert f.driver.is_simple_expression and f.driver.is_valid and f.is_valid,(n,f.data_path,f.driver.expression)
say('CAMERAS',s.frame_end,'DRIVERS',len(drivers),'autoexec',c.preferences.filepaths.use_scripts_auto_execute,'failed',bpy.app.autoexec_fail)
parts=[o for o in s.objects if '动作'in o]
summary=Counter(o['动作']for o in parts)
say('MOVING',summary)
for k,num in [('布帘',12),('旋转',20),('平移',4),('下拉',2),('门扇',6),('投影',1)]:assert summary[k]==num
wing=next(q for q in s.collection.children if q.name.startswith('01   教学楼'))
floor2=next(q for q in wing.children if q.name.startswith('A02'))
extras=next(q for q in s.collection.children if q.name.startswith('15   课堂操作'))
allmesh=[o for o in itertools.chain(floor2.all_objects,extras.all_objects)if o.type=='MESH']
def box(o):
 m=o.matrix_world.copy()
 data=np.asarray([(m@Vector(pt))[:]for pt in o.bound_box])
 return data.min(axis=0),data.max(axis=0)
def touches(b,c,m=.00005):
 return (np.minimum(b[1],c[1])-np.maximum(b[0],c[0])>m).all()
def tree(o,filter=None,mask=None,mirror=False):
 m=o.matrix_world
 if mirror:
  ev=o.evaluated_get(c.evaluated_depsgraph_get())
  mesh=ev.data
 else:mesh=o.data
 vs=np.empty((len(mesh.vertices),3),dtype='f')
 mesh.vertices.foreach_get('co',vs.ravel())
 vs=vs@np.asarray(m.to_3x3()).T+np.asarray(m.translation)
 mesh.calc_loop_triangles();tri=np.empty((len(mesh.loop_triangles),3),dtype=np.int32)
 mesh.loop_triangles.foreach_get('vertices',tri.ravel())
 if filter is not None:
  v=filter(vs)
  tri=tri[v[tri].all(axis=1)]
 if mask is not None:
  a,b=mask;good=np.logical_and((vs>=a).all(axis=1),(vs<=b).all(axis=1))
  tri=tri[good[tri].any(axis=1)]
 if not len(tri):return
 ids,inverse=np.unique(tri.ravel(),return_inverse=True)
 return BVHTree.FromPolygons(vs[ids].tolist(),inverse.reshape(-1,3).tolist(),all_triangles=True)
def hits(b,m):return len(b.overlap(m)) if b and m else 0
def changed(q):
 for k in master.keys():
  if k.startswith('00  '):master[k]=0.
  elif '顶灯'in k:master[k]=q*100
  elif '壁扇'in k:master[k]=q*180
  elif '开启'in k:master[k]=q*90
  elif '转速' in k:master[k]=q*60
  else:master[k]=q*100
 master.update_tag()
 goto(12)
def rounded(vv,d=3):return tuple(round(float(x),d)for x in vv)
board=[o for o in parts if o['动作']=='平移']
fabric=[o for o in parts if o['动作']=='布帘']
rotors=[o for o in parts if o['动作']=='旋转']
hinges=[o for o in parts if o['动作']=='门扇']
proj=pick('203 · 课件  /  松间明月');surface=pick('203 · 投影幕布');weight=pick('203 · 卷幕下缘')
lights=[o for o in s.objects if o.type=='LIGHT'and o.data.animation_data and any(t.targets[0].id==master for z in o.data.animation_data.drivers for t in z.driver.variables)]
initial={o.name:o.data.energy for o in lights}
assert len(lights)>25
changed(0)
stationary=[x for x in allmesh if x.get('动作','固定')=='固定']
bb={o:box(o)for o in stationary}
cache={};issues=defaultdict(list)
def stationary_tree(o):
 if o not in cache:cache[o]=tree(o)
 return cache[o]
def test(o,t,bo,skip=()):
 for ob in stationary:
  if any(s in ob.name for s in skip)or not touches(bb[ob],bo):continue
  mesh=stationary_tree(ob)
  n=hits(t,mesh)
  if n:issues[(o.name,ob.name)].append((round(q,3),n))
for iq in range(21):
 q=iq/20.
 changed(q)
 for o in lights:assert abs(o.data.energy-initial[o.name]*q)<1.e-3
 for o in hinges:assert abs(math.degrees(o.rotation_euler.z)-q*90*o['转向'])<.0001
 for o in rotors:
  axis=o['转轴'];target_speed=(180 if '壁扇'in o.name else 60)*q*o['相对转速']
  assert abs(o.rotation_euler[axis]+11*math.tau*target_speed/(60*s.render.fps))<.0001
 def testgroup(obs,pred=None,isFabric=False,skip=()):
  meshes=[];b=[]
  for o in obs:
   if isFabric:
    val=o.data.shape_keys.key_blocks['合帘'].value;assert abs(val-q)<.0001,(o.name,q,val)
   else:
    if o['动作']=='平移':
     want=158.73-o['左右']*o['水平行程']*(.5+q)
     assert abs(o.location.y-want)<.0002,(o.name,q,o.location.y,want)
   m=tree(o,filter=pred,mirror=isFabric);meshes.append(m)
   bo=box(o)
   if isFabric:bo[1][2]=min(bo[1][2],9.408)
   b.append(bo);test(o,m,bo,skip)
  for i,j in itertools.combinations(range(len(obs)),2):
   if touches(b[i],b[j]):
    n=hits(meshes[i],meshes[j])
    if n:issues[(obs[i].name,obs[j].name)].append((round(q,3),n))
 testgroup(board)
 if iq%2==0:
  testgroup(fabric,lambda v:v[:,2]<9.405,True)
  testgroup([surface,weight],skip=('卷幕机壳',))
 assert abs(surface.scale.z-(.001+.999*q))<.00001
 assert abs(proj.scale.x-(1. if q>=.998 else .0001))<.00005
 if iq in (0,5,10,15,20):say('SWEEP',q,'amplitude',round(board[0].location.y,4),'drape',round(fabric[0].data.shape_keys.key_blocks['合帘'].value,4),'roll',round(weight.location.z,4),'lamps',round(sum(l.data.energy for l in lights),2))
for k,events in issues.items():say('TOUCH',k,len(events),events[:2],events[-1])
say('OVERLAP COUNT',len(issues))
for k in master.keys():master[k]=default[k]
master.update_tag()
goto(8)
# A 6 cm test sphere around the camera eye. For the specific closed door
# angle it is intentional that the sight line hits the door itself.
def camcheck():
 for n in [8,9,10,12,13,29,39,40,41,42,43,45,47,48,49]+list(range(66,76)):
  goto(n)
  cam=s.camera;eye=cam.location
  a=np.asarray(eye);aim=cam.matrix_world.to_quaternion()@Vector((0,0,-1))
  nearby=(a-.85,a+.85)
  target=(np.minimum(a,a+2.4*np.asarray(aim))-.035,np.maximum(a,a+2.4*np.asarray(aim))+.035)
  nearest=(5.1,'');first=(3.1,'')
  for ob in allmesh:
   bounds=bb.get(ob)
   if bounds is None:bounds=box(ob)
   if not touches(bounds,nearby)and not touches(bounds,target):continue
   mesh=stationary_tree(ob)if ob in bb else tree(ob,mirror=ob in fabric)
   if not mesh:continue
   if touches(bounds,nearby):
    v,normal,idx,d=mesh.find_nearest(eye)
    if v and d<nearest[0]:nearest=(d,ob.name)
   if touches(bounds,target):
    v,normal,idx,d=mesh.ray_cast(eye,aim,2.4)
    if v and d<first[0]:first=(d,ob.name)
  say('CAM',n,'eye',round(nearest[0],3),nearest[1][:22],'aim',round(first[0],3),first[1][:22])
  assert nearest[0]>.051 and first[0]>.17,(n,nearest,first)
camcheck()
if strict:assert not issues,issues.keys()
assert not bpy.app.autoexec_fail
say('COMPLETE',len(drivers),'drivers',len(allmesh),'objects in test set','sweep warnings',len(issues))
