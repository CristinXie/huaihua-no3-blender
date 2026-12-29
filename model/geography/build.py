# SPDX-License-Identifier: GPL-3.0-or-later
"""Build an illustrative Hunan geography class in the east return.
Uses the upgraded campus as input. Terrain is a classroom teaching aid."""
from pathlib import Path
import os,sys,bpy,bmesh,math,json,time,random,numpy as np
from math import cos,sin,atan2,tan,pi,radians,degrees,sqrt,tau,ceil,floor,hypot
from mathutils import Matrix,Vector,Quaternion,Euler,geometry
from contextlib import contextmanager
from functools import lru_cache
from collections import defaultdict,Counter
ROOT=Path(__file__).resolve().parents[1];SRC=ROOT/'src';ASSETS=ROOT/'assets';UP=ROOT/'upgrade'
argv=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else []
def option(k,d):return argv[argv.index(k)+1] if k in argv else d
dest=Path(option('--save',ROOT/'test/Geography.blend')).resolve()
assert dest!=Path(bpy.data.filepath).resolve()
bpy.context.preferences.filepaths.save_version=0
def run(file):
 path=Path(file);exec(compile(path.read_text(encoding='utf8'),str(path),'exec'),globals())
def log(*a):print('GEOGRAPHY',*a,flush=True)
def rnd(a,b):return RNG.uniform(a,b)
def pick(a):return RNG.choice(a)
def seq(a,b,n):return [a+(b-a)*i/max(n-1,1)for i in range(n)]
def rgb(color):
 c=[int(color[i:i+2],16)/255 for i in range(0,6,2)]
 return tuple(t/12.92 if t<=.04045 else ((t+.055)/1.055)**2.4 for t in c)
def unique(name,pool=None):
 if pool is None:pool=sc.objects
 found=[o for o in pool if o.name.startswith(name)]
 if len(found)!=1:raise ValueError((name,len(found)))
 return found[0]
sc=bpy.context.scene
sc.frame_set(8);bpy.context.view_layer.update()
CAMS={m.camera['view_id']:m.camera for m in sc.timeline_markers if m.camera}
assert len(CAMS)==87
studio=True
RNG=random.Random(21090924)
W=unique('01   教学楼',sc.collection.children)
floors={i:unique('A%02d'%i,W.children)for i in range(1,8)}
COLS={}
for i,fl in floors.items():COLS[str(i)]=fl
COLS['M']=unique('13',sc.collection.children)
WIN=('win1','win2','win3','win1','win3','win4')
SEA=('sea','seab','sea','seas','sead')
M='M/东翼 · 地理课堂'
MAT={m.name.rsplit('  ·  ',1)[-1]:m for m in bpy.data.materials}
PZ=2.32;AZ=6.4;LEVEL=3.72;AX=-35.5;FW=151.45;CW=154.38;RW=163.08
BW=9.12;GAP=3.45;ENDX=47.31
def fz(f):return PZ if f==1 else AZ+(f-2)*LEVEL
def getcol(path):
 if not path:return sc.collection
 if path in COLS:return COLS[path]
 parent,_,name=path.rpartition('/');pc=getcol(parent)
 c=bpy.data.collections.new(name)
 pc.children.link(c);COLS[path]=c
 c.color_tag='COLOR_05'if parent else'COLOR_02'
 return c
def zone(path):
 global here
 here=path;getcol(path)
def link(o,col=None):getcol(col or here).objects.link(o);return o
def unlinked(d,n):return bpy.data.objects.new(n,d)
run(SRC/'geom.py');run(SRC/'components.py');run(SRC/'letter.py')
GEO=ROOT/'geography';key210='2/210  地理课堂 · 地形与地球仪'
XC=15.037;YC=137.645;Z=6.4
def loc(x,y,z):return (XC-x,YC-y,Z+z)
def room():return frame(XC,YC,Z,180)
def geo_zone(label):zone(key210+'/'+label)
def definitions(path):
 import ast
 t=ast.parse(path.read_text(encoding='utf8'))
 t.body=[n for n in t.body if isinstance(n,ast.FunctionDef)]
 exec(compile(t,str(path),'exec'),globals())
definitions(SRC/'classroom.py');definitions(SRC/'study.py')
definitions(UP/'books.py');definitions(UP/'decorate.py')
def pigment(key,title,color,rough=.48,metal=0.,power=0):
 assert key not in MAT,key
 ma=bpy.data.materials.new(title+'  ·  '+key)
 ma.diffuse_color=(*rgb(color),1.)
 ma.roughness=rough;ma.metallic=metal
 ma.use_nodes=True;bs=ma.node_tree.nodes.get('Principled BSDF')
 for field,val in [('Base Color',ma.diffuse_color[:]),('Emission Color',ma.diffuse_color[:]),('Metallic',metal),('Roughness',rough),('Emission Strength',power)]:
  bs.inputs[field].default_value=val
 MAT[key]=ma
def native(o,property,expr,index=None,**props):
 chan=o.driver_add(property)if index is None else o.driver_add(property,index)
 d=chan.driver;d.type='SCRIPTED'
 for variable,key in props.items():
  v=d.variables.new();v.name=variable;v.type='SINGLE_PROP'
  t=v.targets[0];t.id_type='OBJECT';t.id=controller;t.data_path='["'+knobs[key]+'"]'
 d.expression=expr
 assert d.is_simple_expression
 return d
def manual(o,name,initial,minv,maxv,tip,precision=1):
 o[name]=float(initial)
 o.id_properties_ui(name).update(min=float(minv),max=float(maxv),soft_min=float(minv),soft_max=float(maxv),default=float(initial),description=tip,precision=precision,step=.1 if maxv<=6 else 1.)
def pivot(o,where):
 old=o.matrix_world.copy()
 old.translation=o.location
 q=Vector(where)
 o.data.transform(Matrix.Translation(old.translation-q))
 o.location=q
def role(o,label):
 o['教学部件']=label;o['示意教室']='210'
 return o
geo_zone('00  展示控制')
controller=link(unlinked(None,'00   东翼地理课操作台  |  210 示范教室'))
controller.location=loc(-.383,2.771,1.309)
controller.empty_display_type='CUBE';controller.empty_display_size=.143;controller.show_in_front=True
controller.lock_location=controller.lock_scale=controller.lock_rotation=(True,)*3
knobs={}
def knob(k,title,value,mn,mx,tip,prec=1):
 knobs[k]=title;manual(controller,title,value,mn,mx,tip,prec)
knob('presets','00  机位演示',1,0,1,'第 91 至 94 帧展示原高程比例、地形放大和地球仪转动。设为 0 可全程手动调节。',0)
knob('factor','01  沙盘高差倍率',3.25,1,6,'对应地形相对海拔 200 米的竖向夸张倍数。1 与平面尺度一致。',2)
knob('contour','02  沙盘等高线',1,0,1,'显示海拔 300 米以上等高线，等高距为 100 米。',0)
knob('east','03  地球仪中央经线',110,-180,180,'输入经度以转动球面。东经用正数，西经用负数。')
knob('entry','04  教室前门',90,0,90,'前门沿门轴向走廊外开。')
knob('back','05  教室后门',90,0,90,'后门沿门轴向走廊外开。')
knob('fans','06  吊扇转速',55,0,124,'按每分钟转数计算。各扇叶随时间轴转动。')
knob('slate','07  课件下拉',100,0,100,'控制等高线与地形剖面卷图。拉到 100 查看全部图示。')
run(GEO/'space.py')
run(GEO/'relief.py')
run(GEO/'planet.py')
if '--props' not in argv:
 for name in ['lesson.py','desks.py']:run(GEO/name)
 if '--skip-tip' not in argv:run(GEO/'annex.py')
run(GEO/'views.py')
run(SRC/'native_clean.py')
bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
sc.frame_set(8);sc.camera=CAMS['inside'];bpy.context.view_layer.update()
master=unique('00   二层课堂操作台')
for o in list(bpy.context.selected_objects):o.select_set(False)
master.select_set(True);bpy.context.view_layer.objects.active=master
assert not bpy.utils.blend_paths(absolute=True) and not bpy.app.autoexec_fail
log('DONE',len(sc.objects),'objects',len(bpy.data.meshes),'meshes',meshcount(),len(CAMS),'cameras')
if '--no-save'not in argv:
 dest.parent.mkdir(exist_ok=True,parents=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
 log('SAVED',dest)
if '--preview'in argv:run(SRC/'preview.py')
