# SPDX-License-Identifier: GPL-3.0-or-later
"""Readback tests for all original locations and five shared cameras.
The dense lookup curves are ordinary FCurves on a native driver."""
from pathlib import Path
import bpy,sys,time,math,collections,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=bpy.context.scene;c=bpy.context
tic=time.monotonic()
def say(*x):print('EYES',round(time.monotonic()-tic,2),*x,flush=True)
def one(prefix):
 hits=[o for o in s.objects if o.name.startswith(prefix)]
 assert len(hits)==1,(prefix,len(hits))
 return hits[0]
ctl=one('00   入座视角')
keys=sorted(k for k in ctl.keys()if k[0].isdigit())
assert len(keys)==7
rig={m.frame:m.camera for m in s.timeline_markers if m.camera and 120<=m.frame<=124}
assert len(rig)==5
def at(o):return o.matrix_world.translation
def origin(o):return o.matrix_world.to_3x3()@Vector((0,0,-1))
def fmt(v):return tuple(round(k,5)for k in v)
def check(a,b,*detail):
 assert (a-b).length<.00014,(*detail,fmt(a),fmt(b),(a-b).length)
def aim(o,b):check(origin(o),(b-at(o)).normalized(),o.name,at(o),b)
def change(n,k,h,l,x,z):
 for key,val in zip(keys,(n//100,n%100,k,h,l,x,z)):ctl[key]=val
 ctl.update_tag();c.view_layer.update()
def xy(n,x,y,z=0.):
 a,b,base=layout[n]
 return Vector((a+y,b-x,base+z)if n%100<=8 else (a-x,b-y,base+z))
layout={}
for f in range(2,7):
 for j in range(1,12):
  if j<=8:x=(-47.44,-56.56,-69.13,-78.25,-23.56,-14.44,-1.87,7.25)[j-1];y=158.73
  else:x=15.037;y=146.787-9.142*(j-9)
  layout[f*100+j]=(x,y,6.4+3.72*(f-2))
def coords(no,k):
 t=chairs[(no,k)]
 eye=at(t)+Vector((.046,0.,0.)if no%100<=8 else(0.,-.046,0.))
 paper=at(t.parent)
 return eye,paper
def stored(obj,nums):
 curves={fc.array_index:fc for fc in obj.animation_data.drivers if fc.data_path=='location'}
 for i in (0,1):
  fc=curves[i]
  assert fc.driver.is_valid and fc.driver.is_simple_expression and not fc.modifiers
  assert len(fc.keyframe_points)==len(nums)
  for j,p in enumerate(nums):
   v=fc.keyframe_points[j];assert v.interpolation=='CONSTANT'
   assert v.co.x==j+1 and abs(p[i]-v.co.y)<.000054,(obj.name,i,j,p,v.co)
def states():
 count=0
 exhaustive='--exhaustive'in sys.argv
 for ni,no in enumerate(sorted(layout)):
  for k in (range(1,57)if exhaustive else [1+ni%56,56-ni%56] if no in (202,203,204,210,304,611)else[1+ni%56]):
   h=1.04 if k%3==0 else 1.77 if k%3==1 else 1.19
   lens=18. if k%2==1 else 38.
   dx=-1.611 if k%2==0 else 2.044
   z=1.621 if ni%2==0 else 1.927
   change(no,k,h,lens,dx,z)
   eye,paper=coords(no,k)
   eye.z=layout[no][2]+h;paper.z=layout[no][2]+.797
   for shot in (120,121):check(at(rig[shot]),eye,'seat',no,k,shot)
   check(at(rig[122]),xy(no,1.47,3.416,1.731),'teacher',no)
   assert abs(rig[120].data.lens-lens)<.0001
   aim(rig[120],xy(no,dx,4.142,z));aim(rig[121],paper);aim(rig[122],paper)
   for n,side in ((123,1),(124,-1)):
    check(at(rig[n]),xy(no,6.183,side*1.068,1.587),'threshold',no)
    aim(rig[n],xy(no,4.208,side*3.594,1.542))
   count+=1
  if ni%11==10:say('FLOOR',no,count)
 say('LIVE',count)
s.frame_set(120);c.view_layer.update()
chairs={(o['教室'],o['席号']):o for o in s.objects if o.get('座位部件')=='座椅'}
assert len(chairs)==3080
ordered=[coords(no,k) for no,k in sorted(chairs)]
stored(one('入座 · 原始椅位'),[q[0]for q in ordered])
stored(one('入座 · 原始桌位'),[q[1]for q in ordered])
stored(one('入座 · 房间坐标系'),[layout[no]for no in sorted(layout)])
say('INDEX',len(ordered),'seats x 4 curves','ROOMS',len(layout))
states()
say('PASS')
