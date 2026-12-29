# SPDX-License-Identifier: GPL-3.0-or-later
"""In-place, non-destructive refinements to campus surface finishes."""
import bpy,math
from mathutils import Vector
def rgba(col):
 s=[int(col[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in s)+(1.,)
def getm(end):
 return next(m for m in bpy.data.materials if m.name.endswith('  ·  '+end))
def geto(p):
 return next(o for o in bpy.data.objects if o.name.startswith(p))
def by(tree,label):return next(n for n in tree.nodes if n.label==label)
def pg(tree,t,x,y,label):
 n=tree.nodes.new('ShaderNode'+t);n.label=label;n.location=x,y;return n
def remap(tree,base,in1,in2,out1,out2,x,y,label):
 m=pg(tree,'MapRange',x,y,label);tree.links.new(base,m.inputs[0])
 for i,value in enumerate([in1,in2,out1,out2],1):m.inputs[i].default_value=value
 return m.outputs[0]
def mult(tree,orig,c,fac,x,y,label):
 n=pg(tree,'MixRGB',x,y,label);n.blend_type='MULTIPLY';n.inputs[0].default_value=fac;tree.links.new(orig,n.inputs[1]);tree.links.new(c,n.inputs[2])
 return n.outputs[0]
def noise(tree,base,scale,detail,rough,x,y,label):
 n=pg(tree,'TexNoise',x,y,label);tree.links.new(base,n.inputs[0])
 for k,v in [('Scale',scale),('Detail',detail),('Roughness',rough)]:n.inputs[k].default_value=v
 return n.outputs[0]
def scalevec(tree,base,xyz,x,y,label):
 n=pg(tree,'VectorMath',x,y,label);n.operation='MULTIPLY';n.inputs[1].default_value=xyz;tree.links.new(base,n.inputs[0]);return n.outputs[0]
def mark_track(kind):
 """Keep all circular joins tangent. Revise the laid paint to a thin coat on the rubber."""
 ob=geto('跑道 · 六条热熔分道线')
 assert '实景线宽' not in ob
 off=Vector((151.48,109.57,4.35))
 angle=math.radians(7.38);c=math.cos(angle);s=math.sin(angle)
 drawn=0
 width=.0388 if kind!=3 else .0415
 for v in ob.data.vertices:
  w=ob.matrix_world@v.co-off
  if abs(w.z-.051)>.0007:continue
  x=w.x*c+w.y*s;y=w.y*c-w.x*s
  a=x-max(-34.18,min(34.18,x));b=y-max(-4.226,min(4.226,y))
  r=math.hypot(a,b)
  j=round((r-11.179)/1.0984)
  if j<0 or j>5:continue
  mid=11.179+j*1.0984
  old=.082 if j in (0,5)else .054
  new=.0645 if j in (0,5)else width
  assert abs(abs(r-mid)-old*.5)<.0003, (x,y,j,mid,r)
  q=(r-mid)*(new/old-1)/r
  v.co.x+=q*(a*c-b*s);v.co.y+=q*(b*c+a*s);drawn+=1
 assert drawn>1600,drawn
 ob.data.update()
 ob.location.z-=.00415
 ob.visible_shadow=False
 ob['实景线宽']='约 4 厘米。沿直道与弯道连续铺设。'
 ob['涂层高度']='距胶面 0.85 毫米'
 mat=ob.data.materials[0].copy();mat.name='磨砂防滑漆  ·  热熔白线';ob.data.materials[0]=mat
 t=mat.node_tree;n=t.nodes
 geo=pg(t,'NewGeometry',-1430,121,'路面坐标')
 v=noise(t,geo.outputs[0],43.4,3.4,.693,-1190,319,'细砂')
 mask=remap(t,v,.27,.76,.68,1.099,-879,274,'涂层疏密')
 col=pg(t,'RGB',-828,582,'浅灰白');col.outputs[0].default_value=rgba('F1EFEA')
 rgb=mult(t,col.outputs[0],mask,.94,-558,458,'分道漆')
 bs=n.get('Principled BSDF')
 bs.inputs['Roughness'].default_value=.68
 t.links.new(rgb,bs.inputs['Base Color'])
 bump=pg(t,'Bump',-470,13,'细粒防滑');bump.inputs['Strength'].default_value=.277;bump.inputs['Distance'].default_value=.0009
 t.links.new(v,bump.inputs['Height']);t.links.new(bump.outputs[0],bs.inputs['Normal'])
 print('STRIPES',drawn,flush=True)
def improve_rubber(kind):
 m=getm('rubberBlue');t=m.node_tree
 ring=by(t,'钴蓝、橡胶黑与褪色蓝')
 line=by(t,'局部补胶和磨损边界')
 p=by(t,'东院轴线').outputs[0]
 n=t.nodes
 col=['182632','12242D','224456','32799E','4693BB','5AA5C9']
 for e,cc in zip(ring.color_ramp.elements,col):e.color=rgba(cc)
 if kind in [4,5,6]:
  for e,cc in zip(ring.color_ramp.elements,['14252F','11222F','214259','327CA4','3C8EB6','54A4CC']):e.color=rgba(cc)
 # Directional fine-grain wear, caused by use of the same running lanes.
 rate=by(t,'跑道使用痕迹');rate.inputs[1].default_value=.059 if kind==1 else .067
 old=by(t,'直道长度')
 line.inputs['Mortar Size'].default_value=.031
 line.inputs['Mortar Smooth'].default_value=.71
 line.inputs['Mortar'].default_value=(.604,.604,.604,1.)
 line.inputs['Brick Width'].default_value=1.028 if kind!=3 else .891
 line.inputs['Row Height'].default_value=.366133 if kind==1 else .5492
 line.offset=.079 if kind!=3 else .493
 if kind>1:
  shift=pg(t,'VectorMath',-1311,-911,'拼缝位移');shift.operation='ADD';shift.inputs[1].default_value=(.115,15.405,.0);t.links.new(p,shift.inputs[0]);t.links.new(shift.outputs[0],line.inputs[0])
 if kind in [4,5,6]:
  if kind==6:
   line.offset=.413;line.inputs['Brick Width'].default_value=.768;line.inputs['Row Height'].default_value=.36613
  else:
   line.offset=.104;line.inputs['Brick Width'].default_value=.823 if kind==4 else .642
  line.inputs['Mortar Size'].default_value=.045
  line.inputs['Mortar'].default_value=(.551,.551,.551,1.)
  # Replaced sections have irregular, abraded edges. Distort only these local borders.
  corners=pg(t,'TexNoise',-2387,-1286,'修补边缘')
  corners.inputs['Scale'].default_value=14.32;corners.inputs['Roughness'].default_value=.641
  t.links.new(p,corners.inputs[0])
  dis=scalevec(t,corners.outputs[1],(.251,.174,.219),-2111,-1219,'边角磨耗')
  sh=pg(t,'VectorMath',-1814,-1141,'面层接缝');sh.operation='ADD'
  t.links.new(shift.outputs[0],sh.inputs[0]);t.links.new(dis,sh.inputs[1]);t.links.new(sh.outputs[0],line.inputs[0])
 for k in [q for q in n if q.label=='磨损层次']:
  a=k.inputs[0]
  if abs(a.default_value-.071)<.001:a.default_value={1:.211,2:.158,3:.172,4:.124,5:.135,6:.137}[kind]
  elif abs(a.default_value-.194)<.001:a.default_value=.217
  elif abs(a.default_value-.272)<.001:a.default_value=.354 if kind==1 else .311
 for z in [q for q in n if q.label=='颗粒方向']:
  a=z.inputs[1].default_value
  if .68<a[0]<.7:a[0]=.61;a[1]=1.292
  if .1<a[0]<.12:a[0]=.285 if kind>=4 else .182;a[1]=3.864 if kind>=4 else 5.401
 for z in [q for q in n if q.label=='地面磨耗']:
  if z.inputs['Scale'].default_value>100:
   z.inputs['Scale'].default_value=105.
   granular=z.outputs[0]
 for k in n:
  if k.label=='新旧过渡':k.inputs[3].default_value=.071
 # Several narrow paint and repair strokes per lane. Irregular partial coverage.
 scat=scalevec(t,p,(.63,19.662,1.),-1663,-2159,'纵向刷痕')
 ns=noise(t,scat,1.47,3.846,.674,-1416,-2085,'断续刷痕')
 direct=remap(t,ns,.312,.708,-.042,.039,-1175,-2040,'深浅')
 near=by(t,'补涂色阶')
 sy=pg(t,'Math',-865,-1920,'刷痕与旧胶层');sy.operation='ADD'
 t.links.new(near.outputs[0],sy.inputs[0]);t.links.new(direct,sy.inputs[1]);t.links.new(sy.outputs[0],ring.inputs[0])
 if kind>=4:
  amp={4:.0245,5:.0198,6:.0221}[kind]
  direct.node.inputs[3].default_value=-amp;direct.node.inputs[4].default_value=amp
  # Brush bands across the lane, with softer transitions than the patch edges.
  low=scalevec(t,p,(6.31,1.754,1.),-1516,-2646,'横向补涂')
  var=noise(t,low,1.041,4.932,.605,-1268,-2634,'新旧胶面')
  uv=remap(t,var,.298,.717,-.017,.017,-902,-2442,'局部使用频率')
  comb=pg(t,'Math',-511,-2159,'擦痕');comb.operation='ADD'
  t.links.new(sy.outputs[0],comb.inputs[0]);t.links.new(uv,comb.inputs[1]);t.links.new(comb.outputs[0],ring.inputs[0])
 # Irregularity at two scales, kept in albedo so it remains visible from low camera positions.
 coverage=remap(t,granular,.324,.679,.474,1.387,183,811,'橡胶颗粒反差')
 mat=mult(t,ring.outputs[0],coverage,.762,404,867,'粗细颗粒')
 bs=n.get('Principled BSDF')
 bs.location=(960,388);n.get('Material Output').location=(1300,377);t.links.new(mat,bs.inputs['Base Color'])
 by(t,'细颗粒胶粒').inputs['Distance'].default_value=.0031
def improve_stone(end='stoneCourt',kind=1):
 m=getm(end);t=m.node_tree
 n=t.nodes;bs=n.get('Principled BSDF');bs.location=(1230,316);n.get('Material Output').location=(1590,304)
 if end=='stoneEntry':by(t,'砌筑方向').inputs['Angle'].default_value=math.pi*.5
 b=by(t,'实尺排砖及灰缝')
 b.inputs['Color1'].default_value=rgba('AEABA7');b.inputs['Color2'].default_value=rgba('C9C5BE')
 b.inputs['Mortar'].default_value=rgba('585550')
 b.inputs['Mortar Size'].default_value=.0032
 by(t,'分区褪色').inputs[0].default_value=.374
 grain=by(t,'石面颗粒')
 grain.inputs['Roughness'].default_value=.676;grain.inputs['Scale'].default_value=88.16
 by(t,'粗糙度').inputs['Distance'].default_value=.00182
 by(t,'粗糙度').inputs['Strength'].default_value=.46
 main=by(t,'石材明暗');main.inputs[0].default_value=.366
 cut=scalevec(t,by(t,'砌筑方向').outputs[0],(1.27,2.073,1.),-1035,-895,'铺面拉丝')
 grit=noise(t,cut,6.26,5.39,.71,-741,-960,'砂眼与云母')
 dist=remap(t,grit,.344,.62,.61,1.323,-438,-995,'颗粒风化')
 ag=mult(t,main.outputs[0],dist,.659 if kind!=3 else .891,623,545,'火烧面花岗石')
 grains=remap(t,grain.outputs[0],.324,.692,.559,1.284,98,-1051,'花岗岩碎粒')
 ag2=mult(t,ag,grains,.563,926,561,'细碎结晶')
 t.links.new(ag2,bs.inputs['Base Color'])
 rough=remap(t,grit,.26,.717,.459,.789,738,-43,'阴干')
 t.links.new(rough,bs.inputs['Roughness'])
def patch(kind):
 mark_track(kind);improve_rubber(kind);improve_stone(kind=kind)
