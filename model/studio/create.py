# SPDX-License-Identifier: GPL-3.0-or-later
"""Add an operational teaching wing to the standalone campus master.
This post-process never overwrites the source file. The saved scene uses meshes,
shape keys and Blender's built-in simple driver expressions. No load-time code.
"""
from pathlib import Path
import os,sys,bpy,bmesh,math,json,time,random,numpy as np
from math import cos,sin,atan2,tan,pi,radians,degrees,sqrt,tau,ceil,floor,hypot
from mathutils import Matrix,Vector,Quaternion,Euler,geometry
from contextlib import contextmanager
from functools import lru_cache
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'src';ASSETS=ROOT/'assets'
script=ROOT/'studio'
argv=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else []
def opt(k,d):return argv[argv.index(k)+1] if k in argv else d
dest=Path(opt('--save',ROOT/'test/Studio.blend')).resolve()
assert Path(bpy.data.filepath).resolve()!=dest
bpy.context.preferences.filepaths.save_version=0
def module(f):
 p=Path(f)
 exec(compile(p.read_text(encoding='utf-8'),str(p),'exec'),globals())
def log(*a):print('STUDIO',*a,flush=True)
sc=bpy.context.scene
sc.frame_set(8);bpy.context.view_layer.update()
CAMS={m.camera['view_id']:m.camera for m in sc.timeline_markers if m.camera}
assert len(CAMS)==65
RNG=random.Random(1958)
def rnd(a,b):return RNG.uniform(a,b)
def pick(p):return RNG.choice(p)
def seq(a,b,n):return [a+(b-a)*i/max(1,n-1)for i in range(n)]
def rgb(color):
 c=[int(color[i:i+2],16)/255 for i in range(0,6,2)]
 return tuple(t/12.92 if t<=.04045 else ((t+.055)/1.055)**2.4 for t in c)
MAT={m.name.rsplit('  ·  ',1)[-1]:m for m in bpy.data.materials}
def illuminated(k,name,color,energy=.55,r=.56):
 c=(*rgb(color),1.);m=bpy.data.materials.new(name+'  ·  '+k)
 m.diffuse_color=c;m.use_nodes=True;m.roughness=r
 bs=m.node_tree.nodes.get('Principled BSDF')
 for label,val in [('Base Color',c),('Emission Color',c),('Emission Strength',energy),('Roughness',r),('Specular IOR Level',.16)]:bs.inputs[label].default_value=val
 if hasattr(m.cycles,'emission_sampling'):m.cycles.emission_sampling='NONE'
 MAT[k]=m
for key,title,color,energy in [('paperbeam','银幕 · 米白','F0EDDA',.818),('inkpine','墨松','153C41',.19),('inkfog','烟岚','A4BCB5',.587),('inkstone','远山','738F8A',.481),('inkwater','水色','436B6C',.375),('inkmoon','月白','FFF6CB',1.772),('inkstamp','印泥','B3412D',.366),('whiteled','数显 · 白光','D2FFFF',1.132)]:
 illuminated(key,title,color,energy)
RIG='15   课堂操作   |   二层西段'
COLS={}
def getcol(path):
 if not path:return sc.collection
 if path in COLS:return COLS[path]
 parent,_,name=path.rpartition('/')
 folder=bpy.data.collections.new(name)
 getcol(parent).children.link(folder);COLS[path]=folder
 folder.color_tag='COLOR_05'if parent else'COLOR_02'
 return folder
def zone(path):
 global here
 here=path;getcol(path)
def link(o,col=None):getcol(col or here).objects.link(o);return o
def unlinked(d,n):return bpy.data.objects.new(n,d)
def path(room,sub=''):
 return RIG+'/'+str(room)+'   '+{204:'数学 · 推拉绿板',203:'语文 · 卷幕投影',202:'英语 · 交互大屏'}[room]+('/'+sub if sub else'')
def pickobj(prefix):
 a=[ob for ob in sc.objects if ob.name.startswith(prefix)]
 assert len(a)==1,(prefix,len(a))
 return a[0]
zone(RIG)
module(SRC/'geom.py');module(SRC/'letter.py')
CEN={204:-78.25,203:-69.13,202:-56.56}
Z0=6.4;YC=158.73
def pos(room,x,y,z):return CEN[room]+y,YC-x,Z0+z
def roomframe(room):return frame(CEN[room],YC,Z0,-90)
def roomlocal(room,xyz):
 x,y,z=xyz;return YC-y,x-CEN[room],z-Z0
def independent(o):
 if o.data.users>1:o.data=o.data.copy()
def edit(o,changes):
 independent(o)
 bm=bmesh.new();bm.from_mesh(o.data)
 changes(bm)
 bm.normal_update();bm.to_mesh(o.data);bm.free();o.data.update()
def delete_faces(o,mask):
 def func(bm):
  verts=set();d=set();mt=o.matrix_world.copy()
  for p in bm.faces:
   center=mt@p.calc_center_median();mat=o.data.materials[p.material_index].name.rsplit('  ·  ',1)[-1]
   if mask(center,mat,p):d.add(p);verts.update(p.verts)
  assert d,('empty mask',o.name)
  small=[v for v in verts if all(f in d for f in v.link_faces)]
  log('SEPARATED',o.name,len(d),'faces of',len(bm.faces),'verts',len(small))
  bmesh.ops.delete(bm,geom=list(d),context='FACES')
  if any(v.is_valid and not v.link_faces for v in small):
   bmesh.ops.delete(bm,geom=[v for v in small if v.is_valid and not v.link_faces],context='VERTS')
 edit(o,func)
def pivot(o,target):
 # Move the origin without moving the mesh in the world.
 bpy.context.view_layer.update()
 p=Vector(target)
 delta=o.matrix_world.inverted()@p
 o.data.transform(Matrix.Translation(-delta))
 o.location=p
 return o
def mark(o,room,label,role='固定'):
 o['教室']=room;o['部件']=label;o['动作']=role
 return o
master=link(unlinked(None,'00   二层课堂操作台  |  选中后按 N'))
master.empty_display_type='CUBE';master.empty_display_size=.146
master.location=pos(204,.114,3.154,1.498);master.show_in_front=True
master.lock_location=(True,)*3;master.lock_rotation=(True,)*3;master.lock_scale=(True,)*3
master.color=(.915,.45,.122,1.)
controls={};drivers=[]
def ctrl(id,name,initial,maximum,tip,precision=1):
 master[name]=float(initial)
 ui=master.id_properties_ui(name)
 ui.update(min=0.,max=float(maximum),soft_min=0.,soft_max=float(maximum),default=float(initial),description=tip,precision=precision,step=1.)
 controls[id]=[name,initial,maximum]
ctrl('presets','00  机位预设',1.,1.,'第 66 到 75 帧示范部件时保持为 1。改为 0 可在全部机位手动调节。',2)
for room in (204,203,202):
 k=str(room)
 ctrl(k+'f',k+'  前门开启',86,90,'前门绕实际门轴向外转动，单位为度。')
 ctrl(k+'b',k+'  后门开启',87 if room==204 else 0,90,'后门绕实际门轴向外转动，单位为度。')
 ctrl(k+'c',k+'  北窗合帘',96 if room==202 else 17 if room==204 else 26,100,'0 为收帘，100 为两幅北窗都闭合。调节时褶皱、拉边和挂环一起移动。')
 if room==203:ctrl(k+'p','203  投影展开',0,100,'拉下卷幕。幕布完全落下时自动显示王维的诗文投影。')
 else:ctrl(k+'p',k+'  露出屏幕',100 if room==202 else 0,100,'0 为两块绿板合拢，100 为打开绿板展示课件。')
 ctrl(k+'s',k+'  吊扇转速',51.8,132,'同一间教室四把吊扇的平均转速，单位为转每分钟。设为 0 停止。')
ctrl('light','三室  顶灯亮度',100,150,'调节三间教室的顶灯与黑板灯功率。按 F12 看实际光照。')
ctrl('fans','三室  壁扇转速',0,250,'调整墙面风扇转速，单位为转每分钟。')
def prop(fcurve,name,key):
 d=fcurve.driver.variables.new();d.name=name;d.type='SINGLE_PROP'
 target=d.targets[0];target.id_type='OBJECT';target.id=master
 target.data_path='["'+controls[key][0]+'"]'
def control_expr(k):
 # Built-in expressions only. No Python namespaces or trusted script preferences.
 room=k[:3];action=k[3:]
 lookup={'204p':['67','69'],'203p':['71'],'202p':['73'],'204c':['69'],'203c':['71'],'202c':['73'],'202b':['74'],'203b':['74'],'204f':['74'],'204b':['74'],'203f':['74'],'202f':['74']}
 if k not in lookup and k not in ('202p','203p','204p','204c'):return 'x',False
 spec={
 '204p':'(100 if frame==67 or frame==69 else 0)',
 '204c':'(100 if frame==69 else (0 if frame==68 else 17))',
 '203p':'(100 if frame==71 else 0)',
 '203c':'(100 if frame==71 else 26)',
 '202p':'(0 if frame==72 else 100)',
 '202c':'(96 if frame==73 else 20)'}
 if action in ('b','f'):return '(0 if frame==74 and b>0.5 else x)',True
 if k in spec:return '('+spec[k]+' if frame>=66 and b>0.5 else x)',True
 return 'x',False
def drive(owner,channel,key,expr='V',index=None):
 c=(owner.driver_add(channel)if index is None else owner.driver_add(channel,index))
 drv=c.driver;drv.type='SCRIPTED'
 prop(c,'x',key)
 action,haspreset=control_expr(key)
 if haspreset:prop(c,'b','presets')
 drv.expression=expr.replace('V',action)
 if not drv.is_simple_expression:raise ValueError(('unsafe expression',channel,drv.expression))
 drivers.append(c)
 return c
def preset_day():
 # Extend the scene after the 65 original cameras. Previous lighting values are preserved.
 for a in list(bpy.data.actions):
  for c in a.fcurves:
   if not c.keyframe_points:continue
   if c.data_path=='view_settings.exposure':continue
   day=c.evaluate(8.)
   c.keyframe_points[-1].interpolation='CONSTANT'
   fr=c.keyframe_points.insert(66.,day,options={'FAST'})
   fr.interpolation='CONSTANT';c.update()
 sc.frame_end=75
preset_day()
def doors():
 for room in CEN:
  for k,word,sg in [('f','前门',1),('b','后门',-1)]:
   d=pickobj(f'{room} · 活动门扇 · '+word)
   mark(d,room,word,'门扇')
   d['操作']='请在 00 二层课堂操作台中调节本扇门的开启角度。'
   d['转向']=sg
   drive(d,'rotation_euler',f'{room}'+k,f'{sg}*V*0.0174532925199433',2)
def light_control():
 for o in list(sc.objects):
  if o.type!='LIGHT' or not o.name[:3] in ('204','203','202'):continue
  if not any(n in o.name for n in ['双管灯','灯管','黑板洗光','天花反射','反射光','顶面反射']):continue
  if o.data.animation_data and o.data.animation_data.action:continue
  base=o.data.energy
  drive(o.data,'energy','light','V*'+str(round(base/100,8)))
module(script/'screens.py')
module(script/'drapery.py')
module(script/'fans.py')
module(script/'present.py')
doors();light_control()
boards()
drapes()
spinners()
showcase()
module(SRC/'native_clean.py')
for c in drivers:
 assert c.driver.is_simple_expression
assert not bpy.utils.blend_paths(absolute=True)
log('CAMS',len(sc.timeline_markers),'drivers',len(drivers),'properties',len(controls),'meshes',len(bpy.data.meshes))
bpy.context.view_layer.update()
dest.parent.mkdir(parents=True,exist_ok=True)
if '--no-save' not in argv:
 bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
log('READY',dest)
if '--preview'in argv:
 ARGS=argv;module(SRC/'preview.py')
