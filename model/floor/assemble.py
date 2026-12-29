# SPDX-License-Identifier: GPL-3.0-or-later
"""A native exploded section for classrooms 202 to 204 and the west stair.
All mechanisms in the resulting file are native object transforms and drivers."""
from pathlib import Path
import os,sys,bpy,bmesh,math,json,time,random,numpy as np
from math import cos,sin,atan2,tan,pi,radians,degrees,sqrt,tau,ceil,floor,hypot
from mathutils import Matrix,Vector,Quaternion,Euler,geometry
from contextlib import contextmanager
from functools import lru_cache
from collections import Counter,defaultdict
ROOT=Path(__file__).resolve().parents[1];SRC=ROOT/'src';ASSETS=ROOT/'assets';folder=ROOT/'floor'
argv=sys.argv[sys.argv.index('--')+1:] if '--'in sys.argv else []
def opt(k,d):return argv[argv.index(k)+1]if k in argv else d
dest=Path(opt('--save',ROOT/'test/Floor.blend')).resolve()
assert dest!=Path(bpy.data.filepath).resolve()
bpy.context.preferences.filepaths.save_version=0
def run(p):
 src=Path(p)
 exec(compile(src.read_text(encoding='utf8'),str(src),'exec'),globals())
def log(*a):print('FLOOR',*a,flush=True)
sc=bpy.context.scene;sc.frame_set(1)
initial=list(sc.objects)
assert len(initial)>620 and all('模组'in o for o in initial)
master=next(o for o in initial if o['模组']=='control')
sun=next(o for o in initial if o['模组']=='sun')
RNG=random.Random(211)
def rnd(a,b):return RNG.uniform(a,b)
def pick(t):return RNG.choice(t)
def seq(a,b,n):return [a+(b-a)*i/max(1,n-1)for i in range(n)]
def rgb(h):
 c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(t/12.92 if t<=.04045 else ((t+.055)/1.055)**2.4 for t in c)
MAT={m.name.rsplit('  ·  ',1)[-1]:m for m in bpy.data.materials}
def surface(key,title,color,rough=.48,metal=0.0,energy=0.):
 col=(*rgb(color),1.)
 m=bpy.data.materials.new(title+'  ·  '+key);MAT[key]=m
 m.use_nodes=True;m.roughness=rough;m.metallic=metal;m.diffuse_color=col
 bs=m.node_tree.nodes.get('Principled BSDF')
 for k,v in [('Base Color',col),('Roughness',rough),('Metallic',metal),('Emission Color',col),('Emission Strength',energy)]:bs.inputs[k].default_value=v
 if hasattr(m.cycles,'emission_sampling'):m.cycles.emission_sampling='NONE'
 return m
for params in [('sCarbon','细砂黑铝','193340',.48,.19),('sInk','墨蓝','1F4358',.62),('sGold','哑金边','D0A260',.36,.54),('sPaper','模型底纸','EAE7DF',.84),('sIvory','瓷白字','FDF7EA',.42,0,.13),('sTeal','孔雀绿','237467',.58),('sCinna','朱砂红','AB4D39',.61),('sCobalt','靛青','24598A',.56),('sOchre','赭石','81533C',.57),('sConcrete','剖切面','ABB6BA',.77),('sWarm','细砂白','F2EDE3',.64),('sShadow','底边压条','293138',.56),('sMint','内衬','C7DFD9',.67),('sFloor','水磨石','CBC9BF',.75),('sRoof','板面','D7DCDA',.66),('sBlueGrey','设备衬板','2F495E',.58),('sFlush','衬板槽纹','5B7B8D',.69),('sSteel','铝条','B9C3C6',.41,.6),('sOrange','止步条','D78425',.62)]:
 surface(*params)
# Bay widths are the construction grid of the model, not a school survey.
BAYS=['204','203','西梯','202']
X=[-82.81,-73.69,-64.57,-61.12,-52.]
C={k:(X[i+1]+X[i])*.5 for i,k in enumerate(BAYS)}
Y=157.146;Z=6.4;OX=(X[0]+X[-1])*.5
W={k:round(X[i+1]-X[i],4)for i,k in enumerate(BAYS)}
SHORT={'204':'数学教室','203':'语文教室','202':'英语教室','西梯':'折返楼梯'}
COLORS={'204':'sCobalt','203':'sOchre','西梯':'sCinna','202':'sTeal'}
SECTS={k:('%02d   '%(i+1))+k+'   '+SHORT[k]for i,k in enumerate(BAYS)}
SLOT={'bay':'A   基座与楼板','structure':'B   固定墙面与走廊','window':'C   前墙、门扇与采光窗','half':'D   半高剖面','desk':'E   课桌与学生椅','kit':'F   课本、书包与文具','lesson':'G   讲台、板书和班级陈设','tools':'H   推拉屏、布帘与壁扇','gear':'J   吊灯、吊扇与投影仪','cover':'K   楼板与顶棚','label':'L   索引压条','light':'M   工作照明','lining':'N   设备展示衬板','back':'O   后排展示墙','lowback':'P   后墙齐腰截面','hinge':'Q   轴销与衬套'}
CONTROL='00   操作与演示';LIGHT='05   柔光与衬底';LENS='06   机位'
COLS={};here=CONTROL
def getcol(path):
 if not path:return sc.collection
 if path in COLS:return COLS[path]
 parent,_,name=path.rpartition('/')
 c=bpy.data.collections.new(name);getcol(parent).children.link(c)
 COLS[path]=c
 n=next((i for i,k in enumerate(BAYS)if path.startswith(SECTS[k])),None)
 c.color_tag='COLOR_08' if n is None else ['COLOR_05','COLOR_03','COLOR_01','COLOR_04'][n]
 return c
def zone(path):
 global here
 here=path;getcol(path)
def unlinked(d,n):return bpy.data.objects.new(n,d)
def link(o,col=None):
 c=getcol(col or here)
 if o.name not in c.objects:c.objects.link(o)
 return o
def relocate(o,col):
 c=getcol(col);link(o,col)
 for prev in list(o.users_collection):
  if prev!=c:prev.objects.unlink(o)
def slot(k,level):return SECTS[k]+'/'+SLOT[level]
for v in [CONTROL]+list(SECTS.values())+[LIGHT,LENS]:getcol(v)
for k in BAYS:
 for lev in SLOT:getcol(slot(k,lev))
run(SRC/'geom.py')
run(folder/'motion.py')
run(folder/'pieces.py')
run(folder/'details.py')
run(folder/'staging.py')
run(SRC/'native_clean.py')
bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
for i in range(3):
 for c in list(bpy.data.collections):
  if not len(c.objects)and not len(c.children):bpy.data.collections.remove(c)
sc.frame_set(1);bpy.context.view_layer.update()
assert not bpy.utils.blend_paths(absolute=True)
log('DONE',len(sc.objects),len(bpy.data.meshes),meshcount(),'drivers',len(channels),'frames',sc.frame_end)
if '--no-save'not in argv:
 dest.parent.mkdir(exist_ok=True,parents=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
 log('SAVED',dest)
if '--preview'in argv:run(SRC/'preview.py')
