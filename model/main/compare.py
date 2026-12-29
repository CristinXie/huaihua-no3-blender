# SPDX-License-Identifier: GPL-3.0-or-later
"""Fingerprint world-space poses, topology, camera, material bindings and lighting
before/after compilation. No names needed: Blender renames appended components.
Use with --record <directory>, followed by --compare <same directory>."""
import sys,os,bpy,math,hashlib,numpy as np,json,time
from pathlib import Path
from collections import Counter
args=sys.argv[sys.argv.index('--')+1:]
checking='--compare' in args
out=Path(args[args.index('--compare'if checking else'--record')+1]).resolve();out.mkdir(exist_ok=True,parents=True)
def log(*a):print('MATCH',*a,flush=True)
def digest(value):
 return hashlib.sha256(repr(value).encode('utf8')).hexdigest()
def fix(x):
 if isinstance(x,(int,bool,str))or x is None:return x
 if isinstance(x,float):return round(x,5) or 0.
 try:return tuple(fix(i)for i in x)
 except TypeError:return type(x).__name__
def nodevalues(n):
 ar=[n.bl_idname]
 for s in n.inputs:
  if s.is_linked:ar.append(tuple((l.from_node.name,l.from_socket.identifier)for l in s.links))
  elif hasattr(s,'default_value'):ar.append(fix(s.default_value))
 if n.type in ('VALUE','RGB'):ar.append(fix(n.outputs[0].default_value))
 for p in ['operation','blend_type','vector_type','distribution','gradient_type','noise_dimensions','wave_type','wave_profile','bands_direction','interpolation','extension','feature']:
  if hasattr(n,p):ar.append((p,fix(getattr(n,p))))
 if hasattr(n,'color_ramp'):ar.append(tuple((fix(t.position),fix(t.color))for t in n.color_ramp.elements))
 return tuple(ar)
def shader(m):
 if m is None:return None
 values=[fix(getattr(m,k,None)) for k in ['diffuse_color','color','metallic','roughness','energy','angle','shape','size','size_y','type','use_nodes']]
 if getattr(m,'use_nodes',False) and m.node_tree:values.extend(sorted((node.name,nodevalues(node)) for node in m.node_tree.nodes))
 return digest(values)
meshes={}
def meshkey(m):
 if m in meshes:return meshes[m]
 h=hashlib.sha256()
 def feed(seq,t,n=1,kind=np.dtype('i4')):
  a=np.empty(n*len(seq),kind)
  if len(a):seq.foreach_get(t,a)
  h.update(a)
 feed(m.vertices,'co',3,np.float32);feed(m.edges,'vertices',2);feed(m.loops,'vertex_index')
 feed(m.polygons,'loop_total');feed(m.polygons,'material_index');feed(m.polygons,'use_smooth',1,bool)
 feed(m.edges,'use_edge_sharp',1,bool)
 if m.shape_keys:
  for k in m.shape_keys.key_blocks:feed(k.data,'co',3,np.float32)
 meshes[m]=h.hexdigest();return meshes[m]
def evaluated(ob):
 # Blender populates the cached matrix on a non-active scene lazily. We
 # need the dependency graph used by the viewport and render, even when
 # the next frame is equal to the stored frame and no FCurve changed.
 return ob.evaluated_get(dg)
def pose(cam):
 cam=evaluated(cam)
 p=cam.data
 return (p.type,fix(cam.matrix_world),fix(p.lens),fix(p.ortho_scale),fix(p.shift_x),fix(p.shift_y),fix(p.clip_start),fix(p.clip_end),fix(p.dof.use_dof),fix(p.dof.focus_distance),fix(p.dof.aperture_fstop))
def snapshot(s,seq):
 global dg
 view=bpy.context.window
 view.scene=s
 entries={}
 obj=list(s.objects)
 allmeshes={o:meshkey(o.data) for o in obj if o.type=='MESH'}
 slots={o:tuple(m.material for m in o.material_slots)for o in allmeshes}
 mats=set(m for row in slots.values() for m in row)
 seen={};static={}
 for o in obj:
  if o.type=='MESH':static[o]=allmeshes[o]
  elif o.type=='LIGHT':static[o]=o.data.type
  elif o.type=='CAMERA':static[o]=o.get('view_id',o.get('镜头',''))
  else:static[o]=o.instance_type
 for n in seq:
  s.frame_set(n);bpy.context.view_layer.update()
  dg=bpy.context.evaluated_depsgraph_get()
  assert dg.scene==s
  mhash={m:shader(m) for m in mats}
  keys={}
  for fam in ['MESH','LIGHT','CAMERA','EMPTY']:
   group=[]
   for o in obj:
    if o.type!=fam:continue
    row=(static[o],fix(evaluated(o).matrix_world),o.hide_render,o.hide_viewport,fix(o.color))
    if fam=='MESH':
     if o.data.shape_keys:row+=(tuple(fix(k.value) for k in o.data.shape_keys.key_blocks),)
     ptr=slots[o]
     if ptr not in keys:keys[ptr]=digest(tuple(mhash[m]for m in ptr))
     row+=(keys[ptr],)
    elif fam=='LIGHT':row+=(shader(o.data),)
    elif fam=='CAMERA':row+=(pose(o),)
    group.append(digest(row))
   entries[f'{n:04d}.{fam}']=digest(sorted(group))
  entries[f'{n:04d}.VIEW']=digest((pose(s.camera),shader(s.world),fix(s.view_settings.exposure),s.view_settings.look,s.view_settings.view_transform))
 entries['SIZE']=[len(obj),len(allmeshes),len(mats),len(s.timeline_markers)]
 log('POSES',len(seq),s.name,entries['SIZE'])
 return entries
frames={87:[1,8,9,10,13,39,47,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87],
 16:list(range(1,17))+[40,68,90,124,144,168,192,224,255],
 5:[1,2,3,4,5],
 10:[1,45,85,176,247,368,390,441,502,579,615,631,717,822,935,1026,1027,1108,1124,1160,1200]}
frames[100]=frames[87]+list(range(88,101))
frames[118]=frames[100]+list(range(101,119))
frames[188]=frames[118]+list(range(120,135))+[201,202,203,204,210,301,304,405,509,603,611]
frames[190]=frames[188]+[135,136]
passed=0;errors=[]
for s in list(bpy.data.scenes):
 key=len(s.timeline_markers)
 if key==17 or s.name.startswith('06  '):continue
 target=out/('scene-%02d.json'%key)
 data=snapshot(s,frames[key])
 if checking:
  original=json.loads(target.read_text(encoding='utf8'))
  mismatch=sorted(k for k in original if data[k]!=original[k])
  if mismatch:errors.append((key,len(mismatch),mismatch[:12]))
  else:log('IDENTICAL',s.name)
 else:target.write_text(json.dumps(data,ensure_ascii=False,indent=1))
 passed+=len(frames[key])
if checking:assert len(bpy.data.scenes)in(5,6) and not errors,errors
log('FINISHED',passed,'scene states','compared'if checking else'signed')
