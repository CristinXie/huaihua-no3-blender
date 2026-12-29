# SPDX-License-Identifier: GPL-3.0-or-later
"""Extract the full detail three-room bay and the section of its west flights."""
import bpy,sys,os
from pathlib import Path
from mathutils import Vector
from collections import Counter
args=sys.argv[sys.argv.index('--')+1:]if'--'in sys.argv else []
def opt(k,d):return args[args.index(k)+1]if k in args else d
r=Path(__file__).resolve().parents[1]
dest=Path(opt('--save',r/'test/floorBase.blend')).resolve()
assert Path(bpy.data.filepath).resolve()!=dest
bpy.context.preferences.filepaths.save_version=0
sc=bpy.context.scene
assert len(sc.timeline_markers)==75
sc.frame_set(8);bpy.context.view_layer.update()
aux=next(k for k in bpy.data.scenes if k!=sc)
controller=next(o for o in sc.objects if '00  机位预设' in o)
controller['00  机位预设']=0.
# A separate timeline controls the assembly. Classroom sliders work independently.
kept={controller:'control'}
def main_group(n):return next(c for c in sc.collection.children if c.name.startswith(n))
main=next(c for c in main_group('01').children if c.name.startswith('A02'))
for g in main.children:
 if g.name[:3] in ('204','203','202'):
  for o in g.all_objects:kept[o]=g.name[:3]
shell=['西段 · 前后门、墙、采光窗','外廊 · 排水','外廊 · 窗沿','外廊 · 课桌','外廊 · 学生椅','外廊 · 翻开','西廊 · 花盆','廊上设备 · 釉砖缝','廊上设备 · 双面应急灯']
for o in main.all_objects:
 if o in kept:continue
 if any(o.name.startswith(p)for p in shell):kept[o]='shell'
 if o.name[:3]in ('202','203','204')and'活动门扇'in o.name:kept[o]=o.name[:3]
for o in main_group('15').all_objects:
 if o==controller:continue
 if o.type=='MESH':
  k=str(o.get('教室',int(o.name[:3])if o.name[:3].isdecimal()else 0))
  assert k in ('204','203','202'),o.name
  kept[o]=k
for o in main_group('13').all_objects:
 if o.type=='LIGHT'and o.name[:3]in ('204','203','202'):kept[o]=o.name[:3]
sun=next(o for o in sc.objects if o.type=='LIGHT'and o.data.type=='SUN')
kept[sun]='sun'
st=next(o for o in aux.objects if o.name.startswith('二层至三层 · 上下行'))
sc.collection.objects.link(st)
st.location+=Vector((-71.965,157.146,6.4))
kept[st]='西梯'
for m in list(sc.timeline_markers):sc.timeline_markers.remove(m)
sc.camera=None;sc.animation_data_clear()
bpy.data.scenes.remove(aux)
oldcols=list(sc.collection.children)
for o,t in kept.items():
 if o.name not in sc.collection.objects:sc.collection.objects.link(o)
 for c in list(o.users_collection):
  if c!=sc.collection:c.objects.unlink(o)
 o['模组']=t
 if o.animation_data:o.animation_data.action=None
 if o.type=='LIGHT'and o.data.animation_data:o.data.animation_data.action=None
for old in oldcols:sc.collection.children.unlink(old)
rm=[o for o in bpy.data.objects if o not in kept]
bpy.data.batch_remove(ids=rm)
bpy.data.batch_remove(ids=list(bpy.data.collections))
for t in list(bpy.data.texts):bpy.data.texts.remove(t)
for id in [sc.world,sc.world.node_tree]+[q.node_tree for q in bpy.data.materials if q.use_nodes]:
 if id and id.animation_data:id.animation_data.action=None
bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
bpy.context.view_layer.update()
C=Counter((o['模组'],o.type)for o in sc.objects)
print('GROUPS',len(sc.objects),C,flush=True)
print('CTR',controller.name,list(controller.keys()),flush=True)
print('SHAPES',len(bpy.data.shape_keys),'MATERIALS',len(bpy.data.materials),'LIGHTS',len(bpy.data.lights),'meshes',len(bpy.data.meshes),flush=True)
for o in sc.objects:
 if o['模组'] in ('shell','西梯'):print('SHELL',o.name,len(o.data.polygons),tuple(round(v,3)for v in o.location))
for k in ('202','203','204'):
 t=[o for o in sc.objects if o.name.startswith(k+' 课桌 ')]
 assert len(t)==56,(k,len(t))
 b=[o for o in sc.objects if o.get('教室')==int(k)]
 print('ROOM',k,'ACTORS',len(b))
for k in list(sc.keys()):del sc[k]
sc.name='怀化三中 · 主教学楼二层西段'
bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
print('SAVED',dest,flush=True)
