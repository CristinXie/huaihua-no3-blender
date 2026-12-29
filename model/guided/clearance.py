# SPDX-License-Identifier: GPL-3.0-or-later
"""Evaluate a head-and-torso envelope along the entire route. Both animated
door leaves are sampled as they turn. This checks virtual clearances only."""
import os,sys,math,time,bpy,numpy as np
from pathlib import Path
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from collections import defaultdict
here=Path(__file__).resolve().parent
if str(here) not in sys.path:sys.path.insert(0,str(here))
import pathway as p
d=bpy.data;c=bpy.context
tic=time.monotonic()
def out(*x):print('PATH',round(time.monotonic()-tic,2),*x,flush=True)
sc=next((a for a in d.scenes if a.name.startswith('06  ')),c.scene)
final=sc.name.startswith('06  ')
if c.scene!=sc:c.window.scene=sc
sc.frame_set(p.START if final else 204)
c.view_layer.update()
deps=c.evaluated_depsgraph_get()
nmesh=0
def moving(no):
 name=('随行 · '+str(no)+' 后门'if final else '204 · 活动门扇 · 后门'if no==204 else '301 · 后门 · 可开启')
 a=[o for o in sc.objects if o.name.startswith(name)]
 assert len(a)==1,(name,len(a));return a[0]
flaps={moving(204):7,moving(301):8}
doorpos={o:o.evaluated_get(deps).matrix_world.translation.copy()for o in flaps}
def tree(o,isleaf=False):
 m=o.evaluated_get(deps).data
 v=np.empty((len(m.vertices),3),'f')
 m.vertices.foreach_get('co',v.ravel());m.calc_loop_triangles()
 t=np.empty((len(m.loop_triangles),3),'i');m.loop_triangles.foreach_get('vertices',t.ravel())
 if not isleaf:
  a=np.asarray(o.evaluated_get(deps).matrix_world);v=v@a[:3,:3].T+a[:3,3]
 return BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
boxes=[]
for o in sc.objects:
 if o.type!='MESH' or o in flaps:continue
 evaluated=o.evaluated_get(deps)
 if evaluated.hide_render:continue
 nmesh+=1
 a=np.asarray(evaluated.matrix_world);b=np.array(evaluated.bound_box)@a[:3,:3].T+a[:3,3]
 lo=b.min(axis=0);hi=b.max(axis=0)
 if max(lo[0]+49.5,lo[1]-163.8,lo[2]-12.32)>0 or min(hi[0]+84.,hi[1]-151.36,hi[2]-5.94)<0:continue
 boxes.append((o,lo,hi))
bottom=np.array([i for o,i,j in boxes]);top=np.array([j for o,i,j in boxes])
out('CULL',len(boxes),'of',nmesh,'doors',[(o.name,tuple(round(x,2) for x in q))for o,q in doorpos.items()])
cache={o:tree(o,True)for o in flaps}
def get(o):
 if o not in cache:cache[o]=tree(o)
 return cache[o]
def nearby(pos):
 i=np.nonzero(((bottom<=pos+(.61,.61,.48))&(top>=pos-(.61,.61,2.11))).all(axis=1))[0]
 for j in i:
  o=boxes[j][0]
  yield o,get(o)
def tests():
 hits=[];worst=defaultdict(lambda:(100.,'',0));scanned=0;floor_gaps=[];bytype=defaultdict(int)
 for n in range(p.START,p.END+1):
  state=p.sample(n)
  x,y,z,yaw,pitch=state[:5];r=np.radians(yaw);l=np.radians(pitch)
  gaze=Vector((math.sin(r)*math.cos(l),math.cos(r)*math.cos(l),math.sin(l)))
  cp=Vector((x,y,z));q=p.timeof(n)
  segment='204'if q<7.1 else'2F gallery'if q<21.2 else'west stairs'if q<38. else'3F gallery'if q<46.98 else'301'if q<55.25 else'read'
  # The book insert tilts the camera slightly ahead of the observer's body.
  body=cp.copy()
  if segment=='read':
   body.x=min(body.x,-51.242)
   body.z=11.67
  swatches=[('eye',cp,.149),('shoulder',body-Vector((0,0,.257)),.174),('chest',body-Vector((0,0,.466)),.167),('waist',body-Vector((0,0,.736)),.151),('thigh',body-Vector((0,0,.938)),.139),('knee',body-Vector((0,0,1.17)),.116),('ankle',body-Vector((0,0,1.36)),.079)]
  def note(which,distance,limit):
   if distance is None:return
   tag=(segment,which)
   worst[tag]=min(worst[tag],(distance,ob.name,n))
   if distance<limit:
    hits.append((n,round(q,3),segment,which,round(distance,4),ob.name));bytype[(which,ob.name)]+=1
  height=9.
  fwd=Vector((0,0,-1))
  for ob,bvh in nearby(np.asarray(cp)):
   scanned+=1
   for which,centre,limit in swatches:note(which,bvh.find_nearest(centre,.427)[3],limit)
   note('front',bvh.ray_cast(cp,gaze,.621)[3],.223)
   h=bvh.ray_cast(body,fwd,2.187)[3]
   if h is not None:height=min(h,height)
  for ob,idx in flaps.items():
   if (cp-doorpos[ob]).length>2.18:continue
   local=Matrix.Rotation(-math.radians(state[idx]),3,'Z')
   for which,centre,limit in swatches:note(which,cache[ob].find_nearest(local@(centre-doorpos[ob]),.593)[3],limit)
   note('front',cache[ob].ray_cast(local@(cp-doorpos[ob]),local@gaze,.627)[3],.223)
  if not 1.296<height<1.845:floor_gaps.append((n,round(height,3),segment))
  worst[(segment,'floor minimum')]=min(worst[(segment,'floor minimum')],(height,'',n))
  worst[(segment,'negative max')]=min(worst[(segment,'negative max')],(-height,'',n))
 for seg in ['204','2F gallery','west stairs','3F gallery','301','read']:
  def present(k):
   v,name,n=worst[(seg,k)]
   return (round(v,3),name[:20],n)
  out(seg,'eye',present('eye'),'shoulders',present('shoulder'),'waist',present('waist'),'feet',present('ankle'),'floor',present('floor minimum')[0],-present('negative max')[0])
 out('TOTAL',p.END-p.START+1,'frames',scanned,'object samples',len(cache),'local BVHs')
 out('NEAR',len(hits),sorted(bytype.items(),key=lambda t:-t[1])[:20]);out('GAPS',len(floor_gaps),floor_gaps[:4])
 if hits:
  for a in hits[:2]+hits[::max(len(hits)//15,1)][1:]+hits[-1:]:out(*a)
 if '--soft'not in sys.argv:
  assert not hits,hits[:4]
  assert not floor_gaps,floor_gaps[:6]
 out('OK')
tests()
