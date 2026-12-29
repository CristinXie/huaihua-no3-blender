# SPDX-License-Identifier: GPL-3.0-or-later
"""Build worn, brushed lime that follows the same camphor fissures on either side of the paint band."""
import bpy
D=bpy.data
def color(s):
 c=[int(s[j:j+2],16)/255. for j in [0,2,4]]
 return tuple(v/12.92 if v<.04045 else ((v+.055)/1.055)**2.4 for v in c)+(1.,)
def find(k):return next(m for m in D.materials if m.name.endswith('  ·  '+k))
def hue(mat,a,b):
 ramp=next(t for t in mat.node_tree.nodes if t.label=='木栓层').color_ramp
 ramp.elements[0].color=color(a);ramp.elements[1].color=color(b)
def trunk(material,height,dark,light):
 t=material.node_tree;line=t.links.new
 def named(n):return next(q for q in t.nodes if q.label==n)
 def add(key,name,x,y):
  a=t.nodes.new('ShaderNode'+key);a.location=(x,y);a.label=name;return a
 def math_node(name,x,y,op,v,b):
  a=add('Math',name,x,y);a.operation=op;line(v,a.inputs[0])
  if isinstance(b,(float,int)):a.inputs[1].default_value=b
  else:line(b,a.inputs[1])
  return a.outputs[0]
 def mapped(name,x,y,p,start,finish,a,b):
  q=add('MapRange',name,x,y);line(p,q.inputs[0])
  for i,v in enumerate((start,finish,a,b),1):q.inputs[i].default_value=v
  return q.outputs[0]
 bs=t.nodes.get('Principled BSDF');bs.location=(1100,319)
 t.nodes.get('Material Output').location=(1450,320)
 loc=named('树皮与涂层').outputs[0]
 sep=add('SeparateXYZ','离地高度',-825,-282);line(loc,sep.inputs[0])
 grit=add('TexNoise','石灰粉的破边',-824,-584)
 for key,v in [('Scale',71.317),('Detail',3.9),('Roughness',.657)]:grit.inputs[key].default_value=v
 line(loc,grit.inputs[0])
 a=math_node('木纹造成的偏移',-518,-368,'MULTIPLY',named('裂隙').outputs[0],.126)
 b=math_node('刷痕偏移',-526,-690,'MULTIPLY',grit.outputs[0],.086)
 z=math_node('涂刷高度',-293,-369,'ADD',sep.outputs[2],a)
 zz=math_node('起伏边沿',-78,-369,'ADD',z,b)
 weight=mapped('涂白顶边',151,-389,zz,height+.088,height+.124,1.,0.)
 damage=mapped('裂隙透出',-306,-711,named('裂隙').outputs[0],.268,.439,.202,1.)
 coat=math_node('未脱落的涂层',451,-424,'MULTIPLY',weight,damage)
 bark=add('ValToRGB','涂层下的粗糙树皮',41,674)
 bark.color_ramp.elements[0].position=.381;bark.color_ramp.elements[1].position=.639
 bark.color_ramp.elements[0].color=color(dark);bark.color_ramp.elements[1].color=color(light)
 line(named('垂向生长').outputs[0],bark.inputs[0])
 mix=add('MixRGB','白灰涂层与老树皮',779,355)
 line(coat,mix.inputs[0]);line(bark.outputs[0],mix.inputs[1]);line(named('木栓层').outputs[0],mix.inputs[2])
 line(mix.outputs[0],bs.inputs['Base Color'])
 micro=add('Bump','细鳞',789,-29);micro.inputs['Strength'].default_value=.445;micro.inputs['Distance'].default_value=.00543
 line(grit.outputs[0],micro.inputs['Height']);line(named('纵沟').outputs[0],micro.inputs['Normal']);line(micro.outputs[0],bs.inputs['Normal'])
 material['涂刷线高度']=height
def repaint():
 old=find('limeOld')
 ob=next(o for o in D.objects if o.name.startswith('近景香樟 · 石灰涂白'))
 i=next(i for i,m in enumerate(ob.data.materials) if m==old)
 fg=old.copy();fg.name='路边香樟 · 石灰与斑痕  ·  trunkLime'
 ob.data.materials[i]=fg
 hue(find('cracked'),'1C1611','685847')
 trunk(fg,1.272,'1C1611','685847')
 trunk(old,1.769,'1B1816','564637')
 print('BARK',fg.users,old.users,flush=True)
