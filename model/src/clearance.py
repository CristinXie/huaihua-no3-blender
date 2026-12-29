# SPDX-License-Identifier: GPL-3.0-or-later
"""Check principal circulation paths against built mesh faces. Exclude shallow thresholds."""
import bpy, numpy as np, itertools
from mathutils import Vector
from mathutils.bvhtree import BVHTree
c=next(c for c in bpy.data.collections if c.name.startswith('01   教学楼'))
sc=bpy.context.scene;sc.frame_set(1)
gear=[]
for ob in c.all_objects:
 if ob.type!='MESH':continue
 basis=ob.matrix_basis
 v=np.array([(basis@Vector(p))[:]for p in ob.bound_box])
 a=v.min(0);b=v.max(0)
 if b[0]<-85 or a[0]>10 or b[1]<145 or a[1]>163 or b[2]<6.425 or a[2]>12.14:continue
 gear.append((ob,basis,a,b))
def box_bvh(a,b):
 v=[(x,y,z)for x,y,z in itertools.product(*zip(a,b))]
 return BVHTree.FromPolygons(v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(7,3,2,6),(6,2,0,4)])
cache={}
def conflicts(key,x0,x1,y0,y1,z=6.4,r=.252,h=1.768):
 lo=np.array([min(x0,x1)-r,min(y0,y1)-r,z+.051]);hi=np.array([max(x0,x1)+r,max(y0,y1)+r,z+h])
 walk=box_bvh(lo,hi)
 problems=[]
 for ob,mat,a,b in gear:
  if (a>hi).any() or (b<lo).any():continue
  if ob not in cache:
   cache[ob]=BVHTree.FromPolygons([mat@p.co for p in ob.data.vertices],[f.vertices[:]for f in ob.data.polygons])
  overlaps=cache[ob].overlap(walk)
  if overlaps:
   p=ob.data.polygons[overlaps[0][1]];point=mat@p.center
   problems.append((ob.name,tuple(round(k,2)for k in point)))
 if problems:print(key,'check',problems[:6])
 else:print(key,'clear')
 return len(problems)
results=[]
for z in [6.4,10.12]:
 results.append(conflicts('廊'+str(z),-82.,8.,152.707,152.707,z,.457,2.01))
 results.append(conflicts('梯'+str(z),-63.672,-63.672,152.894,155.291,z,.294,1.979))
for x,sg,id0 in [(-81.873,1,'204后'),(-74.64,-1,'204前'),(-65.518,-1,'203前'),(-52.948,-1,'202前')]:
 x+=sg*(.082 if sg>0 else .116)
 results.append(conflicts(id0,x,x,152.569,154.629,6.4,.263))
results.append(conflicts('204后排',-82.205,-82.205,155.687,161.813,r=.245))
results.append(conflicts('204讲台',-75.674,-75.674,155.246,161.292,r=.241))
results.append(conflicts('203讲台',-66.523,-66.523,155.433,161.095,r=.24))
results.append(conflicts('202讲台',-54.002,-54.002,155.316,161.385,r=.232))
results.append(conflicts('入口正中',-35.51,-35.51,145.877,155.81,r=.617,h=2.056))
results.append(conflicts('转角平台',-63.655,-62.018,161.25,161.25,8.26,.431,1.89))
for s in [-1,1]:
 for j in range(11):
  x=-62.845+.82*s;y=155.64+(j+.5)*5.03/11 if s<0 else 160.67-(j+.5)*5.03/11
  z=6.4+(1 if s>0 else 0)*1.86+1.86*(j+1)/11
  results.append(conflicts('踏步'+str((s,j)),x-.143,x+.143,y,y,z,r=.181,h=1.953))
print('Tests',len(results),'issues',sum(results))
assert sum(results)==0, 'Circulation has an obstruction'
