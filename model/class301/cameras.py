# SPDX-License-Identifier: GPL-3.0-or-later
"""Static reference comparisons, close-ups, and the corrected elevation backdrop."""
zone('21   摄影机 · 301 与三楼南廊')
def view301(fr,k,cn,pos,aim,lens,ev,shift=0.,sensor=36.,distance=0.,fstop=4.):
 name=f'{fr:03d}  '+cn
 d=bpy.data.cameras.new(name);d.lens=lens;d.sensor_width=sensor
 d.clip_start=.012;d.clip_end=1600.;d.shift_y=shift;d.display_size=.163;d.passepartout_alpha=1.
 if distance:
  d.dof.use_dof=True;d.dof.focus_distance=distance;d.dof.aperture_fstop=fstop;d.dof.aperture_blades=9
 cam=link(unlinked(d,name));cam.location=wp(*pos)
 cam.rotation_euler=(wp(*aim)-wp(*pos)).to_track_quat('-Z','Y').to_euler()
 cam['view_id']=k;cam['exposure']=ev
 cam['对应房间']=301
 sc.timeline_markers.new(name,frame=fr).camera=cam
 sc.view_settings.exposure=ev;sc.view_settings.keyframe_insert('exposure',frame=fr)
 return cam
for fr,k,cn in [(125,'octagon','301 · 四扇绿板与八角静字牌'),(126,'sunroom','301 · 课间开帘')]:
 view301(fr,k,cn,(-.028,-3.902,1.458),(-.431,4.33,1.449),25.93,.012,-.081)
view301(127,'pupilrows','301 · 从讲台回看后排',(.624,3.788,1.807),(-.08,-2.972,1.20),20.61,-.016,.043)
view301(128,'shortsong','301 · 短歌行与挂钟',(-2.566,1.011,1.738),(-.796,4.12,1.961),25.43,-.157,.008)
def relative_desk(k,pos):
 a=desk[k]
 return local301(a.matrix_world@Vector(pos))
p=relative_desk(5,(.065,-.396,1.31));q=relative_desk(5,(.035,-.032,.811))
view301(129,'openbook','301 · 展开的课本与文具',p,q,35.37,.021,-.017,distance=(p-q).length,fstop=9.8)
view301(130,'hallstudy','301 · 走廊自习位',(5.692,-1.842,1.364),(5.382,3.214,.937),20.62,.247,-.061)
view301(131,'hallnotes','301 · 外廊课桌上的光学笔记',(4.794,.561,1.323),(5.176,.455,.793),40.701,.181,-.017,distance=.667,fstop=10.3)
view301(132,'wardrobe','301 · 座椅上的运动外套',(1.849,-4.192,1.066),(2.464,-3.599,.695),32.96,.062,-.021,distance=.951,fstop=10.3)
view301(133,'lessonentry','301 · 门前望向讲桌',(5.909,3.718,1.543),(.502,3.252,1.426),22.451,.084,.026)
view301(134,'paperwall','301 · 通知栏和讲台',(-1.918,2.882,1.836),(-2.904,4.353,1.956),24.237,-.077,.027)
view301(135,'magpies','301 · 推开绿板看月下乌鹊',(0,2.124,1.754),(0,4.318,1.754),30.987,-.219)
view301(136,'clockface','301 · 国旗与挂钟',(.176,2.05,2.802),(.176,4.321,2.802),63.72,-.191)
# Respect manual door settings and add a demonstration at the entrance.
front301=one('301 · 前门 · 可开启')
master=one('00   普通教室操作台')
door_driver=next(f.driver for f in front301.animation_data.drivers if f.data_path=='rotation_euler')
assert door_driver.expression.endswith('else w)')
door_driver.expression=door_driver.expression[:-2]+'(90.0 if l<0.5 and m>.5 and frame==133 else w))'
assert door_driver.is_simple_expression
master.id_properties_ui('05  机位演示').update(description='在逐门模式的第 101–108 帧展开 304、305 与 610 的门，133 帧展开 301 的前门。设为 0 可关闭演示。')
front301.id_properties_ui('01  本门开角').update(description='关闭普通教室联动后生效。第 133 帧默认展开，手动控制时请关闭机位演示。')
for fc in sc.animation_data.action.fcurves:
 if fc.data_path=='view_settings.exposure':
  for p in fc.keyframe_points:p.interpolation='CONSTANT'
  fc.update()
# Display-only elevation. One flat sheet stands behind the model, avoiding
# a view through the edge of the curved cyclorama at the camera origin.
if not CAMPUS:
 zone('00/00   南立面 · 衬底')
 cam=markers[6].camera
 cam.location.y=-33.813
 cam.rotation_euler=(Vector((-35.5,141.,16.))-cam.location).to_track_quat('-Z','Y').to_euler()
 material('elev301','立面用纸','CDD1CD',.87)
 # Constant paper white is camera-only so the exterior lighting cannot
 # leave a cropped cast shadow under the elevation.
 nt=MAT['elev301'].node_tree
 nt.nodes.clear()
 obg=nt.nodes.new('ShaderNodeOutputMaterial');obg.location=(165,0)
 srcbg=nt.nodes.new('ShaderNodeEmission');srcbg.location=(-189,0)
 srcbg.inputs['Color'].default_value=rgba('E2E2DE')
 srcbg.inputs['Strength'].default_value=1.422
 nt.links.new(srcbg.outputs['Emission'],obg.inputs['Surface'])
 with part('展示 · 正立面平衬')as paper:
  face([(-158.,203.,-51.),(94.,203.,-51.),(94.,203.,95.),(-158.,203.,95.)],'elev301')
 paper.o.hide_select=True;paper.o.visible_diffuse=False;paper.o.visible_shadow=False
 paper.o.hide_viewport=True
 receiver=one('展台 · 承影面与无缝')
 for ob,show in [(paper.o,True),(receiver,False)]:
  for f,val in ((1,show),(6,not show),(7,show)):
   ob.hide_render=val;ob.keyframe_insert(data_path='hide_render',frame=f)
