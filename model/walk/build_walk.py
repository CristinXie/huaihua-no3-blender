# SPDX-License-Identifier: GPL-3.0-or-later
"""Derive a self-contained motion scene from the campus. Save to a new file."""
from pathlib import Path
import sys,os,math,bpy,bmesh,time
from mathutils import Vector, Euler
sys.path.insert(0,str(Path(__file__).resolve().parent))
from route import *
args=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else []
def opt(k,d):return args[args.index(k)+1]if k in args else d
root=Path(__file__).resolve().parents[1]
dest=Path(opt('--save',root/'test/Walk1.blend')).resolve()
assert dest!=Path(bpy.data.filepath).resolve()
sc=bpy.context.scene;sc.frame_set(8)
assert len(sc.timeline_markers)==65
print('Motion',FPS,total,night,'source objects',len(sc.objects),flush=True)
for other in list(bpy.data.scenes):
 if other!=sc:bpy.data.scenes.remove(other)
for m in list(sc.timeline_markers):sc.timeline_markers.remove(m)
sc.animation_data_clear()
def keep_area(zone,group,ob):
 tag=group.split(' ')[0]
 if ob.type=='CAMERA':return False
 if zone in ('00','01','02','12'):return True
 if zone=='03':return tag in ['C1','C2','C3']
 if zone=='04':return tag!='D2'
 if zone=='08':return tag in ['H1','H2','H3','H8']
 if zone=='10':
  x,y,z=ob.location
  return (-118<x<52 and 63<y<202)or(-92<x<-46 and 199<y<222)
 if zone=='13':
  if group.startswith('主楼'):return True
  x,y,z=ob.location
  return group.startswith('暮色')and(-102<x<42 and 70<y<187)
 if zone=='14':
  return ob.name.startswith(('天际','街区配景','周边街区 · 台地','周边街区 · 住宅'))
 return False
saved=set()
for c in sc.collection.children:
 for child in c.children:
  for ob in child.all_objects:
   if keep_area(c.name[:2],child.name,ob):saved.add(ob)
 for ob in c.objects:
  if keep_area(c.name[:2],c.name,ob):saved.add(ob)
discard=set(sc.objects)-saved
bpy.data.batch_remove(discard)
for _ in range(4):
 empty=[c for c in bpy.data.collections if not len(c.all_objects)]
 if empty:bpy.data.batch_remove(empty)
 bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
print('Context',len(sc.objects),'objects',len(bpy.data.meshes),'meshes',flush=True)
for a in list(bpy.data.actions):
 # Preserve the day and blue-hour states of the source.
 for c in a.fcurves:
  day=c.evaluate(8.0);eve=c.evaluate(61.0)
  c.keyframe_points.clear()
  for f,v in [(1,day),(night,eve)]:
   k=c.keyframe_points.insert(f,v,options={'FAST'})
   k.interpolation='CONSTANT'
  c.update()
sc.frame_start=1;sc.frame_end=total;sc.frame_step=1
sc.render.fps=FPS;sc.render.fps_base=1.0;sc.use_preview_range=False
sc.frame_set(1);bpy.context.view_layer.update()
sc.name='怀化三中 · 主楼漫游'
cams=bpy.data.collections.new('15   漫游镜头   |   24 fps');sc.collection.children.link(cams);cams.color_tag='COLOR_03'
moving=bpy.data.collections.new('16   教室吊扇   |   独立扇叶');sc.collection.children.link(moving);moving.color_tag='COLOR_05'
def rotors():
 # Extract the existing blade islands, preserving material and world coordinates.
 for room,ref,center,xs,ys,z in [(204,'204 · 吊灯',-78.25,1.34,[-1.583,1.52],3.355),(203,'203 · 吊灯',-69.13,1.414,[-1.444,1.468],3.324),(202,'202 · 照明',-56.56,1.39,[-1.438,1.516],3.293)]:
  obj=next(o for o in sc.objects if o.name.startswith(ref))
  mat=obj.matrix_world;mesh=obj.data
  bm=bmesh.new();bm.from_mesh(mesh)
  counter=0
  for side in [-xs,xs]:
   for y in ys:
    centerpoint=Vector((center+y,158.73-side,6.4+z-.316))
    def blade(v):
     local=mat@v.co-centerpoint
     return abs(local.x)<.627 and abs(local.y)<.627 and min(abs(local.z),abs(local.z-.012))<.00006
    vertices=[v for v in bm.verts if blade(v)]
    refindex={v:i for i,v in enumerate(vertices)}
    faces=[p for p in bm.faces if all(v in refindex for v in p.verts)]
    if len(vertices)!=30 or len(faces)!=21:raise ValueError((room,centerpoint,len(vertices),len(faces)))
    assert len(set(p.material_index for p in faces))==1
    counter+=1
    name=f'{room} · 吊扇 {counter:02d}'
    data=bpy.data.meshes.new(name)
    data.from_pydata([tuple(mat@v.co-centerpoint)for v in vertices],[],[tuple(refindex[v]for v in p.verts)for p in faces])
    data.materials.append(mesh.materials[faces[0].material_index]);data.update()
    fan=bpy.data.objects.new(name,data);moving.objects.link(fan);fan.location=centerpoint
    bev=fan.modifiers.new('扇叶边缘','BEVEL');bev.width=.0021;bev.segments=2;bev.limit_method='ANGLE'
    bmesh.ops.delete(bm,geom=vertices,context='VERTS')
    speed=49.3+((room*83+counter*17)%11)*1.17
    fan['转速（转/分）']=speed
    for f in (1,total):
     fan.rotation_euler.z=-2*pi*(f-1)*speed/(60.*FPS)
     fan.keyframe_insert('rotation_euler',index=2,frame=f)
    for k in fan.animation_data.action.fcurves[0].keyframe_points:k.interpolation='LINEAR'
  bm.normal_update();bm.to_mesh(mesh);bm.free();mesh.update()
if '--static'not in args:rotors()
def animate(obj,channel,keys,index=0,interpolation='LINEAR',title=None):
 a=obj.animation_data_create()
 if a.action is None:a.action=bpy.data.actions.new(title or obj.name)
 curve=a.action.fcurves.new(data_path=channel,index=index)
 curve.keyframe_points.add(len(keys))
 for k,p in zip(curve.keyframe_points,keys):
  k.co=p;k.interpolation=interpolation
 curve.update()
exposure=[]
camlist=[]
for i,k in enumerate(takes):
 name=f'{i+1:02d}   {k.name}'
 data=bpy.data.cameras.new(name);data.lens=k.lens;data.sensor_width=36
 data.shift_y=k.shift;data.clip_start=.021;data.clip_end=2600
 data.display_size=.245;data.passepartout_alpha=1.
 cam=bpy.data.objects.new(name,data);cams.objects.link(cam);cam.rotation_mode='XYZ'
 cam['镜头']=k.key;cam['起帧']=k.first;cam['末帧']=k.last
 sc.timeline_markers.new(name,frame=k.first).camera=cam
 exposure.append((k.first,k.ev))
 frames=list(range(k.first,k.last+1));values=[k.sample(f)for f in frames]
 for axis in range(3):animate(cam,'location',[(n,p[axis])for n,p in zip(frames,values)],axis)
 animate(cam,'rotation_euler',[(n,math.radians(90.+p[4]))for n,p in zip(frames,values)],0)
 animate(cam,'rotation_euler',[(n,-math.radians(p[3]))for n,p in zip(frames,values)],2)
 if k.dof:
  data.dof.use_dof=True;data.dof.aperture_fstop=k.dof;data.dof.aperture_blades=8
  animate(data,'dof.focus_distance',[(n,p[5])for n,p in zip(frames,values)])
 camlist.append(cam)
animate(sc,'view_settings.exposure',exposure,interpolation='CONSTANT',title='镜头切换 · 曝光')
sc.frame_set(1);sc.camera=camlist[0];sc.sync_mode='FRAME_DROP'
sc.render.engine='CYCLES';sc.render.resolution_x=1600;sc.render.resolution_y=900
sc.render.resolution_percentage=100;sc.render.use_persistent_data=True
sc.render.use_motion_blur=False
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB'
sc.render.filepath='//walk_frames/HH3_'
sc.cycles.samples=20;sc.cycles.use_denoising=True;sc.cycles.adaptive_threshold=.033
sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2
sc.cycles.transmission_bounces=2;sc.cycles.transparent_max_bounces=8
sc.cycles.sample_clamp_indirect=3.5
sc['浏览']='小键盘 0 进入相机，空格播放。动画用 Blender 关键帧制作。'
sc['时长']=f'{total/FPS:.2f} 秒     /    {FPS} fps'
for t in list(bpy.data.texts):
 if not t.name.startswith('02'):bpy.data.texts.remove(t)
intro=bpy.data.texts.new('00 · 漫游说明')
intro.write("""怀化市第三中学    /    从广场到西梯

可播放的 Blender 镜头工程。所有画面来源于三维模型，无外部视频。
为减小播放时的负担，工程仅保留主教学楼、中心广场和镜头所需的周围景物。
要看校园全貌、二层剖视和原来的固定机位，请打开 HH3-Campus.blend。

小键盘 0 进出摄像机视角，空格开始和暂停。按左右键可逐帧检查。
本文件使用独立的十台摄影机、十二组吊扇扇叶、日夜照明与曝光关键帧。
进入教室和沿西梯折返上楼各为一个连续镜头。其余镜头按地点分段剪接。
在大纲视图选择「15 漫游镜头」可改动各镜头，「16 教室吊扇」可编辑扇叶转速曲线。
昼夜灯光与湿地面在晚自习镜头的起始帧切换。工程中没有需批准的自动执行脚本。

实体视图优先保证操作响应。灯光、透光和反射请按 F12 渲染查看。
为方便按帧恢复，默认动画渲染输出至同目录 walk_frames 文件夹下的 PNG 文件序列。
本场景依据不同年份影像按比例推建，教室编号、陈设和空间尺寸含推定。
""")
idx=bpy.data.texts.new('01 · 逐镜头目录')
idx.write('主教学楼漫游    /    共 '+str(total)+' 帧，24 帧每秒\n\n'+''.join(f'{i+1:02d}    {t.first:04d} – {t.last:04d}    {t.name}\n' for i,t in enumerate(takes)))
for t in [intro,idx]:
 t.current_line_index=0;t.current_character=0;t.use_fake_user=True
for scr in bpy.data.screens:
 for a in scr.areas:
  v=a.spaces.active
  if a.type=='VIEW_3D':
   v.camera=sc.camera;v.use_local_camera=False;v.overlay.show_overlays=False
   v.region_3d.view_perspective='CAMERA' if scr.name.startswith('Layout')else'PERSP'
   v.region_3d.view_camera_zoom=16.91;v.clip_start=.026;v.clip_end=2900
   v.shading.color_type='MATERIAL';v.shading.show_cavity=False
   v.region_3d.view_location=(-38,141.42,11.6);v.region_3d.view_distance=125
  if a.type=='TEXT_EDITOR':v.text=intro;v.top=0
for n in [1,204,night-1,night,total,1]:
 sc.frame_set(n);bpy.context.view_layer.update()
 c=shot(n)
 print('MARK',n,sc.camera.name,sc.view_settings.exposure,len([o for o in sc.objects if o.type=='LIGHT'and not o.hide_render]),flush=True)
 assert sc.camera.get('镜头')==c.key
 assert abs(sc.view_settings.exposure-c.ev)<.0001
 assert (sc.camera.location-Vector(c.sample(n)[:3])).length<.0001
assert not bpy.utils.blend_paths(absolute=True)
bpy.context.preferences.filepaths.save_version=0
dest.parent.mkdir(exist_ok=True,parents=True)
bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
print('SAVED',dest,len(sc.objects),'objects',len(moving.objects),'rotors',len(camlist),'cameras',flush=True)
