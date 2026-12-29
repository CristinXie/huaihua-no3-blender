# SPDX-License-Identifier: GPL-3.0-or-later
import bpy,math,sys
from mathutils import Vector,Matrix
from math import cos,sin,radians
D=bpy.data;C=bpy.context
C.view_layer.update()
h0=radians(7.38);ang=h0-radians(90)
rootpoint=Vector((151.48+66.117*cos(h0)-1.027*sin(h0),109.57+66.117*sin(h0)+1.027*cos(h0),4.35))+Vector((12.14*sin(ang),-12.14*cos(ang),0))
hm=Matrix.Translation(rootpoint)@Matrix.Rotation(ang,4,'Z');hi=hm.inverted()
roots=['门厅与两层退台 · 主体','知味堂 · 门前宣传栏、盖板和支撑','知味堂 · 北门洞、玻璃门扇与门楣','知味堂 · 南门洞、玻璃门扇与门楣']
if '--metrics' in sys.argv:
 print('SPACE',tuple(rootpoint),flush=True)
 for name in roots:
  ob=D.objects[name]
  A=hi@ob.matrix_world
  print('ORIGINAL',name,ob.data.users,[t.name for t in ob.users_collection],len(ob.data.vertices),len(ob.data.polygons),flush=True)
  def loc(i):return tuple(round(v,4)for v in A@ob.data.vertices[i].co)
  for i in range(0,40,8):
   print(' loc',i,loc(i),loc(i+6),ob.data.materials[ob.data.polygons[(i//8)*6].material_index].name)
  print('ms',[(n,m.name)for n,m in enumerate(ob.data.materials)],flush=True)
 print('original entry in scene',D.objects[roots[1]].users_scene[:])
 print('support',[(m.name)for m in D.materials if m.name.endswith(('shopGlass','printDeep','sash','metal','exit','chalk','teal','mint','glassFrame','redHall','oldWhite','ledFace','banner','tile2','bbService','wood2','silverTrim','lightGlow'))])
