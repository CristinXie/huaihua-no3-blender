# SPDX-License-Identifier: GPL-3.0-or-later
"""Compile the delivered scenes as one native Blender file. No script is
required to open or to operate the model. Use --help in the source launcher."""
from pathlib import Path
import os,sys,bpy,bmesh,math,json,time,random,numpy as np,hashlib
from math import cos,sin,atan2,tan,pi,radians,degrees,sqrt,tau,ceil,floor,hypot
from mathutils import Matrix,Vector,Quaternion,Euler,geometry
from contextlib import contextmanager
from functools import lru_cache
from collections import defaultdict,Counter
ROOT=Path(__file__).resolve().parents[1];SRC=ROOT/'src';ASSETS=ROOT/'assets';MODULE=ROOT/'main'
argv=sys.argv[sys.argv.index('--')+1:]if '--' in sys.argv else []
def opt(k,d):return argv[argv.index(k)+1]if k in argv else d
dest=Path(opt('--save',ROOT/'test/HH3.blend')).resolve()
assert dest!=Path(bpy.data.filepath).resolve()
bpy.context.preferences.filepaths.save_version=0
def run(file):
 path=Path(file);exec(compile(path.read_text(encoding='utf8'),str(path),'exec'),globals())
def log(*a):print('MERGE',*a,flush=True)
def rnd(a,b):return RNG.uniform(a,b)
def pick(a):return RNG.choice(a)
def seq(a,b,n):return [a+(b-a)*i/max(n-1,1)for i in range(n)]
def rgb(color):
 c=[int(color[i:i+2],16)/255 for i in range(0,6,2)]
 return tuple(t/12.92 if t<=.04045 else ((t+.055)/1.055)**2.4 for t in c)
def unique(name,pool):
 found=[o for o in pool if o.name.startswith(name)]
 if len(found)!=1:raise ValueError((name,len(found)))
 return found[0]
primary=bpy.context.scene
primary.frame_set(8);bpy.context.view_layer.update()
assert len(primary.timeline_markers) in (87,100,118,188,190)
enhanced=len(primary.timeline_markers)>=100
full_rooms=len(primary.timeline_markers)>=118
cutaway=next(q for q in bpy.data.scenes if q!=primary)
assert len(cutaway.timeline_markers)==5
primary.name='01  怀化三中 · 迎丰中路校区'
cutaway.name='04  二层剖视 · 西梯和两间教室'
W=unique('01   教学楼',primary.collection.children);rig=unique('15   课堂',primary.collection.children)
floors={j:unique('A%02d'%j,W.children)for j in range(1,9)}
RNG=random.Random(80034)
MAT={m.name.rsplit('  ·  ',1)[-1]:m for m in bpy.data.materials}
PZ=2.32;AZ=6.4;LEVEL=3.72;AX=-35.5;AY=140.
def fz(f):return PZ if f==1 else AZ+(f-2)*LEVEL
def slabbase(f):return fz(f)-.193
stack=bpy.data.scenes.new('02  主教学楼 · 逐层拆解')
sc=stack
sc.world=primary.world
sc.render.engine='CYCLES';sc.render.fps=24
sc.unit_settings.system='METRIC';sc.unit_settings.length_unit='METERS'
sc.render.resolution_x=2880;sc.render.resolution_y=1800;sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB'
sc.render.filepath='//renders/HH3_Structure_'
sc.render.use_stamp=False
sc.cycles.samples=32;sc.cycles.max_bounces=5;sc.cycles.glossy_bounces=2
sc.cycles.diffuse_bounces=3;sc.cycles.transparent_max_bounces=9
sc.cycles.use_denoising=True;sc.cycles.adaptive_threshold=.028;sc.cycles.sample_clamp_indirect=4.75
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
COLS={}
def getcol(path):
 if not path:return sc.collection
 if path in COLS:return COLS[path]
 parent,_,name=path.rpartition('/');pc=getcol(parent)
 k=bpy.data.collections.new(name);pc.children.link(k);COLS[path]=k
 k.color_tag='COLOR_05'if parent else'COLOR_02'
 return k
def zone(path):
 global here
 here=path;getcol(path)
def link(o,col=None):getcol(col or here).objects.link(o);return o
def unlinked(d,n):return bpy.data.objects.new(n,d)
def activate(q,n):
 bpy.context.window.scene=q
 q.frame_set(n);bpy.context.view_layer.update()
activate(stack,1)
run(SRC/'geom.py')
run(MODULE/'levels.py')
run(MODULE/'plates.py')
run(MODULE/'legend.py')
run(MODULE/'lenses.py')
run(SRC/'native_clean.py')
if '--stack-only' not in argv:
 activate(primary,8)
 run(MODULE/'append.py')
 run(MODULE/'intro.py')
 run(MODULE/'manual.py')
else:activate(stack,2)
bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
log('TOTAL',len(bpy.data.scenes),'scenes',len(bpy.data.meshes),'meshes',len(bpy.data.objects),'objects',meshcount())
log('DEPS',set(bpy.utils.blend_paths(absolute=True)),len(bpy.data.libraries),[t.name for t in bpy.data.texts],bpy.app.autoexec_fail)
assert not bpy.utils.blend_paths(absolute=True) and not bpy.app.autoexec_fail and not bpy.data.libraries
if '--no-save'not in argv:
 dest.parent.mkdir(exist_ok=True,parents=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
 log('SAVED',dest)
if '--preview'in argv:
 activate(stack,2)
 run(SRC/'preview.py')
