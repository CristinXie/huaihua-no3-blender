# SPDX-License-Identifier: GPL-3.0-or-later
"""Validate location, surfaces and placements of newly modelled academic and living spaces."""
import bpy,re,math,sys,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=next(s for s in bpy.data.scenes if any(m.camera and m.camera.get('view_id')=='campus' for m in s.timeline_markers))
bpy.context.window.scene=s;s.frame_set(1);bpy.context.view_layer.update()
qty={}
bags=[]
for tp,reg,qty0 in [
 ('class_desks',r'^20[234] 课桌 ',168),('class_chairs',r'^20[234] 座位 ',168),('class_bags',r'^(帆布书包|20[23] 书包 )',33),
 ('lecture',r'^礼堂 · [0-9]+ 排 [0-9]+ 座$',140),('beds',r'^床品与折被',8),('bunks',r'^[1-4] · 双层床架',4)]:
 names=[o.name for o in s.objects if re.match(reg,o.name)]
 qty[tp]=len(names)
 assert len(names)==qty0,(tp,len(names),qty0)
print('Furnishing counts',qty,flush=True)
# BVH against camera eyes, directions and walls. Use actual polygons and transforms.
def obstacles(cams,pat):
 col=next(c for c in bpy.data.collections if c.name.startswith(pat))
 obbs=[]
 for ob in col.all_objects:
  if ob.type!='MESH':continue
  mat=ob.matrix_basis;bb=np.array([(mat@Vector(p))[:]for p in ob.bound_box])
  obbs.append((ob,mat,bb.min(0),bb.max(0)))
 cache={}
 for key in cams:
  c=next(o for o in s.objects if o.get('view_id')==key)
  p=np.array(c.location)
  direction=c.matrix_world.to_quaternion()@Vector((0,0,-1))
  nearest=(1e5,None);ic=(1e5,None)
  for ob,mat,a,b in obbs:
   look1=p+np.array(direction)*24
   if ((a>np.maximum(p,look1)+.61)|(b<np.minimum(p,look1)-.61)).any():continue
   if ob not in cache:cache[ob]=BVHTree.FromPolygons([mat@v.co for v in ob.data.vertices],[f.vertices[:] for f in ob.data.polygons])
   bb=cache[ob]
   if ((a<p+.8)&(b>p-.8)).all():
    v,no,i,dist=bb.find_nearest(p)
    if dist is not None and dist<nearest[0]:nearest=(dist,ob.name)
   v,no,i,dist=bb.ray_cast(p,direction,24.)
   if dist is not None and dist<ic[0]:ic=(dist,ob.name)
  print('Eye',key,round(nearest[0],3),str(nearest[1])[:23], 'aim',round(ic[0],3),str(ic[1])[:24],flush=True)
  assert nearest[0]>.084 and ic[0]>.381,(key,nearest,ic)
obstacles(('english','englishboard','englishback','inside','stair','landing','literature','corr','porch','hall','board','door','poem','study','corner','return','nightwalk','nightstudy','nightpoem'),'01   教学楼')
obstacles(('auditorium','conference','audreverse','talk','lab'),'03   科教楼')
obstacles(('dorm','locker','bunk','cafe','meals','cafefront'),'08   生活区')
print('ROOMS PASSED')
