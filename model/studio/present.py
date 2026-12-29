# SPDX-License-Identifier: GPL-3.0-or-later
def showcase():
 sc.name='怀化三中 · 迎丰中路校区 · 课堂操作'
 zone(RIG+'/分镜   |   第 66 到 75 帧')
 def capture(key,caption,at,aim,lens,ev=.1,shift=.0):
  n=len(CAMS)+1;name=f'{n:02d}  {caption}'
  d=bpy.data.cameras.new(name)
  d.sensor_width=36;d.passepartout_alpha=1.;d.display_size=.365
  d.clip_start=.032;d.clip_end=3000;d.lens=lens;d.shift_y=shift
  c=link(unlinked(d,name));c.location=at
  c.rotation_euler=(Vector(aim)-Vector(at)).to_track_quat('-Z','Y').to_euler()
  c['view_id']=key;c['exposure']=float(ev);CAMS[key]=c
  sc.timeline_markers.new(name,frame=n).camera=c
  sc.view_settings.exposure=ev;sc.view_settings.keyframe_insert('exposure',frame=n)
  return c
 for view,tx in [('mathboards','推拉板书'),('trig','三角函数课件')]:
  capture(view,'204 · '+tx,pos(204,-.084,-.386,1.871),pos(204,0.,4.131,1.808),27.1,.141)
 for view,tx in [('daylight','收帘'),('shaded','合帘')]:
  capture(view,'204 · 北窗'+tx,pos(204,2.903,-1.794,1.547),pos(204,-3.684,.017,1.514),22.72,.086 if view=='daylight'else .298)
 for view,tx in [('verse','诗文板书'),('moon','松间明月')]:
  capture(view,'203 · '+tx,pos(203,.112,-.248,1.908),pos(203,.021,4.023,1.854),25.46 if view=='verse'else 35.62,.116)
 for view,tx in [('openclass','英语板书'),('report','演讲课件')]:
  capture(view,'202 · '+tx,pos(202,-.161,-.51,1.856),pos(202,.022,4.142,1.829),26.14,.084)
 old=CAMS['door']
 capture('hinges','204 · 后门合拢',old.location[:],old.location+old.rotation_euler.to_quaternion()@Vector((0,0,-3.)),old.data.lens,.271,old.data.shift_y)
 capture('arrive','西梯 · 走上三层',(-62.095,158.392,10.803),(-62.561,152.173,11.298),18.825,.523)
 assert len(CAMS)==75
 for f in sc.animation_data.action.fcurves:
  if f.data_path=='view_settings.exposure':
   for key in f.keyframe_points:key.interpolation='CONSTANT'
   f.update()
 note=bpy.data.texts.get('00 · 打开前先读我')
 old=note.as_string().replace('六扇活动门扇的原点放在合页上。选中后按 R Z 可绕轴开合，Alt R 关门。\n后门转角取负值，前门取正值。默认开角存放在物件自定义属性中。','全校场景的六扇活动门由「00 二层课堂操作台」控制。\n二层剖视仍可选中门扇后按 R Z 旋转，Alt R 关门。')
 intro="""可 操 作 版    /    教室、走廊与楼梯

打开时对准 204 教室。在底部时间轴的当前帧输入序号，按回车看其他机位。
第 1 帧看全校。第 8 至 10 帧依次看教室、南廊和西梯。第 75 帧看三层出口。
第 66 至 73 帧每两帧一组。分别看推拉绿板、窗帘、卷幕和英语课件的变化。
第 74 帧合上三间教室的前后门，可以与第 41 帧比较。按 F12 看透光和室内灯。

动手操作
① 在右上角的大纲视图中搜索「操作台」。选择「00   二层课堂操作台」。
② 在右下的物体属性中展开「自定义属性」。也可在三维视图中按 N，在「条目」中找属性。
③ 拖动数值或点击输入。初始已选中操作台。所有设置都在本文件内。
④ 第 1 至 65 帧可自由调节。第 66 至 75 帧需要先把「00  机位预设」改成 0 才能自由调节全部部件。
⑤ 恢复默认数值时可右键选「重置为默认值」。剖视场景是单独的教学剖面，保留初版板书。

前后门为 0 至 90 度。北窗合帘为 0 至 100，影响对应教室四幅布帘及挂环。
204 和 202 的「露出屏幕」是推拉板的开合百分比。203 的「投影展开」控制卷幕。
卷幕完全落下才会亮起诗文投影。顶灯亮度为初始功率的百分比。
吊扇和壁扇以转每分钟计，扇叶朝向随帧号更新。定机位文件中每帧都有独立构图。
单独的 HH3-Walk.blend 文件保留连续运动的十段镜头，使用细化前的教室状态。

操作机构、额外课件与设备细节为演示设计。楼层与班号请以学校实际安排为准。

"""
 note.clear();note.write(intro+old)
 idx=bpy.data.texts.get('01 · 机位目录')
 idx.clear()
 for scene in (sc,next(q for q in bpy.data.scenes if q!=sc)):
  idx.write(scene.name+'\n\n'+''.join(f'{m.frame:02d}    {m.camera.name[4:]}\n'for m in sorted(scene.timeline_markers,key=lambda m:m.frame)if m.camera)+'\n')
 for text in (note,idx):text.current_line_index=0;text.current_character=0
 sc['课堂操作']='选择大纲视图中的「00 二层课堂操作台」，在物体属性的自定义属性中调整。'
 sc.render.filepath='//renders/HH3_Studio_'
 for ob in list(bpy.context.selected_objects):ob.select_set(False)
 master.select_set(True);bpy.context.view_layer.objects.active=master
 for scr in bpy.data.screens:
  for a in scr.areas:
   v=a.spaces.active
   if a.type=='TEXT_EDITOR':
    v.text=note;v.show_word_wrap=True;v.top=0
   if a.type=='PROPERTIES':v.context='OBJECT'
   if a.type=='VIEW_3D':
    if scr.name.startswith('Layout'):
     v.use_local_camera=False;v.region_3d.view_perspective='CAMERA'
     v.region_3d.view_camera_zoom=14.82
    v.overlay.show_overlays=False
 for frame in (65,66,67,68,69,70,71,72,73,74,75,8):
  sc.frame_set(frame);bpy.context.view_layer.update()
  f=sc.camera
  assert int(f.name[:2])==frame
  assert abs(sc.view_settings.exposure-f['exposure'])<.0001,(f.name,sc.view_settings.exposure,f['exposure'])
  x=pickobj('204 · 活动绿板 · 左板').location.y
  t=pickobj('204 · 左窗 · 左扇').data.shape_keys.key_blocks['合帘'].value
  y=pickobj('203 · 投影幕布').scale.z
  z=pickobj('202 · 活动绿板 · 左板').location.y
  a=degrees(pickobj('204 · 活动门扇 · 后门').rotation_euler.z)
  log('POSE',f.name,'204',round(x,3),'curtain',round(t,3),'203',round(y,3),'202',round(z,3),'door',round(a,2))
  if frame==67:assert x>160.
  if frame==66:assert x<160.
  if frame==68:assert abs(t)<.001
  if frame==69:assert abs(t-1.)<.001
  if frame==71:assert abs(y-1.)<.002
  if frame==72:assert z<160.
  if frame==73:assert z>160.
  if frame==74:assert abs(a)<.001
  if frame==8:assert abs(a+87.)<.01
 assert all(c.driver.is_valid and c.driver.is_simple_expression for c in drivers)
