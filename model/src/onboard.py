# SPDX-License-Identifier: GPL-3.0-or-later
import bpy,math
from mathutils import Euler
def index_text(s):
 data=[]
 for m in sorted(s.timeline_markers,key=lambda o:o.frame):
  if m.camera is not None:data.append(str(m.frame).rjust(2,'0')+'    '+m.camera.name[4:])
 return '\n'.join(data)
def presentation(scene,mode='campus'):
 iscut=mode=='section'
 whole=mode=='campus'
 section=next(s for s in bpy.data.scenes if '剖视' in s.name)
 for item in list(bpy.data.texts):
  if item.name.startswith(('00','01','02','03')):bpy.data.texts.remove(item)
 readme=bpy.data.texts.new('00 · 打开前先读我')
 if iscut:note='主教学楼二层西段  /  可编辑剖视\n\n这个文件独立包含两间示范教室、外廊和西梯。\n剖面在本地原点建立。楼顶、梁、部分侧墙与后墙以及吊灯已移除，方便观察各排课桌。'
 elif whole:note='迎丰中路校区  /  校园全景与室内剖视\n\n用窗口右上方的场景下拉框切换全校和二层剖视。\n全校场景保留楼板、门窗与屋顶，二层剖视另作切面，两个场景的课桌等部件共享网格。\n米制坐标。原点为田径场中心，X 轴沿球场长边，近似为东偏北 11°。'
 else:note='双塔教学楼  /  主楼与二层剖视\n\n本文件单独保留了主楼、外廊、楼梯和教室。背景与校园总图见全校文件。'
 intro="""怀 化 市 第 三 中 学
HUAIHUA  NO. 3  MIDDLE  SCHOOL

"""+note+"""

观  察
小键盘 0 或「视图 > 摄像机 > 活动摄像机」进入相机。
按左右方向键逐帧切换机位。每帧是一张静态构图，时间轴不代表连续动画。
按 F12 渲染当前画面。文件采用 Cycles、AgX 和自带降噪。
启动时显示材质固有色。实体模式不计算透光和室内灯，渲染后可见完整玻璃效果。
按 Shift Alt Z 或使用右上角的叠加层按钮可以重新显示辅助图形。
按小键盘 0 离开机位后，滚轮缩放，中键旋转，Shift 加中键平移。
点选物件后按小键盘小数点将视图聚焦到它。小键盘 / 可隔离所选物件。

编  辑
203 与 204 各有 56 套独立的桌椅。相同型号采用共享网格，位移和旋转各自独立。
要单改一把椅子的造型，先点数据属性中网格名称旁的用户数，把它转为单用户数据。
四扇活动门扇的原点放在合页上。选中后按 R Z 可绕轴开合，Alt R 关门。
后门转角取负值，前门取正值。默认开角存放在物件自定义属性中。
教室内外、课桌和文具按中文集合分组。室内书法、板书和图表均为网格。
"""
 if not iscut:
  intro=intro.replace('203 与 204 各有','202、203、204 各有').replace('四扇活动门扇','六扇活动门扇')
  intro+="""
导  览
先看相机目录。全校工程中第 8 至 13 帧为主教学楼，29 帧是课桌近景。
39、40 帧为语文课堂，41 至 46 帧为教室门边、南廊、楼梯转角等视角。
47 至 49 帧是多媒体英语课，50 至 53 帧看科教楼两间会议室，54 至 56 帧看宿舍样间。
第 57、58 帧切入雨后场景，第 59 至 65 帧显示晚自习和校园夜景。
切换天气时，世界环境、灯光、地面湿润程度和相机曝光都有关键帧。用 F12 看效果。
在大纲视图展开「01 教学楼」和「A02 二层」可找到教学空间。
要看某一层的内部结构，可在大纲视图里将其余楼层的集合暂时隐藏。
"""
 if whole:
  intro+="""
分区
01 教学楼   A02 二层   202、203、204 与西梯，A08 双塔和中央门厅
03 科教楼   C4 透镜实验室，C5 二楼会议室，C6 五楼会议室
04 图书馆   弧形阅览室
06 体育馆   篮球馆、看台和屋架
08 生活区   H3b 宿舍样间，H9 食堂
14 展示环境   远山、远景街区及接影面。它们在部分机位渲染时出现，默认在实体视图中隐藏。

性能提示
冠叶、排椅和文具均使用共享网格。显存不足时在大纲视图关掉「10 树木与花园」旁的眼睛，
这只影响视口。要在最终渲染里也隐藏该集合，请使用集合的相机开关。
"""
 intro+="""
还 原 范 围
根据公开照片与航拍建立的比例模型。外观采用不同时期可辨认的校园特征。
楼层、室内布局、班号、座位数、陈设与课程内容含推定设计，不能作为校舍实测图或施工依据。
校内照片可辨认蓝色、木色课桌和多块绿板。板书与练习为本模型创作。
照片未覆盖处按常见校园建筑补建，生活区部分楼栋与室内为示意。远景楼群是背景配景。
摄影资料未嵌入文件。打开工程无须字体、材质包、插件、联网或运行脚本。
"""
 readme.write(intro)
 idx=bpy.data.texts.new('01 · 机位目录')
 body=''
 if scene!=section:body+=scene.name+'\n\n'+index_text(scene)+'\n\n'
 idx.write(body+section.name+'\n\n'+index_text(section)+'\n')
 src=bpy.data.texts.new('02 · 照片与资料索引')
 src.write("""建 模 参 考

公开照片与报道跨越不同年份。仅按画面目视特征、田径场比例和道路关系推估形体。
以下资料用于比照。原照片、地图和原网页分别归各自权利人所有。

怀化市教育局    校史与体育设施
https://jyj.huaihua.gov.cn/sjyj/c110021/201001/1aff126d85184a4c9e28159771808c69.shtml

装备小唐    校园航拍全景，2021 年
https://www.720yun.com/t/a1vkzbfqOih

校园招生资料    教室和外廊布置、科教楼、会议室与食堂
https://www.sohu.com/a/299177547_795403

主楼立面    公开影像封面
https://www.bilibili.com/video/BV1NCa16WEN3/
食堂门廊    公开影像封面
https://www.bilibili.com/video/BV1joE469Eqd/

维基共享资源    校门
https://commons.wikimedia.org/wiki/File:怀化市第三中学大门.jpg
校门与校园活动
https://www.meipian.cn/5duo1y23
https://www.meipian.cn/3fr9pkbj
https://www.meipian.cn/5qgnbndr

华声在线    体育馆
https://hsjy.voc.com.cn/news/202309/28677117.html
体育馆内景
https://www.meipian.cn/3na3uhei

住宿条件    公开问答的检索摘要，仅作上下铺、空调与盥洗配置参考
https://www.zhihu.com/question/328734817

道路与边界参照    © OpenStreetMap contributors，ODbL
https://www.openstreetmap.org/way/689397411
https://www.openstreetmap.org/copyright
卫星影像参照    Esri World Imagery 及其数据提供者
https://www.arcgis.com/home/item.html?id=10df2279f9684e4a9f6a7f08febac2a9

字形参考    Noto Sans CJK SC、Noto Serif CJK SC、Ma Shan Zheng
网格字形在 Blender 中生成，主文件不需要另装字体。""")
 bpy.context.window.scene=scene
 for s in bpy.data.scenes:
  s.frame_set(s.frame_start)
  s.camera=sorted([m for m in s.timeline_markers if m.camera],key=lambda m:m.frame)[0].camera
  s['浏览']='在相机视图中，用左右键切换固定机位。按 F12 渲染。'
  s['模型性质']='多时期影像参照与推定设计。尺寸、室内陈设与班号仅供展示。'
  s.world.color=(.119,.132,.149)
  for layer in s.view_layers:
   for ob in layer.objects:
    if ob.select_get(view_layer=layer):ob.select_set(False,view_layer=layer)
   layer.objects.active=None
  s.display.shading.light='STUDIO';s.display.shading.studio_light='paint.sl'
  s.display.shading.color_type='MATERIAL'
  s.display.shading.show_object_outline=False
  s.display.shading.show_cavity=True;s.display.shading.cavity_type='BOTH'
  s.display.shading.curvature_ridge_factor=1.08;s.display.shading.curvature_valley_factor=1.16
  s.display.shading.show_specular_highlight=True
 for scr in bpy.data.screens:
  for ar in scr.areas:
   v=ar.spaces.active
   if ar.type=='VIEW_3D':
    v.clip_start=.021 if iscut else .037;v.clip_end=340 if iscut else 3500
    v.use_local_camera=False;v.camera=scene.camera
    v.region_3d.view_location=(0,0,1) if iscut else ((-17,111,4.)if whole else(-35.5,154.8,11.))
    v.region_3d.view_distance=22.1 if iscut else (522 if whole else 115)
    v.region_3d.view_rotation=Euler((math.radians(49),0,math.radians(-17 if iscut else -26))).to_quaternion()
    v.region_3d.view_perspective='CAMERA' if scr.name.startswith('Layout') else 'ORTHO'
    v.region_3d.view_camera_zoom=17.38
    v.shading.type='SOLID';v.shading.light='STUDIO';v.shading.studio_light='paint.sl'
    v.shading.color_type='MATERIAL';v.shading.show_cavity=True;v.shading.cavity_type='BOTH'
    v.shading.curvature_ridge_factor=1.08;v.shading.curvature_valley_factor=1.16
    v.shading.show_specular_highlight=True;v.shading.show_object_outline=False
    v.shading.background_type='WORLD';v.overlay.show_overlays=False
    v.lock_camera=False;v.show_gizmo=True
   elif ar.type=='PROPERTIES':v.context='SCENE'
   elif ar.type=='TEXT_EDITOR':
    v.text=readme;v.show_word_wrap=True;v.show_line_numbers=False;v.top=0;v.font_size=13
 for t in [readme,idx,src]:
  t.current_line_index=0;t.current_character=0;t.use_fake_user=True
 bpy.context.preferences.filepaths.save_version=0
 bpy.context.view_layer.update()
