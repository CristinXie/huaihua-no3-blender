# SPDX-License-Identifier: GPL-3.0-or-later
# A warm neutral tabletop and cameras whose target points follow the bay spacing.
relocate(sun,LIGHT)
sun.location=(-19,-21,44)
sun.data.angle=radians(6.2);sun.data.energy=3.78
sun.rotation_euler=Vector((.455,.793,-1.17)).to_track_quat('-Z','Y').to_euler()
sc.unit_settings.system='METRIC';sc.unit_settings.length_unit='METERS'
sc.render.engine='CYCLES'
sc.render.fps=24;sc.render.fps_base=1;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB'
sc.render.resolution_x=2880;sc.render.resolution_y=1800;sc.render.resolution_percentage=100
sc.render.filepath='//renders/Floor_'
sc.cycles.samples=40;sc.cycles.use_denoising=True;sc.cycles.sample_clamp_indirect=4.
sc.cycles.max_bounces=6;sc.cycles.diffuse_bounces=3;sc.cycles.glossy_bounces=2;sc.cycles.transparent_max_bounces=9
sc.cycles.adaptive_threshold=.025;sc.render.use_stamp=False
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
def soft(name,loc,dest,energy,w,d,color):
 dt=bpy.data.lights.new(name,'AREA');dt.energy=energy;dt.shape='RECTANGLE';dt.size=w;dt.size_y=d;dt.color=rgb(color)
 o=link(unlinked(dt,name),LIGHT);o.location=loc;o.rotation_euler=(Vector(dest)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 return o
soft('低光侧 · 柔光',(17,-4,13),(3,0,2),1350,16.,8.5,'E9F3FF')
soft('衬底反射',(-4,14,14),(1,.6,1.4),1430,19.,9.,'FFF4DD')
zone(LIGHT)
with part('模型承影面 · 暖灰白')as p:
 quad(0,0,-.631,331.6,258,'sPaper')
p.o.hide_select=True
# Interior lighting operates only when the roof is closed.
for o in [k for k in sc.objects if k.type=='LIGHT' and k.get('分层')=='light']:
 for prop in ('hide_viewport','hide_render'):
  fc=next(c for c in o.animation_data.drivers if c.data_path==prop)
  v=fc.driver.variables.new();v.name='a';v.type='SINGLE_PROP'
  t=v.targets[0];t.id_type='OBJECT';t.id=effective;t.data_path='["angle"]'
  fc.driver.expression+=' or a>20.0'
CAMS={}
def camera(key,name,loc,focus,ortho=None,lens=36,ex=-.29,shift=0,track_bay=None,production=False):
 n=len(CAMS)+1;label0='%02d  '%n+name
 d=bpy.data.cameras.new(label0);d.lens=lens;d.sensor_width=36;d.passepartout_alpha=1;d.display_size=.352
 d.clip_start=.022;d.clip_end=400
 if ortho is not None:d.type='ORTHO';d.ortho_scale=ortho
 d.shift_y=shift
 o=link(unlinked(d,label0),LENS);o.location=loc
 o.rotation_euler=(Vector(focus)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 o['view_id']=key;o['exposure']=ex;o['机位索引']=n
 CAMS[key]=o
 sc.timeline_markers.new(label0,frame=n).camera=o
 sc.view_settings.exposure=ex;sc.view_settings.keyframe_insert('exposure',frame=n)
 if track_bay:
  i=BAYS.index(track_bay)
  drive(o,'location',f'{loc[0]:.9f}+g*({i-1.5})',[value('g','space')],0)
 if production:
  drive(d,'ortho_scale','36.5 + 4.7*g + 0.043*a',[value('g','space'),value('a','angle')])
  drive(o,'location',f'{loc[2]}+0.043*a',[value('a','angle')],2)
  drive(o,'location',f'{loc[1]}+0.016*a',[value('a','angle')],1)
 return o
def baycam(k,key,name,vec,look,w=None,lens=36,ex=-.26):
 base=Vector((C[k]-OX,0,0))
 return camera(key,name,base+Vector(vec),base+Vector(look),w,lens,ex,track_bay=k)
camera('complete','切开廊窗 · 二层总览',(-7.72,-33.4,40.03),(0,-.259,1.096),37.76)
camera('plan','平面 · 三室与西梯',(0,-.614,54),(0,-.614,0),34.23,ex=-.298)
camera('spread','沿柱网拉开 · 四段',(-7.24,-34.3,38.91),(0,-.426,1.213),44.4)
camera('service','掀盖 · 机电层',(-6.4,-45.,34.6),(0,1.152,5.76),50.1,ex=-.21)
camera('closed','合起楼盖',(9.53,-31.06,23.98),(0,-.426,1.54),38.1,ex=-.32)
baycam('204','math','204 · 向讲台看',(-13.02,-9.117,16.87),(.24,-.18,1.109),19.34)
baycam('203','verse','203 · 诗文板书',(-11.82,-8.1,19.77),(.01,-.386,1.01),19.72)
baycam('西梯','flight','西梯 · 二十二级踏步',(12.374,-10.027,14.582),(0,-.415,1.913),17.82)
baycam('202','english','202 · 英语课堂',(-11.108,-6.958,19.311),(.101,-.282,1.206),19.50)
camera('windows','廊窗与木门',(-8.029,-37.1,18.28),(0,-.91,1.27),37.23)
baycam('西梯','profile','转角平台 · 侧剖面',(18.82,-4.341,7.819),(0,-.43,1.975),16.082)
baycam('204','porch','二层南向外廊',(-3.594,-4.438,1.601),(5.46,-3.713,1.202),None,20.62,.196)
baycam('204','seat','座位 · 课本与水壶',(-4.196,-.642,2.399),(-2.643,.112,.896),None,34.65,-.147)
baycam('204','open','204 · 吊装机构',(-11.19,-19.47,17.84),(.17,6.995,9.71),24.63,ex=-.494)
baycam('203','poem','语文教室 · 栏边看讲台',(-3.749,1.967,1.631),(4.04,1.495,1.139),None,20.89,.212)
camera('lift','拆解动作 · 从第 16 帧播放',(-6.42,-46.14,32.719),(0,-.723,1.23),36.5,ex=-.27,production=True)
run(folder/'fit.py')
sc.frame_start=1;sc.frame_end=255;sc.frame_set(1);sc.camera=CAMS['complete']
if sc.animation_data and sc.animation_data.action:
 for c in sc.animation_data.action.fcurves:
  if c.data_path=='view_settings.exposure':
   for key in c.keyframe_points:key.interpolation='CONSTANT'
for k in sc.objects:
 if k.select_get():k.select_set(False)
desk.hide_select=False;desk.select_set(True);bpy.context.view_layer.objects.active=desk
for screen in bpy.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   for v in a.spaces:
    if v.type!='VIEW_3D':continue
    v.overlay.show_overlays=False;v.shading.type='SOLID';v.shading.color_type='MATERIAL'
    v.shading.light='STUDIO';v.shading.studio_light='paint.sl';v.shading.show_cavity=True
    v.shading.cavity_type='WORLD';v.shading.curvature_ridge_factor=1.;v.shading.curvature_valley_factor=1.
    v.clip_start=.018;v.clip_end=444;v.camera=sc.camera
    v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=11.9;v.region_3d.view_camera_offset=(0.,0.)
  elif a.type=='PROPERTIES':
   try:a.spaces.active.context='OBJECT'
   except:pass
sc['打开方式']='第 1 至 15 帧依次查看各机位。拖到 16 帧，按空格观看连续拆解和合拢。'
sc['手动控制']='选 00 拆解操作台 → 物体属性 → 自定义属性 → 时间轴预设改成 0。'
sc['口径']='根据校园影像推建，用于建筑展示。班号、座次、开间、室内陈设含设计推定。分段、合页及铭牌用于模型演示。'
n=bpy.data.texts.new('01  二层西段 · 拆解说明')
n.write("""怀化三中   /   主教学楼二层西段
三间教室、南向外廊和西梯，独立 Blender 工程，无外部依赖。

第 1 至 15 帧各为一个独立机位。第 16 至 255 帧为十秒连续拆解演示。
1  总剖轴测        2  座位平面       3  横向拆分       4  机电掀盖
5  合盖            6  数学教室       7  语文教室       8  楼梯
9  英语教室       10  门扇与采光窗  11  西梯侧面      12  南廊
13 座位特写       14  204 机电层    15  语文课堂      16  从此处按空格

手动操作
在右上角大纲视图选中「00   拆解操作台」。在右下的物体属性展开自定义属性。
把「00 时间轴预设」改为 0。再调整间距、掀盖角度、吊装架间距、顶板及窗台。
从第 1、3、4 帧手动操作，整体视野更宽。手动掀盖请把「显示屋盖」设为 1。
「01   课堂操作台」控制六扇门、四块活动绿板、语文投影幕、北窗窗帘、壁扇和吊扇。
选择「显示屋盖」才能看到吊装组件。保留廊窗时，廊侧为完整的门窗和班牌。
「单独展示」为 0 时显示全部，1 西梯，2 数学，3 语文，4 英语。
「剖开教室后墙」切换展板与齐腰低墙。机电架与顶板分开后自动显示深色衬板，关闭铭牌可去掉衬板。
台板、门、桌、椅、窗帘和黑板分属不同层级，座椅和桌子可逐件平移。
四个分段分别挂在自己的定位轴下，大纲视图可按分区开关部件。F12 渲染当前视图。

比例与参考
以多年份公开校园照片、航拍和场地比例推建。完整参考链接见 HH3-Studio.blend。
器具、布局、班号和具体尺寸含推定。拆装、折转轴、深色衬板、剖窗和文字标记属于模型展示设计。
分区开间和 3.72 米层高均为建模取值，不能当作校舍实测记录。
""")
