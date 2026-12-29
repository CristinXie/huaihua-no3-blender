# SPDX-License-Identifier: GPL-3.0-or-later
"""Letter proportions and physical mask for the west-facing LED board."""
import bpy
import math
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def motto_glyphs():
 # Physical outlines of the typeface used to construct these meshes (thousandths of an em).
 specs=[[(848,838),(890,797),(870,912),(911,850),(851,178),(580,945),(790,669),(920,792)],[(822,522),(856,807),(820,904),(690,870),(795,951),(935,896),(790,669),(894,752)]]
 a=math.radians(7.38-90);axis=Vector((math.cos(a),math.sin(a),0));dep=Vector((-math.sin(a),math.cos(a),0.))
 for i,side in enumerate(('左','右')):
  motto=geto('知味堂 · '+side+'联 · ')
  assert '书体复核'not in motto
  M=motto.matrix_world.copy();I=M.inverted()
  levels=[4.35+13.817-6.338*j+(1.5-k)*5.713/4 for j in range(2) for k in range(4)]
  # Rods share the same coordinate basis so they move with each letter.
  ref=M.translation.copy()
  glyph_start=[500.]*8;glyph_end=[-500.]*8
  for v in motto.data.vertices:
   w=M@v.co;j=min(range(8),key=lambda j:abs(w.z-levels[j]))
   d=w.z-levels[j]
   assert abs(d)<.553
   width,height=specs[i][j]
   neww=.984*(width/839.)**.71
   newh=1.014*(height/852.)**.908
   if i==0 and j==4:newh=.227;neww=.969
   if i==0 and j==5:neww=.79
   w+=axis*((w-ref).dot(axis)*(neww/.984-1.0))
   w.z=levels[j]+d*newh/(5.713/4*.759)
   v.co=I@w
   glyph_start[j]=min(glyph_start[j],w.z);glyph_end[j]=max(glyph_end[j],w.z)
  motto.data.update()
  real=[round(b-a,3)for a,b in zip(glyph_start,glyph_end)]
  if i==0:assert abs(real[4]-.227)<.002
  motto['书体复核']='按原笔画外框单字校准，保留笔锋和字间留白。'
  print('GOLD',motto.name,real,flush=True)
 # Match the screen position of the hall name in the first supplied image.
 cam=geto('07 · 01  蓝跑道')
 cam.data.shift_x=-.0296;cam.data.shift_y=-.0042

def cell_dist(tree,pitch):
 n=tree.nodes;link=tree.links.new
 geo=pg(tree,'NewGeometry',-1834,104,'屏面位置')
 split=pg(tree,'SeparateXYZ',-1631,24,'西侧立面');link(geo.outputs[0],split.inputs[0])
 join=pg(tree,'CombineXYZ',-1408,35,'点阵坐标');link(split.outputs[1],join.inputs[0]);link(split.outputs[2],join.inputs[1])
 incr=pg(tree,'VectorMath',-1207,13,'灯珠间距');incr.operation='SCALE';incr.inputs['Scale'].default_value=1./pitch;link(join.outputs[0],incr.inputs[0])
 local=pg(tree,'VectorMath',-986,16,'单元位置');local.operation='FRACTION';link(incr.outputs[0],local.inputs[0])
 dist=pg(tree,'VectorMath',-733,22,'中心距离');dist.operation='DISTANCE';dist.inputs[1].default_value=(.5,.5,0.)
 link(local.outputs[0],dist.inputs[0])
 return dist.outputs[1]
def led_surfaces(mode,pitch):
 m=getm('ledFace');t=m.node_tree;bs=t.nodes.get('Principled BSDF');bs.location=(513,267);t.nodes.get('Material Output').location=(900,236)
 d=cell_dist(t,pitch)
 ramp=pg(t,'ValToRGB',-464,252,'熄灭的二极管与黑色遮光板');c=ramp.color_ramp
 c.elements[0].color=rgba('403D43'if mode==1 else'46424A');c.elements[0].position=.229
 c.elements[1].color=rgba('100F15');c.elements[1].position=.438
 c.elements.new(.324).color=rgba('37343A')
 t.links.new(d,ramp.inputs[0]);t.links.new(ramp.outputs[0],bs.inputs['Base Color'])
 bs.inputs['Roughness'].default_value=.636;bs.inputs['Metallic'].default_value=.173
 b=pg(t,'Bump',-20,4,'灯珠表面');b.inputs['Strength'].default_value=.188;b.inputs['Distance'].default_value=.0007
 t.links.new(ramp.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],bs.inputs['Normal'])
 led=getm('ledDot');t=led.node_tree
 spot=by(t,'小间距点阵')
 spot.inputs['Scale'].default_value=1./pitch
 lamp=by(t,'间隙')
 cr=lamp.color_ramp
 cr.elements[0].color=rgba('FF2118');cr.elements[0].position=.274
 cr.elements[1].color=rgba('830608'if mode>1 else'640808');cr.elements[1].position=.602
 cr.elements.new(.411).color=rgba('ED1414')
 bs=t.nodes.get('Principled BSDF')
 bs.inputs['Emission Strength'].default_value=1.842
 bs.inputs['Roughness'].default_value=.69
 bs.location=(620,261);t.nodes.get('Material Output').location=(1026,276)
 if mode>1:
  mask=pg(t,'Attribute',-393,-124,'灯珠驱动电流');mask.attribute_name='灯珠亮度'
  ag=mult(t,lamp.outputs[0],mask.outputs['Fac'],1.,139,166,'红色点阵')
  t.links.new(ag,bs.inputs['Emission Color']);t.links.new(ag,bs.inputs['Base Color'])
 return led
def screen(mode=2):
 # The model stores the photographed time. Sample each outlined character on a regular
 # sub-pixel grid, then retain each luminous cell as a real face with a brightness attribute.
 pitch={1:.01275,2:.01183,3:.01033,4:.01208}[mode]
 led=led_surfaces(mode,pitch)
 if mode==1:return
 digits=[]
 for o in list(bpy.data.objects):
  if not o.name.startswith('倒计时 · '):continue
  assert o.type=='MESH'and len(o.data.materials)==1 and o.data.materials[0]==led
  me=o.data
  assert not me.attributes.get('灯珠亮度')
  origin=o.matrix_world.translation.copy()
  c=list(o.dimensions)
  ax,az=(1.051,.915) if '291' in o.name else ((.929,1.)if '2026年' in o.name else(.99,1.034))
  lo=math.floor((origin.y-c[1]*ax*.5)/pitch)-1;hi=math.ceil((origin.y+c[1]*ax*.5)/pitch)+1
  lz=math.floor((origin.z-c[2]*az*.5)/pitch)-1;hz=math.ceil((origin.z+c[2]*az*.5)/pitch)+1
  verts=[v.co.copy() for v in me.vertices]
  bvh=BVHTree.FromPolygons(verts,[p.vertices[:]for p in me.polygons])
  face=[];vset=[];bright=[];fwd=Vector((1.,0.,0.))
  for j in range(lz,hz):
   z=(j+.5)*pitch-origin.z
   for i in range(lo,hi):
    y=(i+.5)*pitch-origin.y
    count=0
    for a in (-.383,-.111,.111,.383):
     for b in (-.383,-.111,.111,.383):
      if bvh.ray_cast(Vector((-.013,(y+pitch*a)/ax,(z+pitch*b)/az)),fwd,.053)[0] is not None:count+=1
    if count==0:continue
    k=len(vset);s=pitch*.5
    vset.extend([(-.002,y-s,z-s),(-.002,y-s,z+s),(-.002,y+s,z+s),(-.002,y+s,z-s)])
    face.append((k,k+1,k+2,k+3))
    bright.append((count/16)**(.639 if mode==2 else .731 if mode==3 else .535))
  assert len(face)>=60
  nm=me.name
  edit=bpy.data.meshes.new('灯珠 · '+o.name)
  edit.from_pydata(vset,[],face);edit.update()
  edit.materials.append(led)
  data=edit.attributes.new('灯珠亮度','FLOAT','FACE')
  data.data.foreach_set('value',bright)
  assert not edit.validate(verbose=True)
  o.data=edit
  if me.users==0:bpy.data.meshes.remove(me)
  edit.name=nm
  o['灯珠数']=len(face);o['采样间距（米）']=pitch
  o['显示方式']='逐点亮度保存在网格面的「灯珠亮度」属性中。'
  o.visible_shadow=False
  print('DIGITS',o.name,len(face),flush=True)
  digits.append(o.name)
 assert len(digits)==5
