# SPDX-License-Identifier: GPL-3.0-or-later
import os,sys,json,math,bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'output'
idx={};proj={}
for s in bpy.data.scenes:
 key='cut'if s.name.startswith('二')else'campus'
 bpy.context.window.scene=s;s.frame_set(1)
 bpy.context.view_layer.update()
 cams={mk.camera['view_id']:(mk.frame,mk.camera)for mk in s.timeline_markers if mk.camera}
 ref=cams['plan'if key=='cut'else'north'][1]
 for v,(fr,o)in cams.items():
  di=o.matrix_world.to_quaternion()@Vector((0,0,-1))
  yaw=math.degrees(math.atan2(di.x,di.y));tilt=math.degrees(math.asin(max(-1,min(1,di.z))))
  idx[v]={'frame':fr,'name':o.name[4:],'pos':[round(q,4)for q in o.location],'ev':round(o['exposure'],4),'yaw':round(yaw,4),'tilt':round(tilt,4),'lens':round(o.data.lens,4),'shift':round(o.data.shift_y,4)}
  if v in ['library','gym','cafe','lab','english','main']:print(v,idx[v])
  if v in ['north','campus','section','plan','deskplan','cutstair']:
   ref0=world_to_camera_view(s,o,Vector((0,0,0)))
   steps=[world_to_camera_view(s,o,Vector(p))-ref0 for p in [(1,0,0),(0,1,0),(0,0,1)]]
   if o.data.type=='ORTHO':proj[v]={'base':ref0[:],'step':[k[:]for k in steps]}
   else:
    def transform(p0):
     p=world_to_camera_view(s,o,Vector(p0))
     return Vector((p.x*p.z,p.y*p.z,p.z))
    r=transform((0,0,0))
    proj[v]={'base':r[:],'step':[((transform(p)-r)/100)[:]for p in [(100,0,0),(0,100,0),(0,0,100)]]}
(out/'views.json').write_text(json.dumps(idx,ensure_ascii=False,indent=1))
(out/'projection.json').write_text(json.dumps(proj,ensure_ascii=False,indent=1))
