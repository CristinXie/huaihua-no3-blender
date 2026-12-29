# SPDX-License-Identifier: GPL-3.0-or-later
"""Readback and motion clearance for the new return wing and terminal stairs.
The test is for the geometry in this exhibit, not the condition of any real site."""
import bpy,sys,math,numpy as np,itertools,collections
from mathutils import Vector
from mathutils.bvhtree import BVHTree as BVH
c=bpy.context;s=c.scene
strict='--strict'in sys.argv
def log(*a):print('ROUTE',*a,flush=True)
hall=next(k for k in s.collection.children if k.name.startswith('01   教学楼'))
assert not bpy.utils.blend_paths(absolute=True) and not bpy.data.libraries and not bpy.data.fonts
assert not bpy.app.autoexec_fail and not any(t.use_module for t in bpy.data.texts)
assert len(s.timeline_markers)in (77,87,100,118),len(s.timeline_markers)
s.frame_set(8);c.view_layer.update()
objects=[]
for o in hall.all_objects:
 if o.type!='MESH' or o.hide_render:continue
 m=o.matrix_world
 if o.name.startswith('建模'):continue
 lo,hi=(np.array([(m@Vector(p))[:]for p in o.bound_box]).min(0),np.array([(m@Vector(p))[:]for p in o.bound_box]).max(0))
 if hi[1]<119. or lo[1]>164. or hi[2]<2. or lo[2]>29. or (lo[0]>-78. and hi[0]<4.):continue
 objects.append((o,lo,hi))
def aabb_tree(lo,hi):
 pp=list(itertools.product(*zip(lo,hi)))
 return BVH.FromPolygons(pp,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(7,3,2,6),(6,2,0,4)])
trees={}
def tree(o):
 if o in trees:return trees[o]
 mesh=o.data
 mesh.calc_loop_triangles()
 p=np.empty((len(mesh.vertices),3),'f')
 mesh.vertices.foreach_get('co',p.ravel())
 m=np.asarray(o.matrix_world)
 v=p@m[:3,:3].T+m[:3,3]
 tx=np.empty((len(mesh.loop_triangles),3),'i')
 mesh.loop_triangles.foreach_get('vertices',tx.ravel())
 trees[o]=BVH.FromPolygons(v.tolist(),tx.tolist(),all_triangles=True)
 return trees[o]
def rounded(x):return [round(float(k),4)for k in x]
errors=[];counts=collections.Counter()
def issue(k,detail,*a):
 errors.append((k,detail,a))
 if len(errors)<42:log('ISSUE',k,detail,*a)
def local(lo,hi):
 for o,a,b in objects:
  if b[0]<lo[0] or a[0]>hi[0] or b[1]<lo[1] or a[1]>hi[1] or b[2]<lo[2] or a[2]>hi[2]:continue
  yield o
def ray(pos,aim,dist):
 a=np.asarray(pos);b=a+np.asarray(aim)*dist
 nearest=(dist+.0001,None,None)
 for o in local(np.minimum(a,b)-.002,np.maximum(a,b)+.002):
  pt,_,idx,d=tree(o).ray_cast(Vector(pos),Vector(aim),dist)
  if pt and d<nearest[0]:nearest=(d,o.name,pt)
 return nearest
def check(k,name,x1,x2,y1,y2,z,t=1.925,f=.061):
 counts[k]+=1
 lo=np.array([min(x1,x2),min(y1,y2),z+f]);hi=np.array([max(x1,x2),max(y1,y2),z+t])
 body=aabb_tree(lo,hi)
 for o in local(lo,hi):
  coll=body.overlap(tree(o))
  if coll:
   pt=o.matrix_world@o.data.loop_triangles[coll[0][-1]].center
   issue(k,name,o.name,rounded(pt),rounded(lo),rounded(hi))
def tread(k,x,y,z):
 counts['surface']+=1
 d,name,pt=ray((x,y,z+.061),(0,0,-1),.1)
 if not pt or abs(pt[2]-z)>.0039:issue('tread',k,name,z,pt)
def routes():
 # The upper-floor south corridor and the path around the eastern corner.
 for f in range(1,7):
  z=2.32 if f==1 else 6.4+(f-2)*3.72
  h=4.08 if f==1 else 3.72
  steps=12 if f==1 else 11
  if f>1:
   shift=.089 if len(s.timeline_markers)>=118 or (f==2 and len(s.timeline_markers)>=100) else 0.
   check('wing',f,8.833-shift,9.645-shift,124.137,153.22,z)
   check('through',f,-89.211,18.206,152.418,153.121,z)
   for p in [151.923,151.657,151.444,151.301,151.146]:
    d,name,pt=ray((9.26,p,z+.183),(0,0,-1),.282)
    if not pt or abs(pt[2]-z)>.041:issue('threshold',f,p,name,pt)
    counts['threshold']+=1
  for sign in [-1,1]:
   x=-35.5+sign*(47.31+4.16+1.842)
   check('approach',(f,sign),x-1.433,x+1.471,152.617,155.104,z)
   check('landing',(f,sign),x-1.407,x+1.427,161.089,161.864,z+h/2)
   tread((f,sign,'platform'),x,161.485,z+h/2+.019)
   for j in [-1,1]:
    xx=x+j*1.093
    for i in range(steps):
     y=155.26+5.373*((i+.5)/steps if j<0 else 1.-(i+.5)/steps)
     height=z+.012+(i+1)*h/2/steps+(h/2 if j>0 else 0)
     key=(f,sign,j,i+1)
     tread(key,xx,y,height)
     check('step',key,xx-.341,xx+.341,y-.184,y+.184,height)
 check('reading','2F',-87.275,-86.654,145.981,152.834,6.4)
def views():
 for item in sorted(s.timeline_markers,key=lambda t:t.frame)[75:87] if len(s.timeline_markers)>=100 else sorted(s.timeline_markers,key=lambda t:t.frame)[-12:]:
  n=item.frame;s.frame_set(n);c.view_layer.update();cam=s.camera
  assert cam==item.camera and abs(cam['exposure']-s.view_settings.exposure)<.0001
  eye=cam.matrix_world.translation
  aim=cam.matrix_world.to_quaternion()@Vector((0,0,-1))
  dist,name,pt=ray(eye,aim,7.)
  nearest=(10.,'')
  for o in local(np.asarray(eye)-.57,np.asarray(eye)+.57):
   p,n1,i,d=tree(o).find_nearest(eye)
   if p and d<nearest[0]:nearest=(d,o.name)
  log('CAM',n,cam['view_id'],round(nearest[0],3),nearest[1][:14],round(dist,3),(name or '')[:14])
  if nearest[0]<.052 or dist<.193:issue('camera',n,cam.name,nearest,dist)
  counts['views']+=1
 s.frame_set(8)
 # Sweep a 43 ray vertical strip along the earlier joint between facade elements.
 pos=Vector((-79.793,152.633,8.006));v=Vector((-math.sin(math.radians(83.2)),-math.cos(math.radians(83.2)),0))
 for i in range(43):
  direction=(v+Vector((0,0,-.104+i*.0058))).normalized()
  dist,name,pt=ray(pos,direction,15.75)
  if not pt or abs(pt.x+91.02)>.38:issue('facade',i,name,pt)
  counts['joint']+=1
routes();views()
log('CHECKED',dict(counts),sum(counts.values()),'volumes, views and surfaces.','objects',len(trees),'issues',len(errors))
if strict:assert not errors,errors[:3]
