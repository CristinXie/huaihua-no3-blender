# SPDX-License-Identifier: GPL-3.0-or-later
from mathutils import Vector
sc.frame_start=1;sc.frame_end=611
gallery=col('19   输入房号 · 全部教室',sc.collection,3)
def shot(n,name,key,pos,to,lens,ev,offset=0.,parent=gallery,ortho=None):
 label=f'{n:03d}  '+name
 d=bpy.data.cameras.new(label);d.lens=lens;d.sensor_width=36;d.shift_y=offset
 if ortho:d.type='ORTHO';d.ortho_scale=ortho
 d.display_size=.255;d.clip_start=.019;d.clip_end=1400.;d.passepartout_alpha=1.
 o=obj(label,d,parent)
 o.location=pos;o.rotation_euler=(Vector(to)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 o['view_id']=key;o['exposure']=float(ev)
 sc.timeline_markers.new(label,frame=n).camera=o
 sc.view_settings.exposure=ev;sc.view_settings.keyframe_insert('exposure',frame=n)
 return o
def fromshot(n,caption,key,orig):
 d=orig.data.copy();label=f'{n:03d}  '+caption
 d.name=label;o=obj(label,d,gallery);o.matrix_world=orig.matrix_world.copy()
 o['view_id']=key;o['exposure']=orig['exposure']
 sc.timeline_markers.new(label,frame=n).camera=o
 sc.view_settings.exposure=orig['exposure'];sc.view_settings.keyframe_insert('exposure',frame=n)
 return o
def daykey(n):
 for k in sc.animation_data.action.fcurves:
  if k.data_path=='view_settings.exposure':
   for p in k.keyframe_points:p.interpolation='CONSTANT'
# The original camera numbers of the school and classroom examples remain
# available, including the original weather and movement presets up to 108.
if not CAMPUS:
 hero=shot(1,'主楼与半月池 · 独立模型','display',(-116.,-32.,101.),(-35.5,126.9,8.31),46.,-.17,0.,ortho=174.3)
 shot(3,'从广场望教学楼','onaxis',(-35.5,95.041,4.092),(-35.5,151.56,12.212),22.78,-.13,.07)
 shot(4,'外廊与东西翼','returnarm',(42.22,49.25,47.85),(-27.62,138.8,10.42),29.62,-.14,.0)
 shot(5,'半月池畔 · 西望主楼','lily',(-5.74,115.71,3.624),(-20.35,129.682,5.326),20.6,-.109,.077)
 shot(6,'南面全景 · 正投影','southface',(-35.5,-128.,16.),(-35.5,141.,16.),35.,-.116,0.,ortho=132.46)
 shot(7,'楼顶俯视 · 双塔与主楼','roofplan',(-35.5,126.492,190.),(-35.5,126.50,2.31),46.,-.16,0.,ortho=159.22)
 # Replace the wet-weather view that previously looked over to a different building.
 new=orig[58];new.name='058  雨后 · 临窗看半月池与广场'
 new.data.name=new.name;new.data.lens=29.6;new.data.shift_y=.016
 new.location=(-31.214,146.25,8.138)
 new.rotation_euler=(Vector((-13.991,119.824,2.97))-new.location).to_track_quat('-Z','Y').to_euler()
 next(m for m in sc.timeline_markers if m.frame==58).name=new.name
for no in layout:
 if no in special:
  k={204:8,203:39,202:47,210:89}[no]
  cam=fromshot(no,f'{no} 示意教室 · '+{204:'数学',203:'语文',202:'英语',210:'地理'}[no],'class'+str(no),orig[k])
 else:
  cam=shot(no,f'{no} 示意教室 · 后排','class'+str(no),xy(no,-.122,-3.876,1.658),xy(no,-.06,3.628,1.364),21.671,.287,.031)
 cam['房号']=no
 cam['对应层']=no//100
daykey(1)
log('CAMERAS',len(sc.timeline_markers))
