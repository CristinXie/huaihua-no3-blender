# SPDX-License-Identifier: GPL-3.0-or-later
"""Fit a classroom to the visible features in the 2019 photographic reference.
Only original vector lettering, meshes, shaders and drivers remain in the saved file.
Works with either the isolated teaching block or the full campus before assembly."""
from pathlib import Path
import os,sys,bpy,bmesh,math,json,time,random,numpy as np,ast,collections
from math import cos,sin,atan2,tan,pi,radians,degrees,sqrt,tau,ceil,floor,hypot,exp
from mathutils import Matrix,Vector,Quaternion,Euler,geometry
from contextlib import contextmanager
from functools import lru_cache
from collections import defaultdict,Counter
ROOT=Path(__file__).resolve().parents[1];SRC=ROOT/'src';ASSETS=ROOT/'assets';HERE=ROOT/'class301'
argv=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else []
def option(k,d):return argv[argv.index(k)+1]if k in argv else d
dest=Path(option('--save',ROOT/'test/Lesson.blend')).resolve()
assert dest!=Path(bpy.data.filepath).resolve()
bpy.context.preferences.filepaths.save_version=0
start=time.monotonic()
def run(file):
 path=Path(file);exec(compile(path.read_text(encoding='utf8'),str(path),'exec'),globals())
def definitions(path):
 tree=ast.parse(path.read_text(encoding='utf8'))
 tree.body=[n for n in tree.body if isinstance(n,ast.FunctionDef)]
 exec(compile(tree,str(path),'exec'),globals())
def log(*a):print('LESSON',round(time.monotonic()-start,2),*a,flush=True)
def rnd(a,b):return RNG.uniform(a,b)
def pick(a):return RNG.choice(a)
def seq(a,b,n):return [a+(b-a)*i/max(n-1,1)for i in range(n)]
def one(prefix,base=None):
 obs=[o for o in (sc.objects if base is None else base)if o.name.startswith(prefix)]
 assert len(obs)==1,(prefix,len(obs),[o.name for o in obs[:12]])
 return obs[0]
def where(o):return o.matrix_world.translation.copy()
sc=bpy.context.scene
sc.frame_set(204);bpy.context.view_layer.update()
markers={m.frame:m for m in sc.timeline_markers if m.camera}
CAMPUS=len(bpy.data.scenes)>1
assert len(markers)==(178 if CAMPUS else 134)
rig=one('00   入座视角')
W=one('01   教学楼',sc.collection.children)
floors={j:one(f'A{j:02d}',W.children)for j in range(1,8)}
group=one('301   逐席编辑',floors[3].children)
group.name='301   逐席编辑 · 蓝色'
fixtures=one('301   设备、',group.children)
desk={i:sc.objects[f'301 课桌 {i:02d}']for i in range(1,57)}
chairs={i:sc.objects[f'301 座位 {i:02d}']for i in range(1,57)}
parents=defaultdict(list)
for o in W.all_objects:
 if o.parent:parents[o.parent].append(o)
LAMP=one('13   室内照明',sc.collection.children)
M='13/301   课堂光环境'
COLS={'301':group,'301/门窗':fixtures,'3':floors[3],'13':LAMP}
if not CAMPUS:COLS['00']=one('00   主楼展示底座',sc.collection.children)
def getcol(path):
 if not path:return sc.collection
 if path in COLS:return COLS[path]
 parent,_,name=path.rpartition('/');pc=getcol(parent)
 k=bpy.data.collections.new(name);pc.children.link(k);COLS[path]=k
 k.color_tag='COLOR_05'if parent else'COLOR_04'
 return k
def zone(path):
 global here
 here=path;getcol(path)
def link(o,col=None):getcol(col or here).objects.link(o);return o
def unlinked(d,n):return bpy.data.objects.new(n,d)
def parent_local(o,p,loc=(0.,0.,0.),angle=0.):
 o.parent=p;o.matrix_parent_inverse=Matrix.Identity(4);o.location=loc;o.rotation_euler=(0.,0.,angle)
def regroup(o,nc):
 for col in list(o.users_collection):col.objects.unlink(o)
 nc.objects.link(o)
PZ=2.32;AZ=6.4;LEVEL=3.72;AX=-35.5;FW=151.45;CW=154.38;RW=163.08
XC=-47.44;YC=158.73;Z0=10.12
def room():return frame(XC,YC,Z0,-90.)
def wp(x,y,z):return Vector((XC+y,YC-x,Z0+z))
def local301(point):
 a,b,c=point;return Vector((YC-b,a-XC,c-Z0))
def purge():bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
RNG=random.Random(20190305);studio=True
MAT={m.name.rsplit('  ·  ',1)[-1]:m for m in bpy.data.materials}
PAL={};BOOK=['bk'+str(i)for i in range(13)]
WIN=('win1','win2','win3','win1','win3','win4')
SEA=('sea','seab','sea','seas','sead')
definitions(SRC/'materials.py');run(SRC/'geom.py');run(SRC/'components.py');run(SRC/'letter.py')
definitions(SRC/'classroom.py');definitions(SRC/'study.py')
# Only replace the generated kit, the decorative shell and the handwritten lesson.
# The leaves, clerestories, original ceiling lights and shell keep their native motion.
remove=[o for o in fixtures.objects if o.type=='MESH'and o.data.name.startswith(('标准教室 · 前后黑板','课堂板书 ·','学习园地 · 窗台'))]
assert len(remove)==3,[(o.name,o.data.name)for o in fixtures.objects]
bpy.data.batch_remove(remove)
fixtures.name='301   活动门与合页'
markers[301].camera['课堂']='语文 · 短歌行'
group['参考']='据 2019 年招生资料中的教室照片提取陈设特征，301 的位置及课题为示意。'
for label in ('surfaces','moonlight','boards','front','windows','actions','textiles','stationery','porch','cameras','notes','neaten'):
 path=HERE/(label+'.py')
 if not path.is_file()and '--work'in argv:continue
 run(path)
 bpy.context.view_layer.update()
 log(label,len(sc.objects),len(bpy.data.meshes))
run(SRC/'native_clean.py')
purge();sc.frame_set(204);bpy.context.view_layer.update()
assert not bpy.utils.blend_paths(absolute=True)and not bpy.data.libraries and not bpy.app.autoexec_fail
log('SCOPE','campus'if CAMPUS else'standalone',len(sc.objects),'objects',len(bpy.data.collections),'collections',len(sc.timeline_markers),'cameras',meshcount())
if '--no-save'not in argv:
 dest.parent.mkdir(parents=True,exist_ok=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
 log('SAVED',dest)
if '--preview'in argv:run(SRC/'preview.py')
