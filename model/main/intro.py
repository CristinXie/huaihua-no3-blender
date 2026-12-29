# SPDX-License-Identifier: GPL-3.0-or-later
# Keep the one-file edition navigable in a standard Blender installation.
notes=bpy.data.texts.get('00 · 打开前先读我')
base=notes.as_string()
new="""怀 化 三 中    /    迎丰中路校区
立刻查看   从右上角场景下拉框切换五个场景。在下方时间轴输入帧号后按回车。
打开后是 01 场景的 204 教室。第 9 帧看南廊，第 10 帧看西梯，第 1 帧看全校。
按 F12 渲染当前机位。默认实体显示用于编辑，实际玻璃、灯光与阴影以渲染为准。

场景速查
01   校园与课堂     87 个机位。第 8 至 13、39、47、66 至 87 帧聚焦主楼。
02   主楼分层       第 2 帧逐层拉开，第 3 帧整层平面，第 5 帧西段，第 6 帧东翼。
03   西段拆解       第 1 帧三间教室，第 8、11 帧西梯，第 12 帧外廊。
                    第 16 帧按空格播放 10 秒的掀盖与合拢演示。
04   二层剖视       5 个机位。203、204 两间教室和西梯的静态剖视。
05   主楼漫游       第 1 帧按空格。24 帧每秒，共 50 秒。第 631 帧开始上楼。
                    从第 1027 帧起是晚自习。声音仅在导出的影片里。

可操作场景
01   选择「00   二层课堂操作台」。物体属性中的自定义属性控制门、板书、布帘和风扇。
02   选择「00   主楼分层操作台」。第 2 帧把时间轴预设改成 0，调节层间距离与楼层范围。
03   选择「00   拆解操作台」。把时间轴预设改成 0，调节分段、剖切方向和掀盖角度。
     同一个场景中的「01   课堂操作台」仍可以操作教室家具和设备。
04   静态场景中的门保留铰链原点。可选中门扇后按 R、Z 旋转。
需要查看整个视图时按小键盘 0 退出相机，再按 Home。单独查看选区可按小键盘 /。
这份文件不需要外链材质、贴图、插件或启用 Python。部分几何数据跨场景共享。
希望只修改一个实例时，请先将物体数据独立化。05 和 04 保留较早的课堂布置。

文档
「01 · 机位目录」含全校和二层静态剖视的帧号。
「02 · 照片与资料索引」注明影像出处和建模口径。
「04 · 主教学楼分层说明」「05 · 二层西段拆解说明」「06 · 漫游说明」分别针对场景 02、03、05。
本模型依据多年份公开照片和场地比例推建。室内陈设、端厅用途、班号、楼层与尺寸含推定。
分段、掀盖、彩色衬板和楼层标牌用于展示，不能作为建筑实测、工程或校方记录。

────────────────────────
"""
base=base.replace('单独的 HH3-Walk.blend 文件保留连续运动的十段镜头，使用细化前的教室状态。','场景 05 包含连续运动的十段镜头，使用细化前的教室状态。')
base=base.replace('第 66 至 75 帧需要先把','第 66 至 87 帧需要先把')
notes.clear();notes.write(new+base)
notes.current_line_index=0;notes.current_character=0
for name in ['01 · 机位目录','02 · 照片与资料索引']:
 note=bpy.data.texts.get(name)
 if note:note.current_line_index=0;note.current_character=0
for screen in bpy.data.screens:
 for area in screen.areas:
  v=area.spaces.active
  if area.type=='VIEW_3D':
   v.use_local_camera=False;v.camera=primary.camera
   v.clip_end=5500;v.clip_start=.019
   v.overlay.show_overlays=False;v.shading.type='SOLID';v.shading.color_type='MATERIAL'
   v.shading.light='STUDIO';v.shading.studio_light='paint.sl';v.shading.show_cavity=True
   v.shading.cavity_type='WORLD';v.shading.curvature_ridge_factor=1.09
   if screen.name.startswith('Layout'):
    v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=13.2;v.region_3d.view_camera_offset=(0.,0.)
  elif area.type=='PROPERTIES':
   try:v.context='OBJECT'
   except:pass
  elif area.type=='TEXT_EDITOR':
   v.text=notes;v.show_word_wrap=True;v.top=0
primary['五个场景']='右上角切换校区、主楼分层、教室拆解、静态剖视、连续漫游。'
primary['重点帧号']='1 总图   8 教室   9 走廊   10 西梯   75 上楼   78 端梯   81 东翼'
primary.render.filepath='//renders/HH3_Campus_'
stack.render.filepath='//renders/HH3_Levels_'
four.render.filepath='//renders/HH3_Class_'
cutaway.render.filepath='//renders/HH3_Wing_'
walk.render.filepath='//renders/HH3_Walk_'
activate(primary,8)
