# SPDX-License-Identifier: GPL-3.0-or-later
"""Individual grain and eased corners of the three low stone treads visible beside the bookshop."""
import bpy
from math import pi
D=bpy.data
def step_covers():
 ground=next(o for o in D.objects if o.name.startswith('书屋 · 防滑台阶'))
 parent=ground.users_collection[0]
 shades=[]
 for i,(c1,c2)in enumerate([('AB9784','816F66'),('B89D88','95796C'),('C3AC98','A59383'),('9D887C','736960'),('BEAE9A','978579'),('CBBBA5','A39584'),('CFBDA9','B5A792'),('958677','7C7164')]):
  m=D.materials.new('书屋踏步 · '+('石材 %02d'%(i+1) if i<7 else '防滑细槽'))
  m.use_nodes=True;t=m.node_tree
  m.diffuse_color=color(c1);bs=t.nodes['Principled BSDF'];bs.location=(171,180);t.nodes['Material Output'].location=(511,185)
  bs.inputs['Roughness'].default_value=.446+.032*(i%4)
  ge=t.nodes.new('ShaderNodeNewGeometry');ge.location=(-812,155)
  tex=t.nodes.new('ShaderNodeTexNoise');tex.location=(-602,156);tex.inputs['Scale'].default_value=22.;tex.inputs['Detail'].default_value=4.125
  t.links.new(ge.outputs[0],tex.inputs[0])
  tint=t.nodes.new('ShaderNodeValToRGB');tint.location=(-318,201)
  for e,c,p in zip(tint.color_ramp.elements,[c1,c2],[.288,.761]):e.position=p;e.color=color(c)
  t.links.new(tex.outputs[0],tint.inputs[0]);t.links.new(tint.outputs[0],bs.inputs['Base Color'])
  shades.append(m)
 # The slim side bay shares the same steps. Its original stone projection was deeper by 163 mm.
 wing=next(o for o in D.objects if o.name.startswith('临路 · 米色瓷墙'))
 mesh=wing.data
 clip=wing.matrix_world.inverted_safe()
 coords={v:mesh.materials[p.material_index].name.split('  ·  ')[-1] for p in mesh.polygons for v in p.vertices}
 count=0
 for v in mesh.vertices:
  u=wing.matrix_world@v.co
  k=coords[v.index]
  if u.z>.778:continue
  if k=='tileStone' and abs(u.y-(55.374+2.9035))<.0004:
   u.y=55.374+2.7405
  elif k=='marble' and any(abs(u.z-(.269+.160+.134*j))<.0003 for j in range(3)):
   u.z-=.01
  else:continue
  v.co=clip@u;count+=1
 mesh.update()
 print('WING',count,flush=True)
 assert count==16,count
 vs=[];fs=[];ms=[]
 def box(x0,y0,z0,x1,y1,z1,k):
  assert x0<x1 and y0<y1 and z0<z1
  i=len(vs)
  for z in (z0,z1):
   for x,y in [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]:vs.append((x,y,z))
  for seq in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
   fs.append([i+ind for ind in seq]);ms.append(k)
 for i in range(3):
  front=-3.5325+.322*i;top=.15+.134*i
  lx=.145 if i==2 else .313
  for j in range(20):
   x=-2.3265+j*21.428/20+.002
   end=x+21.428/20-.004
   k=(1,2,1,0,2,3,0,2,1,0,2,1,0,2,0,1,2,4)[(j+i*5)%18]
   box(x,front-.006,top-.133,end,front+.002,top-.024,k)
   box(x,front-.014,top-.024,end,front-.0008,top+.0008,4+(j+2*i)%3)
   box(x,front+.055,top-.014,end,front+lx,top,5+(j+i)%2)
   for delta in [.068,.081]:box(x,front+delta,top-.0005,end,front+delta+.006,top+.0013,7)
  box(-2.341,front-.014,-.031,-2.325,front+.30785,top+.001,1+i%2)

 me=D.meshes.new('书屋门前 · 三阶石材与窄边');me.from_pydata(vs,[],fs)
 for m in shades:me.materials.append(m)
 for p,k in zip(me.polygons,ms):p.material_index=k
 me.update();assert not me.validate()
 o=D.objects.new('书屋门前 · 三阶石材、踏步封边与防滑细槽',me)
 parent.objects.link(o);o.location=(-103.62,55.374,.269);o.rotation_euler.z=pi
 bev=o.modifiers.new('磨圆石边','BEVEL');bev.width=.00165;bev.segments=2;bev.limit_method='ANGLE'
 print('TREADS',parent.name,len(me.polygons),flush=True)
