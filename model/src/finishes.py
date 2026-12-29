# SPDX-License-Identifier: GPL-3.0-or-later
# Fine material features, sized in metres. All texture nodes remain editable.
def tactile_layer(key,a,b,scale,grain=(1,1,1),strength=.46,rough=.41,
                  fraction=.21,depth=.00055,detail=2.36,dist=.19,cells=False,local=True):
 m=MAT[key];nodes=m.node_tree.nodes;link=m.node_tree.links.new
 shader=nodes.get('Principled BSDF')
 def node(k,x,y,title):
  n=nodes.new('ShaderNode'+k);n.location=(x,y);n.label=title;return n
 old=shader.inputs['Base Color'].links
 src=old[0].from_socket if old else None
 vector=node('TexCoord' if local else 'NewGeometry',-1390,-261,'模型空间' if local else '实尺坐标')
 mul=node('VectorMath',-1160,-240,'纹理方向');mul.operation='MULTIPLY'
 link(vector.outputs['Object' if local else 'Position'],mul.inputs[0])
 mul.inputs[1].default_value=grain
 tex=node('TexVoronoi' if cells else 'TexNoise',-937,-257,'细骨料' if cells else '细纹')
 tex.inputs['Scale'].default_value=scale
 if cells:
  tex.feature='F1';tex.distance='EUCLIDEAN'
 else:
  tex.inputs['Detail'].default_value=detail;tex.inputs['Distortion'].default_value=dist
  tex.inputs['Roughness'].default_value=.519
 link(mul.outputs[0],tex.inputs['Vector'])
 v=tex.outputs['Distance' if cells else 'Fac']
 r=node('ValToRGB',-701,-237,'色泽变化');link(v,r.inputs[0])
 ramp=r.color_ramp
 ramp.elements[0].position=.5-fraction;ramp.elements[1].position=.5+fraction
 ramp.elements[0].color=rgba(a);ramp.elements[1].color=rgba(b)
 if cells:
  e=ramp.elements.new(.286);e.color=rgba(a)
  e=ramp.elements.new(.408);e.color=rgba(PAL[key])
  e=ramp.elements.new(.538);e.color=rgba(PAL[key])
 mix=node('MixRGB',-235,352,'底色与细纹');mix.inputs[0].default_value=strength;mix.inputs[1].default_value=rgba(PAL[key])
 if src:link(src,mix.inputs[1])
 link(r.outputs[0],mix.inputs[2]);link(mix.outputs[0],shader.inputs['Base Color'])
 if depth:
  bump=node('Bump',-205,-333,'微表面');bump.inputs['Distance'].default_value=depth;bump.inputs['Strength'].default_value=.253
  link(v,bump.inputs['Height'])
  if shader.inputs['Normal'].links:link(shader.inputs['Normal'].links[0].from_socket,bump.inputs['Normal'])
  link(bump.outputs[0],shader.inputs['Normal'])
 if rough:
  rr=node('MapRange',-426,-170,'漫反射与抛光')
  rr.inputs[3].default_value=rough-.102;rr.inputs[4].default_value=rough+.098
  link(v,rr.inputs[0]);link(rr.outputs[0],shader.inputs['Roughness'])
for name,lo,hi,freq,direction_xyz,st,r in [
 ('honey','A97849','F1CD8D',24,(.158,2.73,1.15),.333,.42),
 ('wood','865339','D1A360',15,(1.443,.179,1.944),.51,.414),
 ('board','63331D','BA8554',22,(1.063,.116,3.966),.43,.334),
 ('wood2','643016','C5824E',17,(2.39,.19,2.147),.511,.36),
 ('darkwood','381F1B','855935',19,(1.972,2.849,.153),.399,.373),
 ('maple','996031','F1CE8E',19,(.196,2.17,1.876),.42,.302)]:
 tactile_layer(name,lo,hi,freq,direction_xyz,st,r,.184,.00069,2.67,.362)
tactile_layer('blackboard','12362C','517261',4.92,(4.716,.73,3.177),.241,.703,.16,.00025,3.46,.561)
tactile_layer('floor','505256','F6F4DA',112,strength=.51,rough=.338,fraction=.237,depth=.000146,cells=True,local=False)
tactile_layer('chip','383F44','EBE6D2',124,strength=.49,rough=.4,fraction=.263,depth=.000224,cells=True,local=False)
tactile_layer('granite','424142','F7ECD9',178,strength=.49,rough=.435,fraction=.24,depth=.000231,cells=True,local=False)
tactile_layer('marble','95998F','F2EEDD',8.37,(.42,1.068,2.315),.226,.304,.132,.000135,2.271,.724)
tactile_layer('silk','CEBFA0','F2DFC9',72,(1.1,2.847,.27),.317,.861,.153,.000271)
tactile_layer('porcelain','D1CFC9','FFF8EE',13,strength=.092,rough=.365,fraction=.19,depth=.000151)
for nm in ('glass','clear','gg'):
 nd=MAT[nm].node_tree.nodes
 mt=next(o for o in nd if o.type=='MATH'and o.operation=='MULTIPLY')
 ms=next(o for o in nd if o.type=='MIX_SHADER')
 # A thin pane is symmetric. Backfaces do not undergo total internal reflection.
 lk=MAT[nm].node_tree.links.new
 wt=nd.new('ShaderNodeLayerWeight');wt.location=(-832,-760);wt.inputs[0].default_value=.5
 k=nd.new('ShaderNodeMath');k.location=(-610,-713);k.operation='POWER';k.inputs[1].default_value=4.
 lk(wt.outputs['Facing'],k.inputs[0])
 a=nd.new('ShaderNodeMath');a.location=(-376,-723);a.operation='MULTIPLY_ADD';a.inputs[1].default_value=-.249;a.inputs[2].default_value=1.
 lk(k.outputs[0],a.inputs[0]);lk(a.outputs[0],mt.inputs[0]);lk(mt.outputs[0],ms.inputs[0])
 if nm=='glass':mt.inputs[1].default_value=.927
 for node in list(nd):
  if node.type=='FRESNEL' or (node.type=='MATH' and node.operation=='SUBTRACT'):nd.remove(node)
material('safewhite','疏散指示灯 · 白','DAFFE7',.39,emit=2.15)
material('emergency','疏散指示灯 · 绿','0A905A',.371,.099,emit=.253)
material('grout','瓷砖浅缝','B3B4AA',.78)
material('skirting','釉面护墙灰','D9D9CF',.361,noise=(17,'F2ECDC'),coat=.107)
material('bronzeCap','旧铜色门框','745742',.432,.434,noise=(74,'A68453'))
material('softsilver','铝合金细磨砂','BAC3C3',.372,.672,noise=(68,'D8DEDD'))
material('waterjar','玻璃花瓶','53BCAE',.22,.122,glass=.716)
