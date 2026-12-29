# SPDX-License-Identifier: GPL-3.0-or-later
def oath():
 # Reduce excess depth on the raised characters, maintaining full contact with the supporting wall.
 a=math.radians(7.38);c=math.cos(a);s=math.sin(a)
 n=Vector((c,s,0.));base=Vector((151.48+5.757*c+33.36*s,109.57+5.757*s-33.36*c,4.35))
 rows=[o for o in bpy.data.objects if o.name.startswith(('誓词 0','怀化三中高考冲刺','誓   词'))]
 assert len(rows)==10,[r.name for r in rows]
 for o in rows:
  M=o.matrix_world.copy();I=M.inverted()
  for v in o.data.vertices:
   w=M@v.co;f=(w-base).dot(n)
   assert -.169<f<.035,(f,o.name)
   v.co=I@(w-n*f*.333)
  o.data.update()
  o['金属字厚度']='约 7.5 厘米'
 print('RELIEF',len(rows),flush=True)
 # Keep the last two glyphs of each oath line unobscured by the foreground crown.
 for o in bpy.data.objects:
  if o.name.startswith(('文化墙 · 樟树','文化墙边 · 香樟')):
   rel=o.matrix_world.translation-Vector((151.48,109.57,4.35))
   x=rel.x*c+rel.y*s
   if x<10:
    print('TREE',o.name,tuple(round(v,2)for v in o.location),round(x,2),flush=True)
    o.scale.x*=.888;o.scale.y*=.888

def wall_tint():
 # Coat the count-down corner independently. The older red building has darker pointing in the close view.
 wall=geto('南翼转角 · 红砖梯间和连廊')
 mats=wall.data.materials
 mi=next(j for j,m in enumerate(mats)if m.name.endswith('  ·  redWest'))
 m=mats[mi].copy();m.name='南翼入口 · 深红面砖与旧灰缝  ·  redPanel'
 mats[mi]=m
 t=m.node_tree;n=t.nodes;bs=n.get('Principled BSDF')
 b=by(t,'实尺排砖及灰缝')
 b.inputs['Color1'].default_value=rgba('9C524D')
 b.inputs['Color2'].default_value=rgba('87413E')
 b.inputs['Mortar'].default_value=rgba('3A2D2D')
 b.inputs['Mortar Size'].default_value=.00407
 bs.location=(1004,359);n.get('Material Output').location=(1380,326)
 noise1=by(t,'釉面颗粒')
 q=remap(t,noise1.outputs[0],.309,.689,.645,1.165,-247,-1162,'烧结面粗细')
 worn=mult(t,by(t,'分区褪色').outputs[0],q,.167,374,900,'敲击痕迹')
 # Sparse worn chips on the lower courses.
 g=by(t,'世界坐标 · 米').outputs[0]
 cut=scalevec(t,g,(.96,.671,1.861),-1388,-827,'砖面擦迹')
 flicker=noise(t,cut,22.271,2.04,.51,-1159,-1028,'浅色缺口')
 m1=remap(t,flicker,.742,.828,.0,.561,-875,-1017,'缺口大小')
 h=by(t,'高程').outputs[2]
 m2=remap(t,h,5.4,7.418,1.,.055,-895,-1312,'墙裙范围')
 z=pg(t,'Math',-433,-769,'旧漆边缘');z.operation='MULTIPLY'
 t.links.new(m1,z.inputs[0]);t.links.new(m2,z.inputs[1])
 edge=pg(t,'MixRGB',681,842,'表层脱落');edge.inputs[2].default_value=rgba('DFD0BC')
 t.links.new(z.outputs[0],edge.inputs[0]);t.links.new(worn,edge.inputs[1]);t.links.new(edge.outputs[0],bs.inputs['Base Color'])
 print('TINT',wall.name,m.name,flush=True)

def red_details(mode):
 # The pitch of physical LEDs stays identical for all apertures.
 patch(6)
 improve_stone('stoneEntry',6)
 motto_glyphs()
 cam=next((o for o in bpy.data.objects if o.name.startswith('08 · 01  蓝跑道')),None)
 if cam:cam.data.shift_x=-.0296*.616;cam.data.shift_y=-.0042*.616
 screen(mode)
 oath()
 wall_tint()
 bpy.context.view_layer.update()
