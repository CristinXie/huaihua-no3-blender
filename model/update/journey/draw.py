# SPDX-License-Identifier: GPL-3.0-or-later
"""Construction of the native camera curves. No drivers or external helpers are required for playback."""
import bpy,json
from mathutils import Vector,Quaternion
from math import radians,cos,sin
def place_camera(shot):
 x,y,z,az,el,bank,_=shot;u=radians(az);v=radians(el)
 vec=Vector((cos(u)*cos(v),sin(u)*cos(v),sin(v)))
 q=vec.to_track_quat('-Z','Y')@Quaternion((0,0,1),radians(bank))
 return (x,y,z),q
def new_camera(name,col,lens):
 data=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,data)
 col.objects.link(o)
 data.type='PERSP';data.sensor_fit='HORIZONTAL';data.sensor_width=36;data.lens=lens
 data.clip_start=.065;data.clip_end=1800.;data.display_size=.272
 data.show_passepartout=True;data.passepartout_alpha=1.
 o.rotation_mode='QUATERNION'
 return o
def make_travel(s,route,col):
 TRACK=json.loads((W/'curves.json').read_text(encoding='utf8'))
 for name,key,start,lens,title in [('09 · 01  沿坡入校，左转到桐林书屋','book',3001,21.821,'01  入口斜坡与书屋'),('09 · 02  从高三部入口走到东院跑道','east',4001,21.4,'02  高三部与运动场')]:
  o=new_camera(name,col,lens)
  samples=TRACK[key]
  rows=[]
  prior=None
  for shot in samples:
   p,q=place_camera(shot)
   if prior is not None and q.dot(prior)<0:q.negate()
   prior=q.copy()
   rows.append((*p,*q))
  o.location=rows[0][0:3];o.rotation_quaternion=rows[0][3:7]
  o['场景与帧段']='场景 09    %d 至 %d 帧'%(start,start+999)
  o['说明']='位置与四元数旋转已经写入本地关键帧。上下坡、转身和过门的速度可在图形编辑器中调整。'
  act=bpy.data.actions.new('09 · 路线 '+title)
  o.animation_data_create().action=act
  for j in range(7):
   curve=act.fcurves.new('location'if j<3 else 'rotation_quaternion',index=j if j<3 else j-3,action_group='镜头行走' if j<3 else '镜头朝向')
   points=curve.keyframe_points
   points.add(len(rows))
   points.foreach_set('co',[z for k,row in enumerate(rows)for z in (start+k,row[j])])
   for p in points:p.interpolation='LINEAR'
   curve.update()
  mark=s.timeline_markers.new(title,frame=start);mark.camera=o
  if key=='book':s.camera=o
 for stamp,cap in [(3188,'沿校道上坡'),(3376,'坡顶向左'),(3531,'门廊树池'),(3616,'桐林书屋'),(3752,'三阶石梯'),(3842,'越过门槛'),(3976,'阅览区'),(4100,'廊下望向倒计时屏'),(4209,'标语与点阵屏'),(4338,'转向操场'),(4546,'东院与旗台'),(4742,'沿蓝跑道望知味堂'),(4980,'定慧楼誓词墙')]:
  s.timeline_markers.new(cap,frame=stamp)
