# SPDX-License-Identifier: GPL-3.0-or-later
"""Append one native 64-second camera move with two timed door leaves.
No images, scripts or external files are needed in the resulting project.
All other objects can be shared with the source scene."""
from pathlib import Path
import bpy,numpy as np,math,sys,time
from mathutils import Vector,Matrix
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import pathway as p
opts=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else[]
def opt(k,f):return opts[opts.index(k)+1]if k in opts else f
def say(*v):print('JOURNEY',round(time.monotonic()-epoch,1),*v,flush=True)
epoch=time.monotonic()
d=bpy.data;c=bpy.context
src=c.scene;initial=src.frame_current
alone='--only'in opts
assert len(src.timeline_markers) in(144,146,188,190)
if not alone:assert len(d.scenes)==5
dest=Path(opt('--save',here.parent/'test/Journey.blend')).resolve()
assert dest!=Path(d.filepath).resolve()
def get(prefix):
 a=[o for o in src.objects if o.name.startswith(prefix)]
 assert len(a)==1,(prefix,len(a));return a[0]
start_cameras=len([o for o in d.objects if o.type=='CAMERA'])
s=d.scenes.new('06  课间 · 从 204 到 301 连续步行')
s.world=src.world
s.render.engine='CYCLES';s.render.fps=p.FPS;s.render.fps_base=1
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
s.render.filepath='//renders/HH3_ClassChange_'
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.render.use_stamp=False;s.render.use_persistent_data=True
s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS'
s.view_settings.view_transform='AgX';s.view_settings.look=src.view_settings.look
s.cycles.samples=24;s.cycles.max_bounces=4;s.cycles.glossy_bounces=2;s.cycles.diffuse_bounces=2
s.cycles.transparent_max_bounces=9;s.cycles.use_denoising=True
s.cycles.adaptive_threshold=.029;s.cycles.sample_clamp_indirect=4.75
s.sync_mode='FRAME_DROP'
s.frame_end=p.END;s.frame_start=p.START;s.frame_step=1
s.use_preview_range=False
s['使用']='时间轴第 1001 至 2536 帧，按空格播放或停止。Shift 左箭头回到起点。'
s['复核']='沿模型三维路径移动。课桌、门扇和楼梯对应主场景坐标，建筑布局和房号含假设。'
s['相机路径长度（米）']=sum(math.dist(p.sample(i)[:3],p.sample(i-1)[:3])for i in range(p.START+1,p.END+1))
handles=d.collections.new('00   连续移动与两扇活动门')
s.collection.children.link(handles);handles.color_tag='COLOR_03'
def add(n,kind=None,parent=None):
 o=d.objects.new(n,kind);handles.objects.link(o)
 if parent:o.parent=parent
 if kind is None:
  o.empty_display_size=.108;o.empty_display_type='PLAIN_AXES'
 return o
replaced={get('204 · 活动门扇 · 后门'):204,get('301 · 后门 · 可开启'):301}
leaves={}
for original,k in replaced.items():
 new=original.copy();new.animation_data_clear();new.name='随行 · '+str(k)+' 后门'
 assert not original.parent
 for prop in list(new.keys()):del new[prop]
 new['说明']='一镜到底场景的活动副本，开角由时间轴原生关键帧控制。'
 handles.objects.link(new);leaves[k]=new
# Make a parallel branch of exactly the collections containing a camera
# or one of the two replaced doors. All other collections remain shared.
dups={}
def ignore(o):return o in replaced or o.type=='CAMERA' or o.name.startswith(('入座 · ','00   入座视角'))
def attach(col,dest):
 if col in dups:
  if dups[col]:dest.children.link(dups[col])
  return
 if not any(ignore(o)for o in col.all_objects):
  dest.children.link(col);dups[col]=col;return
 if not any(not ignore(o) for o in col.all_objects):
  dups[col]=None;return
 copy=d.collections.new('随行 | '+col.name);dest.children.link(copy);dups[col]=copy
 copy.color_tag=col.color_tag
 copy.hide_viewport=col.hide_viewport;copy.hide_render=col.hide_render;copy.hide_select=col.hide_select
 for ob in col.objects:
  if not ignore(ob):copy.objects.link(ob)
 for child in col.children:attach(child,copy)
for col in src.collection.children:attach(col,s.collection)
for ob in src.collection.objects:
 if not ignore(ob):s.collection.objects.link(ob)
assert not any(o in s.objects.values()for o in replaced)
say('SCENE',len(s.objects),'objects, shared',sum(1 for k,v in dups.items()if k==v),'collections')
ctl=add('00   课间步行  |  视高、转头与焦距')
ctl.empty_display_type='CIRCLE';ctl.location=(-82.034,158.83,7.77)
ctl.lock_location=ctl.lock_rotation=ctl.lock_scale=(True,True,True)
def knob(key,v,lo,hi,text):
 ctl[key]=float(v);ctl.id_properties_ui(key).update(default=float(v),min=float(lo),soft_min=float(lo),max=float(hi),soft_max=float(hi),description=text,precision=2,step=.1)
knob('01  视高偏移',0.,-.12,.12,'以米为单位，在镜头的自然高度上整体升降。')
knob('02  左右转头',0.,-180.,180.,'单位为度。正值向右看，负值向左看。调整后整条路径都采用同一偏转角。')
knob('03  抬头角度',0.,-34.,39.,'单位为度。向上看用正值，向下看用负值。')
knob('04  焦距倍率',1.,.68,2.4,'1 为原构图。增大数值拉近视野，减小数值看得更宽。')
knob('05  脚步起伏',1.,0.,1.76,'脚步带来的细微上下移动幅度，0 消除起伏。')
path=add('随行 · 01 路线与朝向')
neck=add('随行 · 02 视高和转头',parent=path)
chin=add('随行 · 03 自然俯仰',parent=neck)
camera=add('随行 · 04 从数学课堂到语文课堂',d.cameras.new('课间 · 变焦与取景'),chin)
camera['view_id']='classchange'
camera.data.clip_start=.019;camera.data.clip_end=2400.;camera.data.display_size=.189
camera.data.passepartout_alpha=1.;camera.data.sensor_fit='HORIZONTAL';camera.data.sensor_width=36.
camera.data.show_passepartout=True
s.camera=camera
def animate(obj,attr,values,i=0,group='连续步行'):
 if not obj.animation_data:obj.animation_data_create()
 if not obj.animation_data.action:obj.animation_data.action=d.actions.new('课间   /   '+obj.name)
 act=obj.animation_data.action
 fc=act.fcurves.new(data_path=attr,index=i,action_group=group)
 fc.keyframe_points.add(len(values))
 data=np.column_stack((np.arange(p.START,p.END+1,dtype='f'),np.asarray(values,dtype='f')))
 fc.keyframe_points.foreach_set('co',data.ravel())
 for a in fc.keyframe_points:a.interpolation='LINEAR'
 fc.update()
def drive(obj,attr,key,expr,index=-1,second=False):
 fc=obj.driver_add(attr,index)if index>=0 else obj.driver_add(attr)
 dr=fc.driver;dr.type='SCRIPTED'
 def var(name,o,k):
  v=dr.variables.new();v.name=name;v.type='SINGLE_PROP'
  v.targets[0].id=o;v.targets[0].data_path='["'+k+'"]'
 var('value',ctl,key)
 if second:
  var('amp',ctl,'05  脚步起伏');var('heave',path,'自然步幅')
 dr.expression=expr;assert dr.is_simple_expression
samples=np.array([p.sample(n)for n in range(p.START,p.END+1)])
base=np.array([p.curve(p.timeof(i),p.SECONDS)[2]for i in range(p.START,p.END+1)])
for j in range(3):animate(path,'location',samples[:,j]if j<2 else base,j)
animate(path,'rotation_euler',-np.radians(samples[:,3]),2)
path['自然步幅']=0.
animate(path,'["自然步幅"]',samples[:,2]-base)
animate(chin,'rotation_euler',np.radians(samples[:,4]),0)
animate(camera.data,'lens',samples[:,5])
animate(s,'view_settings.exposure',samples[:,6])
for k,j in [(204,7),(301,8)]:animate(leaves[k],'rotation_euler',np.radians(samples[:,j]),2,'门扇开合')
drive(neck,'location','01  视高偏移','value + amp*heave',2,True)
drive(neck,'rotation_euler','02  左右转头','-value*0.0174532925199433',2)
drive(camera,'rotation_euler','03  抬头角度','1.5707963267948966 + value*0.0174532925199433',0)
drive(camera.data,'sensor_width','04  焦距倍率','36.0/value')
for t,label in p.stops:
 m=s.timeline_markers.new(label,frame=p.at(t))
 if t==0.:m.camera=camera
say('TRAVEL',s['相机路径长度（米）'],'m',p.END-p.START+1,'frames',len(s.timeline_markers),'stops')
c.window.scene=s;s.frame_set(p.START);c.view_layer.update();c.view_layer.objects.active=ctl;ctl.select_set(True)
for x in s.objects:
 if x!=ctl and x.select_get():x.select_set(False)
assert not bpy.app.autoexec_fail and not bpy.utils.blend_paths(absolute=True)
for f in (p.START,p.at(4.),p.at(29.),p.at(45.),p.at(59.),p.END):
 s.frame_set(f)
 assert (camera.matrix_world.translation-Vector(p.sample(f)[:3])).length<.00004,(f,camera.matrix_world.translation,p.sample(f))
s.frame_set(p.START)
exec(compile((here/'notes.py').read_text(encoding='utf8'),str(here/'notes.py'),'exec'),globals())
if not alone:
 c.window.scene=src;src.frame_set(initial);c.view_layer.update()
 assert len(d.scenes)==6 and sum(o.type=='CAMERA'for o in d.objects)==start_cameras+1
else:
 for other in list(d.scenes):
  if other!=s:d.scenes.remove(other)
 for screen in d.screens:
  for area in screen.areas:
   space=area.spaces.active
   if area.type=='VIEW_3D':
    space.use_local_camera=False;space.camera=camera;space.overlay.show_overlays=False
    space.region_3d.view_perspective='CAMERA';space.region_3d.view_camera_zoom=10.5
   if area.type=='TEXT_EDITOR':space.text=guide;space.top=0
 d.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
assert not bpy.app.autoexec_fail and not d.libraries
if '--no-save'not in opts:
 dest.parent.mkdir(exist_ok=True,parents=True)
 c.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
 say('SAVED',dest,len(d.scenes),'scenes')
