# SPDX-License-Identifier: GPL-3.0-or-later
zone('17   东翼 · 地理课堂与南廊尽端机位')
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
def localcam(name,caption,at,to,lens,ev=.19,sy=0):
 record(name,caption,loc(*at),loc(*to),lens,ev,sy)
localcam('geodoor','东翼 · 从外廊进入 210',(5.648,-3.817,1.605),(.721,-2.781,1.359),20.483,.188,.071)
localcam('georoom','210 · 一堂怀化地理课',(-.418,-3.856,1.696),(.018,3.274,1.347),22.239,.248,.023)
localcam('geochart','地形图和等高线课件',(-.003,2.756,1.867),(.0,4.098,1.822),16.216,.105,.001)
localcam('georeal','地形沙盘 · 等比例',(-1.562,2.076,2.288),(tx-.049,ty-.118,tz+.022),27.655,.055)
localcam('geohigh','地形沙盘 · 高差放大',(-1.562,2.076,2.288),(tx-.049,ty-.118,tz+.022),27.655,.055)
localcam('globeasia','东经 110 度 · 怀化',(.924,2.136,1.934),(px,py,pz-.073),30.124,.118)
localcam('globeamericas','地球仪 · 西经 70 度',(.924,2.136,1.934),(px,py,pz-.073),30.124,.118)
localcam('geonotes','地理练习 · 等高线判读',(-1.523,-2.012,1.362),(-1.453,-1.382,.801),38.8,.127)
localcam('georear','210 · 讲台向后望',(2.427,3.63,1.787),(-.418,-1.841,1.286),20.297,.173,.021)
localcam('geoside','东窗旁 · 课堂一角',(-3.883,-2.096,1.517),(.531,2.342,1.307),20.74,.178)
localcam('geopond','东翼 · 隔着西窗看半月池',(3.447,.958,1.573),(7.74,1.017,.491),23.066,.092,.046)
record('tip','东翼 · 南端楼梯与落地窗',(17.699,119.922,8.054),(11.34,121.039,8.255),20.606,.354,.017)
record('backwing','沿东翼往回走',(9.164,122.995,8.016),(9.562,143.707,7.609),21.614,.188,.023)
sc.frame_end=len(CAMS)
assert sc.frame_end==100
for fc in sc.animation_data.action.fcurves:
 if fc.data_path=='view_settings.exposure':
  for k in fc.keyframe_points:k.interpolation='CONSTANT'
  fc.update()
for m in sc.timeline_markers:
 assert m.camera and 'view_id'in m.camera
instructions="""东 翼 地 理 课    /    第 88 至 100 帧

210 是根据东翼开间推建的示范教室。课程、班号、教学设备、东翼南端楼梯与洗手区为建模创作。
选择「00   东翼地理课操作台」后，在物体属性的自定义属性中调整设备。
主楼西段三间课室仍使用另一个「00   二层课堂操作台」。

第 88 至 90 帧     从东翼外廊进后门，再看地形剖面与投影片
第 91 和 92 帧     怀化城区周边地形的原高差与夸张高差
第 93 和 94 帧     沿着倾斜地轴旋转地球仪，红点指向怀化附近
第 95 至 98 帧     学生练习、回望后排、窗边与半月池
第 99 和 100 帧    南端楼梯与临窗平台，回望东翼走廊

「00  机位演示」设为 0 后，91 至 94 帧也能按自己的数值调整高差和经度。
高差倍率为 1 时采用与水平相同的尺度。等高线和东西剖面线可一起关闭。
课件下拉为 100 时开启投影。地理教室另有两扇活动门、四组吊扇和四幅东窗帘。
所有讲义插图、等高线、地球仪海陆轮廓与教学场景都由 Blender 几何构件组成。

地形数据
地貌沙盘以怀化城区附近为中心，表示约东西 24 千米、南北 16 千米的范围。
源高程来自 Mapzen Terrain Tiles 中的 Skadi 全球高程数据。局部切平面换算，
适当平滑后按 125 米间距重采样。沙盘长 1.2 米，宽 0.8 米，高程基面为 200 米。
分层设色表达地势差异，线间高差为 100 米，A 至 B 是中间一行的东西向剖面。
地球仪使用 Natural Earth 地球自然海陆轮廓，省略国界。各图均为教学示意。
以上数据只用于教室内的地理教具，不构成校园的测绘数据或地质结论。
"""
t=bpy.data.texts.new('08 · 地理课堂与教具');t.use_fake_user=True;t.write(instructions);t.current_line_index=0;t.current_character=0
src=bpy.data.texts['02 · 照片与资料索引']
content=src.as_string().strip()+"""

210 的地形教学模型
Mapzen Terrain Tiles，Skadi，N27E109 与 N27E110
https://registry.opendata.aws/terrain-tiles/
https://s3.amazonaws.com/elevation-tiles-prod/skadi/N27/N27E109.hgt.gz
https://s3.amazonaws.com/elevation-tiles-prod/skadi/N27/N27E110.hgt.gz
Natural Earth，1:110m Physical Land，公有领域
https://www.naturalearthdata.com/downloads/110m-physical-vectors/110m-land/
详见「08 · 地理课堂与教具」。以上素材经过降采样、曲面三角化和风格化设色。
"""
src.clear();src.write(content);src.current_line_index=0;src.current_character=0
idx=bpy.data.texts['01 · 机位目录'];idx.clear()
for scene in [sc]+[s for s in bpy.data.scenes if s!=sc]:
 idx.write(scene.name+'\n\n'+''.join(f'{m.frame:02d}    {m.camera.name.split("  ",1)[-1]}\n'for m in sorted(scene.timeline_markers,key=lambda m:m.frame)if m.camera)+'\n')
idx.current_line_index=0;idx.current_character=0
sc['地理课堂']='第 89 帧看 210 地理课堂，91、92 帧看怀化沙盘，93、94 帧看地球仪。'
