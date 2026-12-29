# SPDX-License-Identifier: GPL-3.0-or-later
"""Append the two special-purpose scenes. Retain independent lighting and
actions. Only share geometry with equal topology, shading and coordinates."""
import re
source=ROOT.parent/'Huaihua3'
def digest(mesh):
 # Extra attributes, vertex weights, split normals and key-block geometry need
 # separate copies. Generated rigid pieces have just the named point and face data.
 if mesh.shape_keys or mesh.animation_data or mesh.has_custom_normals or len(mesh.uv_layers) or len(mesh.color_attributes):return
 if any(not k.name.startswith('.') and k.name not in ('position','sharp_edge','sharp_face','material_index')for k in mesh.attributes):return
 h=hashlib.sha256()
 def feed(attr,key,count,dtype):
  a=np.empty(count*len(attr),dtype)
  if len(a):attr.foreach_get(key,a)
  h.update(a)
 h.update(str((len(mesh.vertices),len(mesh.edges),len(mesh.polygons),len(mesh.loops),len(mesh.materials))).encode())
 feed(mesh.vertices,'co',3,'f');feed(mesh.edges,'vertices',2,'i')
 feed(mesh.loops,'vertex_index',1,'i');feed(mesh.polygons,'loop_total',1,'i')
 feed(mesh.polygons,'material_index',1,'i');feed(mesh.polygons,'use_smooth',1,'?')
 feed(mesh.edges,'use_edge_sharp',1,'?')
 return h.digest()
def sign(mesh):
 return (len(mesh.vertices),len(mesh.edges),len(mesh.polygons),len(mesh.loops),len(mesh.materials))
def append_native(key,filename,title,notes):
 filename=Path(filename).resolve()
 assert filename.exists()and filename!=dest,(filename,dest)
 base={}
 if '--no-share' not in argv:
  for source_scene in [primary,cutaway]:
   for obj0 in source_scene.objects:
    if obj0.type!='MESH' or len(obj0.vertex_groups):continue
    m=obj0.data
    if not m.shape_keys and not m.animation_data:base.setdefault(sign(m),set()).add(m)
 with bpy.data.libraries.load(str(filename),link=False) as (srcfile,imported):
  assert len(srcfile.scenes)==1
  imported.scenes=srcfile.scenes
  imported.texts=[txt for txt in srcfile.texts if txt[:2]in notes]
 extra=imported.scenes[0]
 assert extra is not None
 extra.name=title
 for section in imported.texts:
  section.name=notes[section.name[:2]];section.use_fake_user=True
  section.current_line_index=0;section.current_character=0
 src=defaultdict(list)
 for ob in extra.objects:
  if ob.type=='MESH':src[ob.data].append(ob)
 shared=0;matches=0;remat=0
 memo={}
 for old,obs in src.items():
  if sign(old) not in base or any(len(x.vertex_groups)for x in obs):continue
  code=digest(old)
  if not code:continue
  target=None
  for m in base[sign(old)]:
   if m not in memo:memo[m]=digest(m)
   if memo[m]==code:target=m;break
  if target is None:continue
  # Slots are per-object so independently animated materials keep the proper
  # day and night keys, even if the underlying meshes are shared.
  for obj in obs:
   mats=[slot.material for slot in obj.material_slots]
   obj.data=target
   for slot,mat in zip(obj.material_slots,mats):
    slot.link='OBJECT'
    slot.material=mat
    remat+=1
   assert [s.material for s in obj.material_slots]==mats
  matches+=1;shared+=len(target.vertices)
 log('APPENDED',key,len(extra.objects),len(src),'unique meshes',matches,'reused',shared,'shared vertices',remat,'appearance slots')
 return extra
four=append_native('classrooms',opt('--floor',source/'HH3-Floor.blend'),'03  西段拆解 · 教室、南廊与西梯',{'01':'05 · 二层西段拆解说明'})
walk=append_native('movie',opt('--walk',source/'HH3-Walk.blend'),'05  主楼漫游 · 50 秒',{'00':'06 · 漫游说明','01':'07 · 逐镜头目录'})
for sc0,fr in [(cutaway,1),(four,1),(walk,1),(stack,2),(primary,8)]:
 activate(sc0,fr)
 if sc0 in [primary,four,stack]:
  name='00   '+('二层课堂' if sc0==primary else '拆解'if sc0==four else'主楼分层')
  ctrl=unique(name,sc0.objects)
  for selected in list(bpy.context.selected_objects):selected.select_set(False)
  ctrl.select_set(True)
  bpy.context.view_layer.objects.active=ctrl
 scene_cmd={'01':'00 · 打开前先读我','02':'04 · 主教学楼分层说明','03':'05 · 二层西段拆解说明','04':'01 · 机位目录','05':'06 · 漫游说明'}
 sc0['说明文本']=scene_cmd[sc0.name[:2]]
 log('ACTIVE',sc0.name,len(sc0.timeline_markers),sc0.frame_current,sc0.camera.name)
# Keep output paths relative. The scenes and their assets must be local.
for sc0 in bpy.data.scenes:assert sc0.library is None
for i in range(2):bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
for lib in list(bpy.data.libraries):
 linked=[m for pool in [bpy.data.scenes,bpy.data.meshes,bpy.data.materials,bpy.data.objects,bpy.data.images,bpy.data.collections,bpy.data.texts]for m in pool if m.library==lib]
 assert not linked,(lib.name,[m.name for m in linked[:5]])
 bpy.data.libraries.remove(lib)
# Native appends add an origin record to some resident data blocks, even
# when nothing remains linked. Duplicate only the ones with such metadata
# after reusing meshes. This also removes any machine-specific provenance.
def remove_origins():
 counts=Counter()
 for name in ('actions','materials','objects','lights','worlds','cameras','meshes','texts','collections'):
  group=getattr(bpy.data,name)
  for old in [item for item in group if item.library_weak_reference is not None]:
   n=old.name;flag=old.use_fake_user
   local=old.copy()
   assert local.library_weak_reference is None
   old.user_remap(local)
   old.use_fake_user=False
   old.name='unused local record'
   local.name=n;local.use_fake_user=flag
   counts[name]+=1
 log('LOCAL',counts)
 bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
remove_origins()
