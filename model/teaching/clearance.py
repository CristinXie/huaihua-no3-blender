# SPDX-License-Identifier: GPL-3.0-or-later
"""Check the seated furniture pairwise. Run in Blender with --disable-autoexec.
Triangles are evaluated in object space and rotated into the same frame.
The loose books on the matching desk intentionally sit on the writing plane.
This checks only the stacked model, with its posed furnishings, not a real site."""
import bpy,sys,time,itertools,json,collections,math,numpy as np
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=bpy.context.scene
d=bpy.data
options=sys.argv[sys.argv.index('--')+1:]if'--'in sys.argv else[]
def opt(k,f):return options[options.index(k)+1]if k in options else f
tic=time.monotonic()
def log(*args):print('CLEAR',round(time.monotonic()-tic,2),*args,flush=True)
assert d.filepath and not bpy.app.autoexec_fail and len(d.scenes)>=1
s.frame_set(204);bpy.context.view_layer.update()
deps=bpy.context.evaluated_depsgraph_get()
obset=collections.defaultdict(list);colls={};models={}
types=collections.Counter()
for o in s.objects:
 if o.type!='MESH':continue
 if '座位部件'in o:
  obset[o['教室']].append(o);types[o['座位部件']]+=1
 elif '教室设施' in o.name or o.data.name.startswith('标准教室 · 前后黑板'):
  col=o.users_collection[0]
  if col.name[:3].isdigit():colls[int(col.name[:3])]=o
assert len(obset)==55 and types['课桌']==3080 and types['座椅']==3080,(len(obset),types)
log('LOAD',len(obset),len(colls),types)
def geometry(o):
 mkey=(o.data,tuple((m.type,m.width,m.segments)for m in o.modifiers if m.type=='BEVEL'))
 if mkey in models:return models[mkey]
 m=o.evaluated_get(deps).data
 m.calc_loop_triangles()
 v=np.empty((len(m.vertices),3),dtype='f')
 m.vertices.foreach_get('co',v.ravel())
 a=np.empty((len(m.loop_triangles),3),dtype='i')
 m.loop_triangles.foreach_get('vertices',a.ravel())
 models[mkey]=(v,a.tolist())
 return models[mkey]
def bb(o):
 return np.array([(o.matrix_world@Vector(v))[:] for v in o.bound_box])
def bvh(o):
 if o not in local:
  v,t=geometry(o);p=np.asarray(o.matrix_world)
  ov=v@p[:3,:3].T+p[:3,3]
  local[o]=BVHTree.FromPolygons(ov.tolist(),t,all_triangles=True)
 return local[o]
def kind(o):return o.get('座位部件','设施')
def focus(o,k):
 v,t=geometry(o);return o.matrix_world@Vector(v[t[k]].mean(axis=0))
collisions=[];count=collections.Counter()
def issue(no,a,b,q):
 p,w=q[0]
 mid=(focus(a,p)+focus(b,w))*.5
 data=(no,a.name,b.name,len(q),tuple(round(float(x),5)for x in mid))
 if len(collisions)<40:log('INTERSECTION',*data)
 collisions.append(data)
rooms=sorted(obset)
if '--rooms'in options:rooms=list(map(int,opt('--rooms','').split(',')))
def eligible(a,b):
 # Same desk’s books and papers rest directly on its top. These are intentional.
 if {kind(a),kind(b)}=={'桌面','课桌'}and (a.parent==b or b.parent==a):return False
 return True
for nr,no in enumerate(rooms):
 local={};objs=obset[no][:]
 if no in colls:objs.append(colls[no])
 boxes=np.array([bb(o)for o in objs])
 lo,hi=boxes.min(axis=1),boxes.max(axis=1)
 # Symmetric pair broad phase on world bounding boxes, ignoring direct face contact.
 joint=np.minimum(hi[:,None],hi[None,:])-np.maximum(lo[:,None],lo[None,:])
 indices=np.argwhere(np.triu((joint>1.2e-5).all(axis=2),1))
 count['pairs']+=len(objs)*(len(objs)-1)//2
 for ia,ib in indices:
  a,b=objs[int(ia)],objs[int(ib)]
  if not eligible(a,b):continue
  # The corner gaps for the seat under its own desk are small enough to
  # require the same exact test as for separate pieces.
  inter=bvh(a).overlap(bvh(b))
  count['trimesh']+=1
  count[' / '.join(sorted((kind(a),kind(b))))]+=1
  if inter:issue(no,a,b,inter)
 if nr%11==10 or nr<5:log('ROOM',no,'pairs',count['pairs'],'detailed',count['trimesh'],'overlap',len(collisions))
local.clear()
log('RESULT',dict(count),'overlaps',len(collisions))
if '--json'in options:
 Path(opt('--json','')).write_text(json.dumps(dict(count=count,collisions=collisions),ensure_ascii=False,indent=1),encoding='utf8')
if '--soft'not in options:assert not collisions
