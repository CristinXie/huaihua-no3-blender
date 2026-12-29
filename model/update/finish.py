# SPDX-License-Identifier: GPL-3.0-or-later
"""No automatic scripts, installed extensions, reference image paths or font links are needed by the saved model."""
for ff in list(db.fonts):
 if not any(o.type=='FONT' and o.data.font==ff for o in db.objects):db.fonts.remove(ff,do_unlink=True)
def finished():
 log('原始场景',[(s.name,len(s.objects),s.frame_current)for s in db.scenes])
 assert len(db.scenes)==8
 assert len(sc.timeline_markers)==190
 assert not db.fonts and not db.libraries
 assert not any(o.type=='FONT'for o in db.objects)
 # Add a compact in-file map and keep every earlier scene and set of timeline markers.
 log('文本',list(db.texts.keys())[:8])
 info=db.texts.new('00  实景修订 · 阅读我.txt')
 info.write("""怀化市第三中学  |  迎丰中路校区
实景修订版    ·    七张校园照片

打开后显示场景 08 的第 4 帧，从蓝色跑道望向西楼。
在 Blender 顶部选择场景，再到时间线输入帧号。数字键盘 0 切换相机，F12 渲染。
默认实体视图用材质色显示几何。玻璃、砖缝、灯光和跑道纹理可在渲染中查看。

07   实景对照 · 竖幅      08   实景对照 · 横幅
同一套模型按照片顺序设置两种画幅。照片 1、2、5、6、7 的原比例在 07，照片 3、4 的原比例在 08。

  1    沿五道蓝跑道看知味堂
  2    定慧楼山墙与高考冲刺誓词
  3    篮球架、旗台和西楼蓝色窗带
  4    南翼、跑道和西楼
  5    高三部入口正对面的倒计时屏
  6    广场、半月池与科教楼天文圆顶
  7    入口斜坡上来后左侧的桐林书屋

08 的补充机位
  8    桐林书屋室内
  9    知味堂正面及两侧题联
 10    东院红楼与运动场俯视
 11    入口坡顶与书屋位置关系
 12    从高三部入口向里看倒计时屏
 13    从广场看科教楼立面
 14    桐林书屋窗边与借阅处
 15    定慧楼誓词和楼牌正面

01   完整校区和主教学楼
  8    204 教室          9    二楼南廊         10    楼梯
  125  301 教室的四扇绿板与八角静字牌
  201 至 211、301 至 311、401 至 411、501 至 511、601 至 611 可按房号定位。
02 至 04 保留主教学楼分层和剖视，05 为主楼日景至黄昏漫游，06 是从 204 经楼梯到 301 的课间步行。

模型编辑
07 高三部下的 G1 是知味堂，G2 是运动场。G3 至 G5 包含西楼、北翼与南翼，G5 内单列倒计时和标语。
G6 是定慧楼，誓词按行分为独立物体。G7 是场边绿化与设施。
桐林书屋位于 09 校门与入校大道下的 I4。天文圆顶和科教楼在 03，广场地面与绿化在 02。
05 的广场与科教楼同步了实景几何，采用独立的日景和黄昏动画材质。
01、06 和实景对照场景共用校园主体。修改其中一个场景的建筑会同步到其他共用场景。
本文件所有文字均为轮廓网格。倒计时屏按照片保留 2026 年 8 月 19 日 16:02:42 和 291 天，为静态重现。

取材与精度
知味堂楼名和两侧题联、书屋方位、倒计时屏朝向按补充说明确定。左联“生如逆旅 一苇以航”，右联“心之所向 素履以往”。
建筑尺度、局部楼层、背面、树位、外立面小字与相机焦距按照片及既有模型推定。书屋室内和展板为示意。
远景建筑仅作环境参照。本模型适用于视觉展示与空间浏览，无测绘精度。
""")
 info.use_fake_user=True
 prior=db.texts.get('00 · 打开前先读我')
 if prior:prior.from_string('实景修订版新增场景 07 和 08。实景机位及精度说明见「00  实景修订 · 阅读我.txt」。以下为原版操作指南。\n\n'+prior.as_string())
 for s in stills:s['导览文本']=info.name
 for stage in stills:
  d=stage.display.shading
  d.background_type='WORLD';d.light='STUDIO';d.studio_light='paint.sl'
  d.color_type='MATERIAL';d.show_specular_highlight=True;d.show_cavity=True;d.cavity_type='WORLD'
  d.cavity_ridge_factor=.516;d.cavity_valley_factor=.72;d.show_object_outline=False
  stage.display.render_aa='8'
 for so in (sc,*stills):so['实景修订']='按七幅实景新增校准机位，详见文本编辑器中的 00  实景修订 · 阅读我.txt'
 ctx.window.scene=stills[1]
 s=ctx.window.scene
 def assign_camera(s,i):
  s.frame_set(i)
  s.camera=next(m.camera for m in s.timeline_markers if m.frame==i)
 assign_camera(stills[0],1);assign_camera(s,4)
 ctx.view_layer.update()
 for screen in db.screens:
  for ar in screen.areas:
   if ar.type=='VIEW_3D':
    view=ar.spaces.active;view.clip_start=.078;view.clip_end=2700
    view.use_local_camera=False
    view.region_3d.view_location=(150.,109.,9.89)
    view.region_3d.view_distance=97.6
    view.region_3d.view_rotation=Euler((radians(51.),0.,radians(-18))).to_quaternion()
    view.region_3d.view_perspective='CAMERA'
    view.region_3d.view_camera_zoom=3.7
    view.region_3d.view_camera_offset=(0.,0.)
    view.shading.type='SOLID';view.shading.light='STUDIO';view.shading.studio_light='paint.sl'
    view.shading.color_type='MATERIAL';view.shading.show_cavity=True;view.shading.cavity_type='WORLD'
    view.shading.background_type='WORLD';view.shading.cavity_ridge_factor=.516;view.shading.cavity_valley_factor=.72
    view.shading.curvature_ridge_factor=1.08;view.shading.curvature_valley_factor=1.263
    view.overlay.show_overlays=False
    view.shading.show_specular_highlight=True;view.shading.show_object_outline=False
   if ar.type=='TEXT_EDITOR':ar.spaces.active.text=info
   if ar.type=='PROPERTIES':
    try:ar.spaces.active.context='SCENE'
    except:pass
 ctx.view_layer.update()
 log('清理后数据',len(db.meshes),len(db.materials),len(db.objects),'images',[(im.name,im.packed_file!=None)for im in db.images][:10], 'fonts',len(db.fonts))
 # Preserve the first six scenes, animation and actions by name.
 assert db.objects.get('桐林书屋') and db.objects.get('知味堂')
 assert all(q in sc.objects and q in s.objects for q in ('知味堂','桐林书屋','倒计时 · 291','左翼 · 科教楼立字'))
 path=R/'locked.blend'
 ctx.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
 log('工程保存',path,path.stat().st_size)
if production:finished()
