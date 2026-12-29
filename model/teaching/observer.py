# SPDX-License-Identifier: GPL-3.0-or-later
"""Native camera rig with original seat and desk positions on driver response curves.
An exact integer map lets all seats share the same five cameras. No handlers, no Python
expressions with namespace access, and no custom code needed when the file opens."""
from math import atan2
def make_observer():
 group=col('20   随席机位 · 学生与教师',sc.collection,5)
 support=col('入座 · 相机定位',group,7)
 def empty(name,parent=None,location=(0.,0.,0.)):
  q=obj(name,None,support);q.empty_display_size=.069;q.empty_display_type='SPHERE'
  q.hide_select=True;q.parent=parent;q.location=location
  return q
 knobs={}
 ctl=obj('00   入座视角  |  到第 120 至 124 帧',None,group)
 ctl.empty_display_type='CIRCLE';ctl.empty_display_size=.127
 ctl.location=(-80.413,159.65,8.292)
 ctl.lock_location=ctl.lock_rotation=ctl.lock_scale=(True,True,True)
 def prop(var,k,val,lo,hi,desc):
  ctl[k]=val;knobs[var]=k
  kw=dict(default=val,min=lo,max=hi,soft_min=lo,soft_max=hi,description=desc)
  if isinstance(val,float):kw.update(precision=2,step=1.)
  ctl.id_properties_ui(k).update(**kw)
 prop('fl','01  楼层',2,2,6,'选择主教学楼二层至六层。')
 prop('rm','02  房号后两位',4,1,11,'填 1 到 11。例如楼层填 2，这里填 4，可进入 204。')
 prop('st','03  席号',21,1,56,'从后排开始，每排八席。面对黑板从左到右。以原始排布为准。')
 prop('ht','04  视高（米）',1.19,1.04,1.77,'120 和 121 机位的离地高度。坐姿约 1.19 米，站姿约 1.62 米。')
 prop('zm','05  看板焦距',24.,15.,50.,'120 机位的镜头焦距（毫米）。减小数值可看得更宽。')
 prop('lr','06  黑板左右',0.,-2.36,2.36,'120 机位视线落在黑板上的横向位置，负值向左。')
 prop('ud','07  黑板上下',1.66,1.1,2.39,'120 机位视线落在黑板上的高度，单位为米。')
 def drv(item,prop,idx,expr,params,values=None):
  fc=item.driver_add(prop,idx) if idx is not None else item.driver_add(prop)
  dr=fc.driver;dr.type='SCRIPTED'
  for name in params.split():
   v=dr.variables.new();v.name=name;v.type='SINGLE_PROP'
   target=v.targets[0];target.id_type='OBJECT';target.id=ctl
   target.data_path='["'+knobs[name]+'"]'
  dr.expression=expr;assert dr.is_simple_expression,expr
  if values is not None:
   for m in list(fc.modifiers):fc.modifiers.remove(m)
   fc.extrapolation='CONSTANT'
   fc.keyframe_points.add(len(values))
   for i,(q,value)in enumerate(zip(fc.keyframe_points,values)):
    q.co=(float(i+1),float(value));q.interpolation='CONSTANT'
   fc.update()
  return fc
 def map_entry(q,values,use_chair=False):
  index='(fl-2)*11+rm'
  expression='((fl-2)*11+rm-1)*56+st'if use_chair else index
  for j in range(2):drv(q,'location',j,expression,'fl rm st' if use_chair else 'fl rm',[v[j]for v in values])
  drv(q,'location',2,'6.4+3.72*(fl-2)','fl')
 deps=bpy.context.view_layer;deps.update()
 room=empty('入座 · 房间坐标系')
 chair=empty('入座 · 原始椅位')
 table=empty('入座 · 原始桌位')
 seats=sorted((o for o in sc.objects if o.get('座位部件')=='座椅'),key=lambda o:(o['教室'],o['席号']))
 assert len(seats)==55*56
 # The eye is 46 mm ahead of the centre of the seat pan.
 positions=[]
 for ch in seats:
  l=ch.matrix_world.translation
  positions.append(l+Vector((.046,0,0)if ch['教室']%100<=8 else(0,-.046,0)))
 map_entry(room,[layout[no]for no in sorted(layout)])
 map_entry(chair,positions,True)
 map_entry(table,[ch.parent.matrix_world.translation for ch in seats],True)
 drv(room,'rotation_euler',2,'-1.5707963267948966 if rm<=8 else -3.141592653589793','rm')
 eye=empty('入座 · 视高',chair)
 drv(eye,'location',2,'ht','ht')
 paper=empty('入座 · 书页',table,(0,0,.797))
 board=empty('入座 · 板书落点',room,(0.,4.142,1.66))
 drv(board,'location',0,'lr','lr');drv(board,'location',2,'ud','ud')
 teacher=empty('入座 · 讲台侧边',room,(1.47,3.416,1.731))
 fore=empty('入座 · 前门位置',room,(6.183,1.068,1.587))
 aft=empty('入座 · 后门位置',room,(6.183,-1.068,1.587))
 viewfore=empty('入座 · 前门对焦',room,(4.208,3.594,1.542))
 viewaft=empty('入座 · 后门对焦',room,(4.208,-3.594,1.542))
 def camera(n,name,key,pivot,target,lens,ev,shift=.0):
  o=shot(n,name,key,(0,0,0),(0,1,0),lens,ev,shift,parent=group)
  o.parent=pivot;o.location=(0.,0.,0.)
  o.data.clip_start=.013
  constraint=o.constraints.new('TRACK_TO')
  constraint.name='看向 · '+target.name.split(' · ')[-1]
  constraint.track_axis='TRACK_NEGATIVE_Z';constraint.up_axis='UP_Y';constraint.target=target
  o['调节']='在大纲中输入「00   入座视角」。调楼层、房间、座次，随时切换到原始座位。'
  return o
 cam=camera(120,'入座 · 望向黑板','seatboard',eye,board,24.,.237,-.017)
 drv(cam.data,'lens',None,'zm','zm')
 camera(121,'入座 · 低头看自己的桌面','seatpage',eye,paper,21.85,.268,-.006)
 camera(122,'讲台 · 回看这张课桌','seatfront',teacher,paper,21.58,.261,.067)
 camera(123,'外廊 · 这间教室的前门','seatdoor',fore,viewfore,21.56,.164,.018)
 camera(124,'外廊 · 这间教室的后门','seatback',aft,viewaft,21.56,.164,.018)
 deps.update();daykey(1)
 log('OBSERVER',len(seats),'seated positions',len(group.all_objects),'rig components')
make_observer()
