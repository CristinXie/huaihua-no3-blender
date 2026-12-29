# SPDX-License-Identifier: GPL-3.0-or-later
zone('16   教学楼端厅与走廊 · 机位')
def record(key,caption,at,target,lens,ev=.12,shift=.0):
 n=len(CAMS)+1
 label=f'{n:02d}  '+caption
 d=bpy.data.cameras.new(label);d.lens=lens;d.sensor_width=36
 d.clip_start=.029;d.clip_end=3000;d.passepartout_alpha=1;d.display_size=.351
 d.shift_y=shift
 cam=link(unlinked(d,label))
 cam.location=at;cam.rotation_euler=(Vector(target)-Vector(at)).to_track_quat('-Z','Y').to_euler()
 cam['view_id']=key;cam['exposure']=float(ev);CAMS[key]=cam
 sc.timeline_markers.new(label,frame=n).camera=cam
 sc.view_settings.exposure=ev;sc.view_settings.keyframe_insert('exposure',frame=n)
record('reversecorr','二层南廊 · 回望端厅',(-79.793,152.633,8.006),(-87.89,151.674,7.509),19.04,.221,.021)
record('westlobby','西端 · 连廊采光厅',(-83.896,153.126,8.081),(-88.027,147.578,7.758),17.843,.188,.048)
record('endstair','西端 · 窗边梯段',(-87.917,151.522,8.009),(-88.978,158.97,8.364),19.25,.411,.036)
record('hallview','西端 · 回看南廊',(-89.664,152.651,7.941),(-78.027,152.633,7.737),19.887,.163)
record('eastturn','东翼 · 走廊转角',(6.454,153.615,8.082),(10.511,150.29,7.856),18.835,.172)
record('eastwalk','东翼 · 朝向半月池',(9.128,150.16,8.061),(9.243,123.99,7.016),21.458,.105)
record('eastlobby','东端 · 采光厅',(10.437,153.007,8.02),(16.798,152.945,7.823),19.885,.119)
record('towest','西端 · 纵向楼梯',(-89.991,161.628,9.874),(-88.343,154.146,10.383),17.938,.331)
record('reading','西端 · 阅读角',(-86.968,153.504,8.058),(-87.021,146.995,7.756),19.674,.272,.038)
record('readtable','阅读桌与窗下书架',(-85.684,149.557,7.881),(-84.981,146.187,7.093),22.184,.124)
record('prep','西端 · 备课室示意',(-83.481,155.572,7.982),(-85.312,159.486,7.416),19.976,.426)
record('elbow','东翼 · 回看主楼',(9.297,146.591,8.048),(9.428,153.576,7.776),19.124,.188)
sc.frame_end=len(CAMS)
for fc in sc.animation_data.action.fcurves:
 if fc.data_path=='view_settings.exposure':
  for key in fc.keyframe_points:key.interpolation='CONSTANT'
  fc.update()
sc.name='怀化三中 · 迎丰中路校区' if studio else '怀化三中 · 迎丰中路校区 · 端厅'
sc.render.filepath='//renders/HH3_Complete_'
note=bpy.data.texts.get('00 · 打开前先读我')
old=note.as_string()
addition="""主楼端厅与转角    /    补充机位
第 76 至 79 帧沿南廊向西，依次看端窗、临窗阅读角、端部楼梯和回廊。
第 80 至 82 帧为东翼转角、东翼走廊和东端采光厅。第 83 帧从平台看回梯段。
第 84、85 帧看阅读角与桌面细节。第 86 帧看备课室示意。第 87 帧看主楼转角。
主楼西梯位于 203 与 202 之间，端部楼梯位于建筑两端。第 10 和 78 帧看的是不同楼梯。
补充空间根据外观比例设计，端厅用途、标识、备课室分隔和室内陈设均为推定。
作品呈现跨年份的场景，尺寸和布局未经实测，不能用作校方资料或工程图。

"""
if studio:
 ix=old.find('动手操作')
 note.clear();note.write(old[:ix]+addition+old[ix:])
 note.current_line_index=0;note.current_character=0
 sc['新增机位']='76 至 87 帧展示西端采光厅、东翼转角和端部楼梯。'
idx=bpy.data.texts.get('01 · 机位目录');idx.clear()
for scene in (sc,next(q for q in bpy.data.scenes if q!=sc)):
 idx.write(scene.name+'\n\n'+''.join(f'{m.frame:02d}    {m.camera.name[4:]}\n'for m in sorted(scene.timeline_markers,key=lambda m:m.frame)if m.camera)+'\n')
idx.current_line_index=0;idx.current_character=0
