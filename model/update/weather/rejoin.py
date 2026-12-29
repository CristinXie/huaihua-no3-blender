# SPDX-License-Identifier: GPL-3.0-or-later
"""Apply the existing wet/dusk overrides of the paving to its new granite and inlay shaders."""
from pathlib import Path
import bpy, os
D=bpy.data;C=bpy.context
U=Path(__file__).resolve().parents[1]
orig=Path(D.filepath).parent/'HH3-Edition.blend'
dest=Path(D.filepath).parent/'season.blend'
S={int(s.name[:2]):s for s in D.scenes}
def out(*x):print('PLAZA',*x,flush=True)
assert Path(D.filepath).name=='courtview.blend' and orig.is_file()
assert C.scene==S[8] and C.scene.frame_current==4
assert len(D.actions)==641 and not D.libraries
def actionname(n):return 'Shader NodetreeAction.%03d'%n
missing=[actionname(n)for n in [3,4,50,51,52]]
assert not any(a in D.actions for a in missing)
with D.libraries.load(str(orig),link=False)as (a,b):
 assert set(missing)<=set(a.actions)
 b.actions=missing
assert all(q and not q.library for q in b.actions)
for l in list(D.libraries):
 assert not l.users_id
 D.libraries.remove(l)
assert not D.libraries
def install(m,number):
 act=D.actions[actionname(number)]
 tree=m.node_tree
 assert not tree.animation_data
 orig=list(tree.nodes)
 bs=tree.nodes['Principled BSDF']
 assert bs.inputs[19].name=='Coat Weight'
 assert bs.inputs['Coat Weight'].default_value==0
 x=bs.location.x;y=bs.location.y
 # Preserve the original dry shader, its site coordinates, granite texture and micro-surface.
 for node in orig:
  if node.name in ('Mix','Mix.001','Mix (Legacy)'):node.name='干态 · '+node.name
  if node.type in ('BSDF_PRINCIPLED','OUTPUT_MATERIAL'):node.location.x+=434
 low=min(o.location.y for o in orig if o.type not in ('OUTPUT_MATERIAL','BSDF_PRINCIPLED'))-659.
 def add(typ,label,xx,yy,name=None):
  node=tree.nodes.new('ShaderNode'+typ)
  node.label=label;node.location=(x+xx,yy)
  if name:node.name=name;assert node.name==name
  return node
 wire=tree.links.new
 xyz=add('NewGeometry','积水 · 世界坐标',-953,low)
 tex=add('TexNoise','石面湿度起伏',-708,low)
 tex.inputs['Scale'].default_value=.941;tex.inputs['Detail'].default_value=5.1;tex.inputs['Roughness'].default_value=.661
 wire(xyz.outputs[0],tex.inputs['Vector'])
 gloss=add('MapRange','水膜微表面',-441,low)
 for i,t in enumerate((.256,.732,.043,.337),1):gloss.inputs[i].default_value=t
 wire(tex.outputs[0],gloss.inputs[0])
 for prop,registered,lab,yy in [('Coat Roughness','Mix','面层 · 干湿变化',low-196),('Roughness','Mix.001','石材 · 干湿变化',low+135),('Base Color','Mix (Legacy)','受潮变深',y+15)]:
  socket=bs.inputs[prop]
  old=socket.links[0].from_socket if socket.is_linked else None
  if prop=='Base Color':
   t=add('MixRGB',lab,120,yy,registered)
   t.blend_type='MULTIPLY'
   if old:wire(old,t.inputs[1])
   else:t.inputs[1].default_value=socket.default_value[:]
   t.inputs[2].default_value=(.411,.426,.451,1.)
  else:
   t=add('Mix',lab,100,yy,registered);t.data_type='FLOAT'
   if old:wire(old,t.inputs[2])
   else:t.inputs[2].default_value=socket.default_value
   wire(gloss.outputs[0],t.inputs[3])
  t.inputs[0].default_value=0.
  wire(t.outputs[0],socket)
 tree.animation_data_create().action=act
 assert len(act.fcurves)==4
 for f in act.fcurves:
  assert abs(tree.path_resolve(f.data_path)-f.evaluate(1))<1e-6,(m.name,f.data_path)
 m['路面状态']='与 05 漫游的灯光和时刻同步' if number>=30 else '场景 01 的日景、雨后和傍晚'
 return act
base={m.name.rsplit('  ·  ',1)[-1]:m for m in D.materials}
keys=['walkP%d'%j for j in range(8)]+['marblePts','pinkTile']
# Each new grain/colour receives the original weather interpolation associated with its group.
pairs=[(1,50),(4,51),(3,52),(3,52),(1,50),(4,51),(4,51),(3,52),(6,40),(1,50)]
names={};used=[];demo=[]
for k,(num,film) in zip(keys,pairs):
 material=base[k];animate=material.copy()
 animate.name='05 · '+material.name
 names[material]=animate
 demo.extend([install(material,num),install(animate,film)])
 out(k,'weather',num,'dusk',film)
for o in S[5].objects:
 if o.type!='MESH':continue
 for slot in o.material_slots:
  mat=slot.material
  if mat not in names:continue
  assert o.name not in S[1].objects,(o.name,mat.name)
  slot.link='OBJECT';slot.material=names[mat]
  used.append((o.name,slot.material.name))
for mat,walk in names.items():
 assert walk.users>=1 and mat.users>=1,(mat.name,mat.users,walk.users)
out('changes',len(used),'animated materials',len(demo),'channels',len(D.actions))
assert len(D.actions)==646 and all(q.users>0 for q in D.actions)
assert not bpy.utils.blend_paths(absolute=True,packed=False) and not D.libraries
S[5]['铺装']='广场十种新石材与原有昼夜过渡同步。'
S[1]['广场铺装']='原有地砖的干湿变化已转接到灰色石板和红灰镶边。'
C.preferences.filepaths.save_version=0
tmp=dest.with_name('season-stage.blend')
bpy.ops.wm.save_as_mainfile(filepath=str(tmp),compress=True,relative_remap=False)
assert tmp.stat().st_size>225000000
tmp.replace(dest)
out('saved',dest,dest.stat().st_size)
