# SPDX-License-Identifier: GPL-3.0-or-later
"""Re-open a saved model and verify all scene, material and view bindings on disk."""
import bpy, sys, os, math, numpy as np
from collections import Counter
from pathlib import Path
dim=Counter()
print('PATH',bpy.data.filepath,'DEFAULT',bpy.context.scene.name,flush=True)
for screen in bpy.data.screens:
 if screen.name.startswith('Layout'):
  for a in screen.areas:
   if a.type=='VIEW_3D':
    v=a.spaces.active;r=v.region_3d
    print('LAYOUT',screen.name,r.view_perspective,v.camera and v.camera.name,round(r.view_camera_zoom,3),v.shading.type, v.shading.color_type)
    assert r.view_perspective=='CAMERA' and v.shading.color_type=='MATERIAL'
assert len(bpy.data.texts)>=3 and all(len(t.as_string())>42 for t in bpy.data.texts if t.name[0] in '012')
print('TEXTS',list(bpy.data.texts.keys()))
print('FILES',list(bpy.data.libraries),len(bpy.utils.blend_paths(absolute=True)),len(bpy.data.fonts),len([i for i in bpy.data.images if i.source=='FILE' and i.packed_file is None]))
if '--strict' in sys.argv:assert len(bpy.utils.blend_paths(absolute=True))==0 and len(bpy.data.libraries)==0
if '--mesh'in sys.argv:
 issues=[]
 for m in bpy.data.meshes:
  dim['vertices']+=len(m.vertices);dim['polygons']+=len(m.polygons)
  if len(m.vertices)==0 or len(m.polygons)==0:issues.append(m.name+' empty')
  if len(m.materials)==0 or any(x is None for x in m.materials):issues.append(m.name+' materials')
  vs=np.empty(len(m.vertices)*3,dtype=np.float32);m.vertices.foreach_get('co',vs)
  if not np.isfinite(vs).all():issues.append(m.name+' finite')
  if m.validate(verbose=False):issues.append(m.name+' validate')
 print('MESHES',len(bpy.data.meshes),dim,'issues',len(issues),issues[:20],flush=True)
 if '--strict' in sys.argv:assert not issues
keys={}
for s in bpy.data.scenes:
 bpy.context.window.scene=s;s.frame_set(s.frame_start);bpy.context.view_layer.update()
 nm='section'if s.name.startswith('二')else 'campus'
 k={m.frame:m.camera for m in s.timeline_markers if m.camera}
 print('SCENE',s.name,'elements',len(s.objects),'BASE',s.camera and s.camera.name,'background',s.world.name)
 assert s.camera==k[1] and len(k)==s.frame_end and s.camera['view_id']==nm
 for i in range(s.frame_start,s.frame_end+1):
  s.frame_set(i);o=s.camera
  assert o==k[i],(o.name,k[i].name)
  assert abs(o['exposure']-s.view_settings.exposure)<.0001
  keys[nm+'/'+str(i)]=(o.name,o['view_id'],o.data.type)
 s.frame_set(1)
 counts=Counter()
 for o in s.objects:
  if o.type=='MESH':
   counts['polys_as_placed']+=len(o.data.polygons);counts['meshes']+=1
  if '活动门扇'in o.name:counts['doors']+=1
  if '204 课桌 'in o.name:counts['204']+=1
  if '202 课桌 'in o.name:counts['202']+=1
  if '203 课桌 'in o.name:counts['203']+=1
 print('CAMERAS',len(k),'OBJECTS',counts,'DESIGN',s.get('模型性质','-'))
 assert counts['doors']==(4 if nm=='section' else 6) and counts['202']==(0 if nm=='section'else 56) and counts['204']==56 and counts['203']==56
 if nm=='section':assert len(k)==5
 if nm=='campus':assert len(k)>=46
print('VALIDATION COMPLETE',len(keys),'cameras')
if '--list'in sys.argv:
 import json
 Path(sys.argv[sys.argv.index('--list')+1]).write_text(json.dumps(keys,ensure_ascii=False,indent=2))
