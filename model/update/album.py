# SPDX-License-Identifier: GPL-3.0-or-later
"""Pack independent native Cycles renders in an image editor space. Nothing is applied to the 3D objects."""
import bpy,os,sys,hashlib
from pathlib import Path
U=Path(__file__).resolve().parent
D=bpy.data;W=bpy.context.window;origin=Path(D.filepath).resolve()
args=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else []
def arg(q,x):return args[args.index(q)+1] if q in args else x
trial='--trial'in args
assert origin.name in ('fullcheck.blend','renderbase.blend','locked.blend','refined.blend','campus.blend','courtview.blend','season.blend','storefront.blend','junction.blend','arrival.blend','welcome.blend')
assert W.scene.name.startswith('08  ')and W.scene.frame_current==4
H=origin.parent
target=U/'draft'/'proofAlbum.blend' if trial else H/'HH3-Edition-Photos.blend'
source=Path(arg('--jpg',str(U.parents[1]/'previews')))
prefix=arg('--tag','compareD' if trial else 'HH3')
order=['a1','1','2','3','4','5','6','7','h8','h9','h10','h11','h12','h13','h14','h15','a8','a9','a10','h16']
bodies=['校区鸟瞰','知味堂与蓝跑道','定慧楼誓词墙','球场与西楼','西楼与南翼','高三部倒计时屏','广场与科教楼','上坡左侧的桐林书屋','桐林书屋阅览区','知味堂题联','东院俯瞰','从坡顶看书屋','高三部入口视线','科教楼正立面','书屋借阅处','定慧楼山墙正面','主教学楼 204 教室','二楼南廊','西楼梯转角','知味堂一层前厅 · 推定']
S={int(s.name[:2]):s for s in D.scenes}
images={}
for i,(key,caption)in enumerate(zip(order,bodies)):
 f=source/(prefix+'-'+key+'.jpg')
 if trial and not f.exists():continue
 assert f.stat().st_size>12000
 im=D.images.load(str(f),check_existing=False)
 assert im.size[0]>50
 im.name='%02d  '%i+caption
 v=key[1:] if key[0].isalpha() else key
 sid=1 if key[0]=='a' else (8 if key[0]=='h'or key in ('3','4')else 7)
 scene=S[sid]
 cam=next(m.camera for m in scene.timeline_markers if m.frame==int(v))
 im['来自场景']=scene.name;im['机位']=cam.name;im['帧号']=int(v)
 im['来源']='本工程 Cycles 渲染。三维模型修改后，可由相应机位重新渲染。'
 im.use_fake_user=True
 contents=f.read_bytes()
 im.filepath_raw='//HH3-Previews/HH3-%02d.jpg'%i
 im.pack(data=contents,data_len=len(contents))
 assert im.packed_file and im.packed_file.size==len(contents)
 assert hashlib.sha256(im.packed_file.data).digest()==hashlib.sha256(contents).digest()
 images[i]=im
 print('ALBUM',im.name,sid,int(v),im.filepath_raw,list(im.size),im.packed_file.size,flush=True)
if not trial:assert len(images)==20
assert not bpy.utils.blend_paths(absolute=True,packed=False),bpy.utils.blend_paths(absolute=True,packed=False)
# Preserve the Layout workspace, its 3D view and all camera markers.
ws=D.workspaces['Rendering']
ws.name='实景预览'
for screen in ws.screens:
 for area in screen.areas:
  if area.type!='IMAGE_EDITOR':continue
  space=area.spaces.active
  space.image=images[4]
  if hasattr(space,'use_image_pin'):space.use_image_pin=True
  if hasattr(space,'pin'):space.pin=True
  space.show_region_ui=False
  if hasattr(space,'show_region_toolbar'):space.show_region_toolbar=False
  if hasattr(space,'display_channels'):space.display_channels='COLOR'
  if hasattr(space,'mode'):space.mode='VIEW'
  print('EDITOR',ws.name,screen.name,space.image.name,area.width,area.height,flush=True)
# Keep collection identifiers unique, and make visible names searchable in the Outliner.
labels=[
('G1   东端红楼与黑玻璃角塔','G1   知味堂 · 红砖正立面与双玻璃塔','COLOR_02'),
('G2   田径小场与誓师广场','G2   蓝色跑道 · 田径小场与誓师广场','COLOR_05'),
('G3   红楼 · 西楼','G3   西楼 · 玻璃连廊和高三部入口','COLOR_01'),
('G4   红楼 · 北翼','G4   红楼 · 北翼','COLOR_01'),
('G5   红楼 · 南翼','G5   南翼 · 倒计时屏和标语','COLOR_01'),
('G6   东南侧红砖楼','G6   定慧楼 · 外廊与誓词墙','COLOR_02'),
('I4   桐林书屋  |  上坡左侧','I5   桐林书屋 · 上坡左侧','COLOR_04')]
for initial,final,tag in labels:
 c=D.collections[initial]
 c.name=final
 c.color_tag=tag
 assert c.name==final
t=D.texts['00  实景修订 · 阅读我.txt']
t.from_string(t.as_string().replace('校门与入校大道下的 I4','校门与入校大道下的 I5').replace('G7 是场边绿化与设施。','G7 是场边绿化与设施，含跑道西南角的花台和宣传窗。'))
for item in (S[7],S[8]):
 item['照片顺序']='1 知味堂    2 誓词墙    3 球场    4 蓝跑道    5 倒计时屏    6 科教楼    7 桐林书屋'
t.from_string(t.as_string().replace('  125  301 教室','  57   雨后广场看主教学楼       58   雨后从台阶看科教楼       60   晚自习灯光与广场\n  125  301 教室').replace('05 的广场与科教楼同步了实景几何，采用独立的日景和黄昏动画材质。','场景 01 的铺地会随日景、雨后和傍晚机位变换干湿程度。场景 05 同步了新广场与科教楼，保留独立的黄昏过渡。'))
t.from_string(t.as_string().replace('07   实景对照 · 竖幅      08',"""免渲染浏览
顶部工作区「实景预览」提供 20 张本模型的 Cycles 渲染图。
在图像编辑器顶部用图片下拉列表切换。鼠标指向图像，按 Home 可适应窗口。
00 是完整校区鸟瞰。01 至 07 按实景照片排序，08 至 15 是补充机位。16 至 18 是主楼教室、走廊与楼梯。
01 至 07 按原照片画幅出图。预览由三维模型渲染，未将照片用作立面贴图。
预览图独立打包在文件内。要查看修改后的效果，请回到 Layout 布局工作区，选择对应场景和帧，按 F12 重新渲染。

07   实景对照 · 竖幅      08"""))
assert D.screens['Layout'].areas
assert W.workspace.name=='Layout'
for s in (S[7],S[8]):s['图片浏览方式']='工作区「实景预览」打开图像下拉列表。00 是校区总览，01 至 15 与实景场景同号，16 至 18 对应主楼。19 是知味堂前厅的推定布置。'
exec(compile((U/'guides.py').read_text(encoding='utf8'),str(U/'guides.py'),'exec'),globals())
bpy.context.preferences.filepaths.save_version=0
tmp=target.with_name('tmp-'+target.name)
bpy.ops.wm.save_as_mainfile(filepath=str(tmp),compress=True,relative_remap=False)
assert tmp.stat().st_size>190000000
tmp.chmod(0o644)
os.replace(tmp,target)
print('PACKED',target,target.stat().st_size,flush=True)
