# SPDX-License-Identifier: GPL-3.0-or-later
"""Dedicated native scene for two 40 s paths. Share the campus, including camera-independent lights."""
from pathlib import Path
import bpy,math,sys,time
W=Path(__file__).resolve().parent
exec((W/'draw.py').read_text(encoding='utf8'))
D=bpy.data;C=bpy.context;win=C.window
src=win.scene
assert src.name.startswith('08  ')and src.frame_current==4 and len(D.scenes)==8
assert Path(D.filepath).name=='junction.blend' and len(D.actions)==646
s=D.scenes.new('09  实景漫游 · 书屋与东院')
s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS'
s.world=src.world
s.render.engine='CYCLES'
s.frame_end=5000;s.frame_start=3001;s.frame_step=1;s.sync_mode='FRAME_DROP'
r=s.render;r.fps=25;r.fps_base=1.
r.resolution_x=1600;r.resolution_y=900;r.resolution_percentage=100
r.pixel_aspect_x=1.;r.pixel_aspect_y=1.;r.film_transparent=False
r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.color_depth='8'
r.filepath='//renders/HH3_09_';r.use_persistent_data=True
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=src.view_settings.exposure
cy=s.cycles;cy.samples=24;cy.use_denoising=True;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.044;cy.adaptive_min_samples=8
cy.denoising_input_passes='RGB_ALBEDO_NORMAL';cy.max_bounces=5;cy.diffuse_bounces=3;cy.transmission_bounces=3;cy.glossy_bounces=3;cy.transparent_max_bounces=10
cy.sample_clamp_indirect=4.713;cy.use_light_tree=True;cy.preview_samples=10;cy.use_preview_denoising=True;cy.use_auto_tile=False
# Add travel cameras first. No source camera should be locally active in this scene.
cams=D.collections.new('09   两段漫游  |  书屋和东院');s.collection.children.link(cams);cams.color_tag='COLOR_05'
make_travel(s,None,cams)
for source in src.collection.children:
 if '实景机位' in source.name:continue
 s.collection.children.link(source)
assert len([o for o in s.objects if o.type=='CAMERA'])==2
# The 55 desk sets, auditorium seating and trackside sleepers are not in either line of sight.
# Exclude on this view layer alone, leaving their data and other scenes unchanged.
lay=s.view_layers[0];lay.name='沿途建筑与环境'
def remove_hidden(layer):
 count=0
 for p in layer.children:
  if ('逐席编辑 ·'in p.name or p.name.startswith(('04  观众席与评委桌','K5   沪昆铁路'))):
   p.exclude=True;count+=1
  else:count+=remove_hidden(p)
 return count
excluded=remove_hidden(lay.layer_collection)
print('LAYERS',excluded,len(s.objects),flush=True)
assert 55<=excluded<=59
for k in ('light','studio_light','color_type','show_specular_highlight','show_cavity','cavity_type','curvature_ridge_factor','curvature_valley_factor','show_object_outline','background_type','show_shadows'):
 try:setattr(s.display.shading,k,getattr(src.display.shading,k))
 except:pass
s.display.render_aa='8'
info=D.texts.new('13 · 实景漫游')
info.use_fake_user=True
info.write("""场景 09    书屋和东院    两段实景漫游

在场景菜单选择「09  实景漫游 · 书屋与东院」。鼠标移到三维视图或时间线上，按空格播放和暂停。
3001 帧从上坡路段出发。4001 帧切换到高三部入口。两段各 40 秒，全程 80 秒，25 帧每秒。
想看其中一段，直接将下方当前帧设为 3001 或 4001。若离开相机视角，可用小键盘 0 返回。
第 4001 帧为镜头切换点。两段分处不同院落，段内均连续行走。

上坡与书屋
3001    沿校道向上
3376    坡顶左转
3531    从香樟旁经过
3616    临街的桐林书屋
3752    台阶和橱窗
3842    推开一侧的玻璃门，从门洞进入
3976    走到阅览桌旁

高三部与东院
4001    高三部入口
4100    从门内看倒计时
4209    看标语和倒计时屏
4338    转入东院
4546    球场与旗台
4742    沿跑道望知味堂
4980    定慧楼和誓词

模型在各个场景中共用，摄影机单独编排。行走高度和转头节奏是根据模型设计的示意。
本场景只在自己的视图层排除远处室内座位和铁路细节。要编辑主教学楼，请回到场景 01。
视口初次加载大场景时可能跳帧。暂停后可用左右方向键逐帧看，光影与倒影以 F12 渲染为准。
两台相机的位置和四元数旋转带有原生关键帧。无需脚本，声音与影片都没有外部依赖。""".replace('推开一侧的玻璃门，从门洞进入','从已经打开的玻璃门进入').replace('声音与影片都没有外部依赖。','漫游为无声的相机动画。'))
info.cursor_set(0,character=0)
s['说明文本']=info.name
s['播放方法']='3001 帧上坡进书屋。4001 帧从高三部进入东院。空格播放或暂停。'
s['取景']='两条独立的视线，一次剪辑。各 40 秒。'
s['场景说明']='与 07 和 08 共用运动场、楼群、书屋和灯光。用本场景中的两台摄影机连续观察建筑。'
win.scene=s
s.frame_set(3001)
C.view_layer.update()
print('EVALUATED',len(C.view_layer.objects),s.camera.name,s.frame_current,flush=True)
assert len(C.view_layer.objects)<5200
for frame in [3001,3616,4000,4001,4209,5000,3001]:
 s.frame_set(frame)
 assert s.camera.name.startswith('09 · 01' if frame<4001 else '09 · 02'),(frame,s.camera.name)
 print('CAMERA',frame,tuple(round(v,3)for v in s.camera.matrix_world.to_translation()),flush=True)
assert s.frame_current==3001
win.scene=src
src.frame_set(4)
C.view_layer.update()
assert src.camera.name.startswith('08 · 04')and C.scene==src and win.workspace.name=='Layout'
assert len(D.actions)==648 and len(D.scenes)==9
assert not D.libraries and not bpy.utils.blend_paths(absolute=True,packed=False)
assert not any(t.use_module for t in D.texts)
C.preferences.filepaths.save_version=0
tmp=Path(D.filepath).parent/'camera-staging.blend';dest=Path(D.filepath).parent/'arrival.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(tmp),compress=True,relative_remap=False)
assert tmp.stat().st_size>225000000
tmp.replace(dest)
print('SAVED',dest,dest.stat().st_size,len(D.objects),len(D.actions),flush=True)
