# SPDX-License-Identifier: GPL-3.0-or-later
"""Physical checks in the intact model and its separate architectural cut. No file writes."""
import bpy, re, math, sys, itertools
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
import numpy as np
ARGS=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def boxes(ob):
 pts=np.array([(ob.matrix_basis@Vector(p))[:]for p in ob.bound_box])
 return pts.min(0),pts.max(0)
def touches(a,b):
 x,y=a;p,q=b
 return np.all(np.maximum(x,p)<np.minimum(y,q)-.0008)
def make_bvh(ob,move=None,near=None,hinge=False):
 m=ob.data;tf=move if move is not None else ob.matrix_basis
 if not len(m.polygons):return
 if near is None and not hinge:return BVHTree.FromPolygons([tf@v.co for v in m.vertices],[p.vertices[:]for p in m.polygons])
 n=len(m.vertices)
 v0=np.empty(n*3,dtype=np.float32);m.vertices.foreach_get('co',v0);v0=v0.reshape(-1,3)
 v=v0@np.array(tf.to_3x3()).T+np.asarray(tf.translation)
 if near is not None:
  a,b=near;do=((v>=a-.17)&(v<=b+.17)).all(1)
 else:do=abs(v0[:,0])>.061
 if not do.any():return
 m.calc_loop_triangles()
 tri=np.empty(3*len(m.loop_triangles),dtype=np.int32);m.loop_triangles.foreach_get('vertices',tri)
 tri=tri.reshape(-1,3)
 keep=tri[do[tri].any(1) if near is not None else do[tri].all(1)]
 if len(keep)==0:return
 u,idx=np.unique(keep.reshape(-1),return_inverse=True)
 return BVHTree.FromPolygons(v[u].tolist(),idx.reshape(-1,3).tolist(),all_triangles=True)
issues=0
for scene in bpy.data.scenes:
 bpy.context.window.scene=scene
 scene.frame_set(1);bpy.context.view_layer.update()
 cut=scene.name.startswith('二')
 wing=next((c for c in bpy.data.collections if c.name.startswith('S   二'if cut else 'A02 ')),None)
 if not wing:continue
 objects=[o for o in wing.all_objects if o.type=='MESH']
 print('Checking',scene.name,len(objects),'meshes',flush=True)
 bb={o:boxes(o)for o in objects}
 doors=[o for o in objects if '活动门扇'in o.name]
 assert len(doors)==(4 if cut else 6),len(doors)
 for leaf in doors:
  side=-1 if '后门'in leaf.name else 1
  c=leaf.matrix_basis.translation
  near=(np.asarray(c)-np.array([1.15,1.15,.011]),np.asarray(c)+np.array([1.15,.34,2.11]))
  stat=[(o,make_bvh(o,near=near)) for o in objects if o is not leaf and touches(near,bb[o])]
  collisions={}
  for deg in sorted(set(list(range(0,91,3))+[82])):
   tf=Matrix.Translation(c)@Matrix.Rotation(math.radians(deg*side),4,'Z')
   moving=make_bvh(leaf,move=tf,hinge=True)
   for o,tree in stat:
    if tree and tree.overlap(moving):
     collisions.setdefault(o.name,[]).append(deg)
  print('Swept door',leaf.name,tuple(round(n,2)for n in c),'obstruction',str(collisions)[:278] if collisions else 'none',flush=True)
  issues+=len(collisions)
 if cut:continue
 groups={}
 furn=[o for o in objects if re.match(r'20[234] (课桌 |座位 |书包 )|帆布书包',o.name) or ('外廊' in o.name and ('桌' in o.name or '椅' in o.name))]
 for o in furn:
  for kind in ['课桌 ','座位 ','书包']:
   if kind in o.name:groups[kind]=groups.get(kind,0)+1
 cache={}
 for a,b in itertools.combinations(furn,2):
  if not touches(bb[a],bb[b]):continue
  for o in [a,b]:
   if o not in cache:cache[o]=make_bvh(o)
  if cache[a].overlap(cache[b]):print('Furniture touch',a.name,b.name);issues+=1
 print('Assembly count',len(furn),groups)
 if '--stairs' in ARGS:
  ref=-62.845
  mesh=[o for o in objects if '西内梯 · 休息平台' in o.name][0]
  tr=make_bvh(mesh)
  for side in [-1,1]:
   measured=[]
   for j in range(11):
    x=ref+side*.82
    y=155.64+5.03*(j+.5)/11.
    if side>0:y=160.67-5.03*(j+.5)/11.
    want=6.4+1.86*(j+1)/11+(1.86 if side>0 else 0)
    p,no,idx,dist=tr.ray_cast((x,y,want+.95),(0,0,-1),1.3)
    measured.append(round(p.z,3)if p else None)
    if p is None or abs(p.z-want)>.011:issues+=1
   print('Flight',side,measured)
print('Physical checks, issues',issues,flush=True)
if '--strict'in ARGS:assert not issues
