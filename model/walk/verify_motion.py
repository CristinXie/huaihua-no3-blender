# SPDX-License-Identifier: GPL-3.0-or-later
"""Read back every camera transform and compare the path to actual nearby meshes."""
from pathlib import Path
import sys,bpy,numpy as np,math,time
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from route import *
s=bpy.context.scene;s.frame_set(1)
assert not bpy.utils.blend_paths(absolute=True)
assert len(bpy.data.scenes)==1 and len(s.timeline_markers)==len(takes)
assert s.frame_end==total and s.render.fps==FPS
fans=[o for o in s.objects if '转速（转/分）'in o]
assert len(fans)==12
for f in fans:
 assert len(f.data.polygons)==21 and not f.data.validate()
for m in bpy.data.meshes:
 assert len(m.vertices)>0 and len(m.polygons)>0 and not m.validate(),m.name
assert all(a.camera.get('镜头')==shot(a.frame).key for a in s.timeline_markers)
sun=next(o for o in s.objects if o.type=='LIGHT'and o.data.type=='SUN')
real=np.empty((total,3));axis=np.empty((total,3))
for n in range(1,total+1):
 t=shot(n)
 s.frame_set(n)
 cam=s.camera;v=t.sample(n);p=cam.matrix_world.translation
 assert cam.get('镜头')==t.key,(n,cam.name)
 assert (Vector(v[:3])-p).length<.00008,(n,cam.name,p,v)
 assert abs(s.view_settings.exposure-t.ev)<.0001
 assert abs(sun.data.energy-(4.15 if n<night else .059))<.0003,(n,sun.data.energy)
 actual=(cam.matrix_world.to_quaternion()@Vector((0,0,-1))).normalized()
 th=math.radians(v[3]);tilt=math.radians(v[4])
 aim=Vector((math.sin(th)*math.cos(tilt),math.cos(th)*math.cos(tilt),math.sin(tilt)))
 assert (actual-aim).length<1e-5
 if t.dof:assert abs(cam.data.dof.focus_distance-v[5])<.0002
 real[n-1]=p[:];axis[n-1]=actual[:]
 if n==t.last:print('READBACK',t.key,n,flush=True)
s.frame_set(1)
def make_bvh(o):
 m=o.data;v=np.empty(len(m.vertices)*3,dtype=np.float32)
 m.vertices.foreach_get('co',v);v=v.reshape(-1,3)
 v=v@np.asarray(o.matrix_world.to_3x3()).T+np.asarray(o.matrix_world.translation)
 return BVHTree.FromPolygons(v.tolist(),[p.vertices[:]for p in m.polygons])
boxes=[]
for o in s.objects:
 if o.type!='MESH' or o in fans:continue
 q=np.array([(o.matrix_world@Vector(p))[:]for p in o.bound_box])
 a=q.min(0);b=q.max(0)
 if a[2]>12.8 or b[2]<2.9 or b[1]<89. or b[0]<-85 or a[1]>165 or a[0]>-32:continue
 boxes.append((o,a,b))
b0=np.asarray([a for o,a,b in boxes]);b1=np.asarray([b for o,a,b in boxes])
cache={}
def nearby(v,d):
 sel=np.nonzero(np.all((b0<=v+d)&(b1>=v-d),axis=1))[0]
 for i in sel:
  ob=boxes[i][0]
  if ob not in cache:cache[ob]=make_bvh(ob)
  yield ob,cache[ob]
gaps=[];touch=[];hazards=[]
for k in takes:
 near=(2.,'',0);front=(2.,'',0);body=(2.,'',0)
 moving=k.key in ('enter','stairs','corridor')
 for n in range(k.first,k.last+1):
  pos=real[n-1];p=Vector(pos);q=Vector(axis[n-1])
  for ob,bvh in nearby(pos,.65):
   v,no,i,d=bvh.find_nearest(p,.65)
   if d is None:continue
   near=min(near,(d,ob.name,n));gaps.append((n,d,ob.name))
   if d<.147:touch.append((n,d,ob.name))
   v,no,i,d=bvh.ray_cast(p,q,.576)
   if d is not None:
    front=min(front,(d,ob.name,n))
    if d<.197:hazards.append((n,d,ob.name))
  if moving:
   for j in (.337,.72,1.137):
    lower=pos-np.array((0,0,j));p0=Vector(lower)
    for ob,bvh in nearby(lower,.411):
     v,no,i,d=bvh.find_nearest(p0,.411)
     if d is not None:body=min(body,(d,ob.name,n))
 def text(x):return (round(x[0],3),x[1][:28],x[2])
 print('CLEARANCE',k.key,'eye',text(near),'forward',text(front),'body',text(body),flush=True)
print('ISSUES EYE',len(touch),touch[0:4],flush=True);print('ISSUES AIM',len(hazards),hazards[:4],flush=True)
print('NEAREST',sorted(gaps,key=lambda x:x[1])[:4],flush=True)
assert not touch and not hazards
print('CAMERA CHECK PASSED',total,'frames',len(fans),'fans',len(bpy.data.meshes),'meshes')
