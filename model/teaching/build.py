# SPDX-License-Identifier: GPL-3.0-or-later
"""Dedicated, editable teaching building. Generated from the campus immediately
before the combined scene build, preserving every classroom control."""
from pathlib import Path
import numpy as np,bpy,math,sys,re,os,time,random,json,hashlib,collections
from mathutils import Vector,Matrix,Euler
from math import pi,radians,sin,cos
ROOT=Path(__file__).resolve().parents[1];HERE=ROOT/'teaching'
argv=sys.argv[sys.argv.index('--')+1:]if'--'in sys.argv else[]
def opt(k,f):return argv[argv.index(k)+1]if k in argv else f
target=Path(opt('--save',ROOT/'test/Rooms.blend')).resolve()
assert target!=Path(bpy.data.filepath).resolve()
tic=time.monotonic()
def log(*args):print('TEACH',round(time.monotonic()-tic,1),*args,flush=True)
def run(file):
 p=HERE/file;exec(compile(p.read_text(encoding='utf8'),str(p),'exec'),globals())
def unique(t,items):
 q=[o for o in items if o.name.startswith(t)]
 assert len(q)==1,(t,len(q))
 return q[0]
def col(name,parent=None,tag=5):
 c=bpy.data.collections.new(name);c.color_tag='COLOR_%02d'%tag
 if parent is not None:parent.children.link(c)
 return c
def obj(name,data,c):
 t=bpy.data.objects.new(name,data);c.objects.link(t);return t
def fillet(o,w=0.0021,s=2):
 b=o.modifiers.new('边角高光','BEVEL');b.width=w;b.segments=s;b.limit_method='ANGLE';b.use_clamp_overlap=True;b.harden_normals=True
 return o
def purge():bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
CAMPUS='--campus'in argv
sc=bpy.context.scene
assert len(sc.timeline_markers)==118
sc.frame_set(8);bpy.context.view_layer.update()
bpy.context.preferences.filepaths.save_version=0
rng=random.Random(372449)
C={int(c.name[:2]):c for c in sc.collection.children}
W=C[1];floors={j:unique('A%02d'%j,W.children)for j in range(1,9)}
special=(204,203,202,210)
def fz(f):return 6.4+3.72*(f-2)
def rooms():
 for level in range(2,7):
  for n in range(1,12):
   x,y,deg=((-47.44,-56.56,-69.13,-78.25,-23.56,-14.44,-1.87,7.25)[n-1],158.73,-90)if n<=8 else (15.037,146.787-9.142*(n-9),180)
   yield level*100+n,(x,y,fz(level),deg)
layout=dict(rooms())
def xy(no,dx,dy,z=0.):
 x,y,base,deg=layout[no]
 return Vector((x+dy,y-dx,base+z)) if deg==-90 else Vector((x-dx,y-dy,base+z))
def numfor(o):
 return min(layout,key=lambda n:(xy(n,0.,0.)-o.location).length_squared)
MAT={m.name.rsplit('  ·  ',1)[-1]:m for m in bpy.data.materials}
for key in ('plinth','brass','pave','lawn','concrete','stone'):MAT[key].use_fake_user=True
if CAMPUS:
 orig={m.frame:m.camera for m in sc.timeline_markers if m.camera}
else:run('isolate.py')
run('seating.py')
run('cameras.py')
run('observer.py')
if CAMPUS:intro=unique('00 · ',bpy.data.texts)
else:run('readme.py')
sc.frame_set(204);bpy.context.view_layer.update()
assert sc.camera['view_id']=='class204'
for o in bpy.context.selected_objects:o.select_set(False)
ctrl=unique('00   二层课堂操作台',sc.objects)
ctrl.select_set(True);bpy.context.view_layer.objects.active=ctrl
for screen in bpy.data.screens:
 for ar in screen.areas:
  v=ar.spaces.active
  if ar.type=='VIEW_3D':
   v.clip_start=.027;v.clip_end=1200;v.use_local_camera=False;v.camera=sc.camera
   v.region_3d.view_location=(-35.5,134.5,13.02);v.region_3d.view_distance=133
   v.region_3d.view_rotation=Euler((radians(52),0,radians(-21))).to_quaternion()
   v.region_3d.view_perspective='CAMERA'if screen.name.startswith('Layout')else'ORTHO'
   v.region_3d.view_camera_zoom=17.8
   v.overlay.show_overlays=False;v.lock_camera=False;v.show_gizmo=True
   v.shading.type='SOLID';v.shading.studio_light='paint.sl';v.shading.color_type='MATERIAL'
   v.shading.show_object_outline=False;v.shading.show_cavity=True
  elif ar.type=='TEXT_EDITOR':
   v.text=intro;v.show_word_wrap=True;v.show_line_numbers=False;v.top=0;v.font_size=13
  elif ar.type=='PROPERTIES':v.context='OBJECT'
if not CAMPUS:
 sc.name='怀化三中 · 主教学楼  |  55 间教室逐桌编辑'
 sc['浏览']='在时间轴直接输入房号，或按第 8、9、10 帧依次进入数学课堂、南廊和西内梯。'
 sc['说明']='按公开影像推建。席号、课程、门窗、楼梯、家具和班号为编辑示意。'
 sc.render.filepath='//renders/Classrooms_'
 sc.render.resolution_x=2304;sc.render.resolution_y=1440;sc.render.resolution_percentage=100
 sc.render.use_persistent_data=False
 sc.cycles.samples=24
purge()
log('FINAL',len(sc.objects),'objects',len(bpy.data.meshes),'meshes',len(sc.timeline_markers),'cameras')
if '--nosave'not in argv:bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True,check_existing=False)
log('SAVED',target)
