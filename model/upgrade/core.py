# SPDX-License-Identifier: GPL-3.0-or-later
"""Rebuild the two terminal stair halls, daylit passages and their teaching spaces.
This script can be used on either of the two full-size campus editions."""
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
dest=Path(option('--save',ROOT/'test/Complete.blend')).resolve()
assert dest!=Path(bpy.data.filepath).resolve()
bpy.context.preferences.filepaths.save_version=0
def run(file):
 path=Path(file);exec(compile(path.read_text(encoding='utf8'),str(path),'exec'),globals())
def log(*a):print('EDITION',*a,flush=True)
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
assert len(CAMS) in [65,75]
studio=len(CAMS)==75
RNG=random.Random(70933)
W=unique('01   教学楼',sc.collection.children)
floors={i:unique('A%02d'%i,W.children)for i in range(1,8)}
COLS={}
for i,fl in floors.items():COLS[str(i)]=fl
COLS['M']=unique('13',sc.collection.children)
WIN=('win1','win2','win3','win1','win3','win4')
SEA=('sea','seab','sea','seas','sead')
M='M/端厅与楼梯间'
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
zone('1')
run(UP/'shell.py')
run(UP/'stairs.py')
run(UP/'books.py')
run(UP/'reading.py')
run(UP/'decorate.py')
for f in range(1,7):
 prior=unique('东西端 · 采光梯间',floors[f].all_objects)
 bpy.data.objects.remove(prior,do_unlink=True)
 if f>1:open_east(f)
 for side in (-1,1):
  tag=('西端'if side<0 else'东端')+' · '+str(f)+'F'
  x=AX+side*(ENDX+4.16);z=fz(f);h=fz(f+1)-z
  zone(str(f)+'/'+('西端 · 采光厅与楼梯'if side<0 else'东端 · 转角连廊与楼梯'))
  with frame(x,0,z):
   hall_shell(f,side,h)
   hall_stairs(f,side,h)
   hall_details(f,side,h)
   if side<0:reading_area(f,h)
 log('END',f,x,z,h)
for co in list(bpy.data.collections):
 if len(co.objects)==0 and not len(co.children) and co.name.startswith('两端梯间与西连廊'):bpy.data.collections.remove(co)
if '--omit-extra' not in argv:run(UP/'extra.py')
run(UP/'present.py')
run(SRC/'native_clean.py')
bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
sc.frame_set(8);bpy.context.view_layer.update()
if studio:
 master=unique('00   二层课堂操作台');master.select_set(True);bpy.context.view_layer.objects.active=master
assert not bpy.utils.blend_paths(absolute=True) and not bpy.app.autoexec_fail
log('DONE',len(sc.objects),'objects',len(bpy.data.meshes),'meshes',meshcount(),len(CAMS),'cameras')
if '--no-save'not in argv:
 dest.parent.mkdir(exist_ok=True,parents=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
 log('SAVED',dest)
if '--preview'in argv:run(SRC/'preview.py')
