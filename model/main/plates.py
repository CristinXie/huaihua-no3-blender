# SPDX-License-Identifier: GPL-3.0-or-later
# Scale-exhibit index strips, not part of the school.
def paint(key,cn,code,rough=.5,metal=.0,emission=.0):
 color=(*rgb(code),1.)
 mat=bpy.data.materials.new(cn+'  ·  '+key)
 mat.use_nodes=True;mat.diffuse_color=color;mat.roughness=rough;mat.metallic=metal
 p=mat.node_tree.nodes.get('Principled BSDF')
 for k,value in [('Base Color',color),('Metallic',metal),('Emission Color',color),('Emission Strength',emission),('Roughness',rough)]:p.inputs[k].default_value=value
 MAT[key]=mat
for data in [('xP','拆解模型纸面','E6E4DC',.86),('xS','立面索引 · 石墨','193747',.59),('xL','索引线 · 古金','D1AC6B',.45,.48),('xC','牌面字 · 釉白','FFFCF2',.43,.0,.303),('xG','索引 · 重点层','176C67',.62),('xT','索引 · 顶层','814A38',.61),('xD','石墨基座','354C57',.56),('xM','层面切片','A0B1B8',.69)]:
 paint(*data)
zone(LIGHT)
with part('主楼 · 模型承影面')as q:quad(0,0,-.498,693,696,'xP')
q.o.hide_select=True
def direct(name,position,aim,watts,deg):
 d=bpy.data.lights.new(name,'SUN');d.energy=watts;d.angle=radians(deg);d.color=rgb('FFF1D9')
 ob=link(unlinked(d,name))
 ob.location=position;ob.rotation_euler=(Vector(aim)-Vector(position)).to_track_quat('-Z','Y').to_euler()
direct('分层 · 暖阳',(-45.,-69.,146.),(7.,3.,0.),3.222,8.37)
# Very large emitters preserve modelling shadows below an exploded slab.
for j,sign in enumerate((-1,1)):
 w=bpy.data.lights.new('分层 · 立面反射','AREA');w.energy=28000;w.shape='DISK';w.size=88.
 w.color=rgb('ECF7FF' if j==0 else 'FFF8EA')
 o=link(unlinked(w,'分层 · 柔光 '+str(j+1)))
 o.location=(57.*sign,-49.,92.);o.rotation_euler=(Vector((0,0,31))-o.location).to_track_quat('-Z','Y').to_euler()
zone(LAYERS+'/标牌   |   分层图例')
names=['入口与架空廊','教室与端厅','三层教室','四层教室','五层教室','六层教室','顶廊与屋面']
for f,n in enumerate(names,1):
 x=-68.367;y=6.07;z=fz(f)-PZ+.717
 key='xG' if f==2 else 'xT'if f==7 else 'xS'
 with part('L%d · 楼层索引'%f)as plaque:
  with frame(x,y,z,-15.1):
   box(0,0,-1.91,19.441,.347,3.821,key)
   box(-9.431,-.197,-1.612,.074,.071,3.224,'xL')
   box(-3.861,-.198,-1.326,.039,.069,2.647,'xL')
   txt('%d F'%f,-6.621,-.215,.052,3.491,1.914,'xC','bold',.074,res=3)
   txt(n,2.751,-.215,.061,len(n)*2.067,1.746,'xC','bold',.058,res=3)
   rod((9.635,0,0),(11.819,0,0),.055,'xL',10)
   orb(11.819,0,0,.177,.177,.177,'xL')
 bind(plaque.o,f,'铭牌',tuple(plaque.o.location))
# An independent cut edge under each floor, including an infill at the west return.
zone(LAYERS+'/基座   |   仅分层展示')
for f in range(1,8):
 with part('L%d · 楼板切边'%f,.021,segments=2)as cut:
  z=fz(f)-.331
  for x,y,w,d in [(AX,151.351,111.254,.163),(AX,163.13,111.478,.153)]:
   box(x,y,z,w,d,.148,'xM')
   box(x,y-.004,z+.023,w-.058,d+.011,.019,'xD')
  box(-86.964,145.084,z,8.203,.171,.145,'xM')
  if f<=6:
   box(7.917,134.154,z,.139,34.28,.154,'xM')
   box(14.475,116.961,z,13.097,.161,.151,'xM')
   box(21.094,134.187,z,.159,34.331,.149,'xM')
 o=bind(cut.o,f,'切边',tuple(cut.o.location-Vector((AX,AY,PZ))))
 for ch in o.animation_data.drivers:
  if ch.data_path not in ['hide_render','hide_viewport']:continue
  v=ch.driver.variables.new();v.name='g';v.type='SINGLE_PROP'
  t=v.targets[0];t.id_type='OBJECT';t.id=state;t.data_path='["gap"]'
  ch.driver.expression+=' or (g<0.01 and abs(a-b)>0.5)'
