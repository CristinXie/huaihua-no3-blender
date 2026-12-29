# SPDX-License-Identifier: GPL-3.0-or-later
# Daylight only at the two front doors during an outdoor tour.
# The close interior camera uses the dining period lighting.
def lamps():
 ctrl=D.objects['前厅 · 条形顶灯与回风篦']
 ctrl['灯光模式']=0
 ctrl['照明提示']='0 随机位自动切换，1 日间关闭，2 开启。第 16 帧的室内视角与 59 至 65 帧的晚间机位自动开灯。'
 ctrl.id_properties_ui('灯光模式').update(min=0,max=2,soft_min=0,soft_max=2,description=ctrl['照明提示'])
 def configure(block,path,amount):
  fc=block.driver_add(path)
  dr=fc.driver;dr.type='SCRIPTED'
  v=dr.variables.new();v.name='mode';v.type='SINGLE_PROP';v.targets[0].id=ctrl;v.targets[0].data_path='["灯光模式"]'
  dr.expression=f'{amount:.4f} if (mode==2 or (mode==0 and (frame==16 or (frame>=59 and frame<=65)))) else 0.0'
  assert dr.is_simple_expression
 for o in created:
  if o.type=='LIGHT':
   configure(o.data,'energy',float(o.data.energy)*.864)
 for name in ['Flamp','Fmenu']:
  m=MAT[name].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
  configure(m,'default_value',float(m.default_value)*.91)
 C.scene.frame_set(C.scene.frame_current)
 C.view_layer.update()
 for o in created:
  if o.type=='LIGHT':assert abs(o.data.energy)<.0001,(o.name,o.data.energy)
 note('switch ready',ctrl.name)
def glazing():
 a=D.materials.new('知味前厅 · 外侧隔热玻璃  ·  ft_pane')
 a.use_nodes=True;a.diffuse_color=rgb0('304958')
 nt=a.node_tree;links=nt.links.new
 bs=nt.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=rgb0('14242C')
 bs.inputs['Roughness'].default_value=.18;bs.inputs['Metallic'].default_value=.35
 bs.inputs['IOR'].default_value=1.49
 tr=nt.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.71,.807,.823,1)
 tr.location=(31,442)
 mx=nt.nodes.new('ShaderNodeMixShader');mx.location=(388,227);mx.inputs[0].default_value=.64
 links(bs.outputs['BSDF'],mx.inputs[1]);links(tr.outputs[0],mx.inputs[2])
 out=nt.nodes['Material Output'];out.location=(672,226);links(mx.outputs[0],out.inputs[0])
 for ob in exterior.objects:
  if '通道与开启' in ob.name or '器皿回收口' in ob.name:
   for slot in ob.material_slots:
    if slot.material==MAT['shopGlass']:slot.material=a
glazing()
lamps()


if trial:
 for o in created:
  if o.type=='LIGHT':
   v=o.data.animation_data.drivers[0];v.mute=True;o.data.energy=115.
 for name,n in [('Flamp',5.92),('Fmenu',.569)]:
  nt=MAT[name].node_tree
  nt.animation_data.drivers[0].mute=True
  nt.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=n
