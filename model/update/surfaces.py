# SPDX-License-Identifier: GPL-3.0-or-later
"""Metre-based finishes. Surface detail is procedural and follows world dimensions."""
def mk(nt,typ,x,y,label):
 val=nt.nodes.new('ShaderNode'+typ);val.location=x,y;val.label=label;return val
def surface(key,title,a,b,mortar,width,height,gap,angle=0,worn=0,grout=.003,offset=.5,smooth=.66,stone=False):
 mo=material(key,title,a,smooth);nt=mo.node_tree;connect=nt.links.new;bs=nt.nodes.get('Principled BSDF')
 bs.location=(620,120);nt.nodes.get('Material Output').location=(980,120)
 pos=mk(nt,'NewGeometry',-1440,360,'世界坐标 · 米')
 # On orthogonal facades X' + Y' advances one metre in either direction.
 # The same vertical coordinate continues across separate storeys.
 vec=mk(nt,'VectorRotate',-1220,350,'砌筑方向');vec.rotation_type='Z_AXIS'
 vec.inputs['Angle'].default_value=radians(-angle);connect(pos.outputs['Position'],vec.inputs[0])
 if not stone:
  split=mk(nt,'SeparateXYZ',-1000,312,'高程');connect(vec.outputs[0],split.inputs[0])
  u=mk(nt,'Math',-790,450,'转角展开');u.operation='ADD';connect(split.outputs[0],u.inputs[0]);connect(split.outputs[1],u.inputs[1])
  join=mk(nt,'CombineXYZ',-590,310,'水平与垂直');connect(u.outputs[0],join.inputs[0]);connect(split.outputs[2],join.inputs[1])
  pt=join.outputs[0]
 else:pt=vec.outputs[0]
 brick=mk(nt,'TexBrick',-369,389,'实尺排砖及灰缝')
 brick.offset=offset;brick.offset_frequency=2
 for f,v in [('Color1',rgba(a)),('Color2',rgba(b)),('Mortar',rgba(mortar)),('Scale',1.),('Mortar Size',gap/2),('Mortar Smooth',.48),('Bias',.0),('Brick Width',width),('Row Height',height)]:brick.inputs[f].default_value=v
 connect(pt,brick.inputs['Vector'])
 noise=mk(nt,'TexNoise',-376,-190,'釉面颗粒' if not stone else '石面颗粒')
 connect(pos.outputs['Position'],noise.inputs['Vector'])
 noise.inputs['Scale'].default_value=109.
 grain=mk(nt,'Bump',-110,-272,'粗糙度');grain.inputs['Strength'].default_value=.28;grain.inputs['Distance'].default_value=.00062
 connect(noise.outputs['Fac'],grain.inputs['Height'])
 bump=mk(nt,'Bump',331,-48,'砖缝');bump.invert=True;bump.inputs['Strength'].default_value=.57;bump.inputs['Distance'].default_value=grout
 connect(brick.outputs['Fac'],bump.inputs['Height']);connect(grain.outputs[0],bump.inputs['Normal']);connect(bump.outputs[0],bs.inputs['Normal'])
 out=brick.outputs[0]
 if worn:
  sv=mk(nt,'VectorMath',-926,-370,'竖向水痕');sv.operation='MULTIPLY';sv.inputs[1].default_value=(1.9,1.9,.23)if not stone else (.72,.72,.72)
  connect(pos.outputs['Position'],sv.inputs[0]);no=mk(nt,'TexNoise',-657,-380,'雨水与浮灰');connect(sv.outputs[0],no.inputs[0]);no.inputs['Scale'].default_value=1.57;no.inputs['Detail'].default_value=5.55
  rem=mk(nt,'ValToRGB',-268,731,'风化色差');connect(no.outputs[0],rem.inputs[0]);r=rem.color_ramp
  r.elements[0].position=.296;r.elements[0].color=rgba('5F5A56');r.elements[1].position=.566;r.elements[1].color=rgba('FFFFFF')
  mix=mk(nt,'MixRGB',95,460,'分区褪色');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=worn
  connect(out,mix.inputs[1]);connect(rem.outputs[0],mix.inputs[2]);out=mix.outputs[0]
 if stone:
  fine=mk(nt,'ValToRGB',-49,-638,'石英砂与云母细粒');connect(noise.outputs['Fac'],fine.inputs[0]);rs=fine.color_ramp
  rs.elements[0].position=.372;rs.elements[0].color=rgba('79746C')
  rs.elements[1].position=.619;rs.elements[1].color=rgba('FFFFFF')
  tex=mk(nt,'MixRGB',321,513,'石材明暗');tex.blend_type='MULTIPLY';tex.inputs[0].default_value=.263
  connect(out,tex.inputs[1]);connect(fine.outputs[0],tex.inputs[2]);out=tex.outputs[0]
 connect(out,bs.inputs['Base Color'])
 return mo
for k,t,an in [('redWest','西楼',0.),('redSouth','南楼',7.43),('redStudy','定慧',SANG),('redHall','知味堂',SANG)]:
 surface(k,t+' · 烧结红面砖','AC6863'if k!='redHall' else 'B77572','995957' if k!='redHall'else'9C605D','533B3A',.231,.079,.0065,an,.245,.0029,smooth=.616)
surface('redBase','深红勒脚 · 粗面花砖','8B3B2A','743225','692F25',.31,.14,.009,SANG,.21,.006)
surface('stoneCourt','东院 · 灰色长条石','B0ADA9','C4C1BD','726F6D',.636,.32,.007,SANG,.585,.0035,smooth=.62,stone=True)
surface('stoneEntry','校道 · 米灰石','B4B1AB','CCC9BF','746F6B',.64,.318,.0074,0,.451,.004,stone=True)
surface('creamBrick','书屋 · 微黄瓷砖','E5DBCA','DED7C3','908978',.469,.24,.005,0,.34,.0019,smooth=.45,offset=0)
surface('whiteTile','外廊 · 白瓷方砖','ECECE6','E5E5E1','9C9C97',.29,.29,.0046,0,.291,.0024,smooth=.38,offset=0)
surface('whiteBig','科教楼 · 瓷板','E6E6DE','E2E2DE','B3B0AA',.873,.768,.0092,0,.195,.0021,smooth=.49,offset=0)
simple("""
sash 灰黑铝框 24272F .29 .48
silverTrim 银色窗框 BCBFBA .32 .44
oldWhite 旧白漆 E6E3DB .52
claret 暗红砖檐 733E38 .7
roseP 墙砖配色 A46460 .66
ashWall 廊内浅灰 D8D9D7 .6
inkStone 牌匾墨字 151827 .38 .15
cutRed 篆刻章红 A8172F .36 .23
satinSeal 牌匾石白 EEEBE9 .48 .21
glassFrame 镀膜窗骨架 1E222F .31 .4
nightDoor 入口深灰内衬 15191D .78
netYellow 羽球杆漆 DFA132 .39 .25
netPurple 排球网架 36368A .47 .29
fernMetal 球架绿漆 6A9C77 .46 .18
fernLight 球架浅绿 8FBD94 .42 .23
fernDark 球架阴面 426D4E .55 .26
basketRim 篮圈橘红 C34635 .39 .48
vanilla 篮网米白 E9DDC8 .52
ropePink 篮网红绳 C2445E .55
powderRed 标语底板 A82025 .52 .13
boardGold 标语铜字 C4A562 .37 .47
boardTrim 标语金属压条 C09A5B .29 .57
periwinkle 教室墙裙 7096B7 .51
bookBlack 书屋门楣 242426 .46 .17
bootBlue 蓝色卷闸 104B94 .46 .19
treeRing 深灰树池压顶 363B3B .28 .32
treeLawn 树池盖板 75AA99 .59
brassBell 黄铜配件 B78C4C .32 .56
dust 阳极铝浅色 D6D7D2 .28 .47
tileStone 磨石踏步 CBBCA7 .34 .11
polyDrain 雨水管 865551 .7
steelGrey 卷闸门 525B5C .44 .35
acFins 空调散热片 565452 .58 .36
bbService 宣传栏绿 508579 .56
bird 校园墙绘 ECECE3 .65
darkGreen 深绿告示框 365644 .65
blackScreen 关闭的户外大屏 35363B .75 .13
solarBlue 多晶硅片 21406C .36 .38
redLacquer 朱漆 9C3231 .51 .13
""")
material('castGold','浮雕金字','EAAF37',.31,.59,emit=.126,coat=.22)
material('leafGold','知味堂立字','E7AB45',.337,.54,emit=.124,coat=.24)
material('ledFace','点阵显示面','1A181D',.574,.14,bump=(326,.0009,.6))
material('ledDot','红色发光点阵','EE3835',.36,.08,emit=1.88)
material('ledWarm','书屋灯光','FFDA9B',.5,emit=1.648)
material('shelfLight','灯带暖光','FFEFCE',.42,emit=3.0)
material('pearl','磨砂轻顶','D6D5CE',.5,.16,noise=(5,'B5B5A6'),bump=(36,.005,.24))
material('aged','旧墙面','D2CCB8',.69,noise=(1.25,'E2DCC8'),bump=(53,.002,.28))
material('footRed','校路 · 红地坪','923A32',.83,noise=(1.94,'BF6D5C'),bump=(112,.0037,.528))
material('footGrey','校路 · 深灰磨耗','484A4A',.845,noise=(2.35,'696966'),bump=(119,.004,.51))
material('serviceRed','篮球场外圈','BB6464',.704,noise=(2.31,'C67C76'),bump=(151,.0015,.3))
material('serviceGreen','篮球场地胶','598378',.66,noise=(1.18,'70988B'),bump=(168,.003,.32))
material('serviceOrange','三秒区地胶','E79F43',.67,noise=(2.73,'E6B25F'),bump=(147,.003,.315))
material('lineGym','场线 · 粉白','EFEDE2',.69,noise=(27,'DFDACB'),bump=(129,.002,.34))
material('netGlass','透明篮板','658587',.106,.298,glass=.869,coat=.12)
material('shopGlass','书屋玻璃','807B6B',.129,.439,glass=.859,coat=.19)
material('lightSmoke','走廊浅灰玻璃','6E8998',.17,.36,glass=.382,coat=.19)
material('maroonShade','暗面红砖','7A4F49',.755,noise=(1.38,'8C534D'))
material('blackSoil','盆土','4D4438',.842,noise=(12,'706458'))
for key,base,tint,rough,metal in [('mirror0','233044','263544',.22,.47),('mirror1','34445B','414D5F',.195,.522),('mirror2','475D7B','526787',.19,.55),('mirror3','6684AA','557397',.182,.492),('mirror4','86A4BC','83A1BD',.162,.47),('mirror5','202733','19212E',.25,.31),('closedPane','617075','70777B',.312,.241),('blueLab','162E5A','1B376A',.267,.315),('blueRoom','2E568C','385C8E',.241,.391),('curtainW','DAD9C9','C9C8BE',.618,.015)]:
 material(key,'窗玻璃 '+key,base,rough,metal,noise=(.753,tint),coat=.19 if 'curtain'not in key else .0)
def track_material():
 m=material('rubberBlue','五道蓝跑道 · 斑驳跑面','419CCC',.716)
 n=m.node_tree;link=n.links.new;bs=n.nodes.get('Principled BSDF');bs.location=(620,300);n.nodes.get('Material Output').location=(976,300)
 geo=mk(n,'NewGeometry',-1550,270,'位置')
 rotate=mk(n,'VectorRotate',-1323,295,'东院轴线');rotate.rotation_type='Z_AXIS'
 rotate.inputs['Angle'].default_value=-radians(SANG)
 centre=mk(n,'VectorMath',-1596,1147,'场地原点');centre.operation='SUBTRACT';centre.inputs[1].default_value=(SAX,SAY,SZ)
 link(geo.outputs[0],centre.inputs[0]);link(centre.outputs[0],rotate.inputs[0])
 def scale(amt,y):
  v=mk(n,'VectorMath',-1132,y,'颗粒方向');v.operation='MULTIPLY';v.inputs[1].default_value=amt
  link(rotate.outputs[0],v.inputs[0]);return v.outputs[0]
 def noise(v,s,y,d,r):
  t=mk(n,'TexNoise',-868,y,'地面磨耗');t.inputs['Scale'].default_value=s;t.inputs['Detail'].default_value=d;t.inputs['Roughness'].default_value=r;link(v,t.inputs[0]);return t.outputs[0]
 a=noise(scale((.693,1.27,1.),610),1.681,640,5.283,.618)
 b=noise(scale((.109,3.946,1.),141),1.317,88,3.468,.604)
 c=noise(geo.outputs[0],142.,-306,1.807,.726)
 def mix(v,v2,amt,x,y):
  z=mk(n,'MixRGB',x,y,'磨损层次');z.inputs[0].default_value=amt;link(v,z.inputs[1]);link(v2,z.inputs[2]);return z.outputs[0]
 # Build lane-local wear from the distance to the centreline of the four bends.
 def op(name,a,b,x,y,title):
  z=mk(n,'Math',x,y,title);z.operation=name
  link(a,z.inputs[0])
  if isinstance(b,(float,int)):z.inputs[1].default_value=b
  else:link(b,z.inputs[1])
  return z.outputs[0]
 def vect(name,a,b,x,y,title):
  z=mk(n,'VectorMath',x,y,title);z.operation=name;link(a,z.inputs[0])
  if b is not None:z.inputs[1].default_value=b
  return z.outputs[1 if name=='LENGTH'else 0]
 v=vect('ABSOLUTE',rotate.outputs[0],None,-1333,1627,'两侧对称')
 v=vect('SUBTRACT',v,(34.18,4.226,6.),-1105,1630,'两条直道')
 v=vect('MAXIMUM',v,(.0,.0,.0),-925,1629,'直道与弯道过渡')
 v=vect('LENGTH',v,None,-747,1629,'径向距离')
 lane=op('SUBTRACT',v,11.179,-569,1634,'内侧道牙')
 a1=op('MULTIPLY',lane,pi/1.0984,-389,1634,'步幅分布')
 ss=op('SINE',a1,0.,-212,1634,'五道中心')
 lm=op('ABSOLUTE',ss,0.,-18,1634,'通行频度')
 # Longitudinal worn strips, short cross-pieces and the softened seams of replaced patches.
 patch=mk(n,'TexBrick',-1032,-946,'局部补胶和磨损边界');link(rotate.outputs[0],patch.inputs[0])
 for k,v in [('Color1',(.19,.19,.19,1)),('Color2',(.75,.75,.75,1)),('Mortar',(.56,.56,.56,1)),('Mortar Size',.039),('Mortar Smooth',.96),('Scale',1.),('Brick Width',1.319),('Row Height',.544)]:patch.inputs[k].default_value=v
 patch.offset=.273
 long_noise=noise(scale((.602,.108,1.),-562),1.684,-1195,4.91,.614)
 ab=mix(a,b,.272,-672,623)
 worn=mix(ab,long_noise,.176,-534,-401)
 fac=mix(worn,c,.194,-442,448)
 fac=mix(fac,patch.outputs[0],.071,-422,-147)
 edge=op('SUBTRACT',lm,.568,149,1556,'浅边、深心')
 dark=op('MULTIPLY',edge,.079,322,1551,'跑道使用痕迹')
 fac=op('SUBTRACT',fac,dark,-244,857,'磨耗叠加')
 # Less-worn sections of rubber at either end, continuous into a mottled layer.
 axis=mk(n,'SeparateXYZ',-1341,-1598,'直道长度');link(rotate.outputs[0],axis.inputs[0])
 pat=op('ADD',axis.outputs[0],7.080,-1112,-1615,'旧面分区')
 pat=op('ABSOLUTE',pat,0.,-910,-1594,'两端')
 pat=op('SUBTRACT',pat,16.915,-704,-1593,'拼接口')
 pat=op('MULTIPLY',pat,.677,-519,-1588,'补涂范围')
 pat=op('ABSOLUTE',pat,0.,-299,-1583,'局部补涂')
 mask=mk(n,'MapRange',-97,-1626,'新旧过渡');mask.interpolation_type='SMOOTHERSTEP'
 mask.inputs[1].default_value=.1;mask.inputs[2].default_value=1.417
 mask.inputs[3].default_value=.062;mask.inputs[4].default_value=.002
 link(pat,mask.inputs[0])
 fac=op('ADD',fac,mask.outputs[0],-121,746,'补涂色阶')
 ramp=mk(n,'ValToRGB',-199,415,'钴蓝、橡胶黑与褪色蓝');link(fac,ramp.inputs[0])
 r=ramp.color_ramp;r.interpolation='EASE'
 r.elements[0].position=.311;r.elements[0].color=rgba('15232D')
 r.elements[1].position=.668;r.elements[1].color=rgba('50A4CF')
 for v,k in [(.436,'142735'),(.467,'1E4156'),(.509,'2D79A4'),(.543,'3D90BC')]:r.elements.new(v).color=rgba(k)
 link(ramp.outputs[0],bs.inputs['Base Color'])
 bump=mk(n,'Bump',259,-183,'细颗粒胶粒');link(c,bump.inputs['Height']);bump.inputs['Distance'].default_value=.0034;bump.inputs['Strength'].default_value=.48
 link(bump.outputs[0],bs.inputs['Normal'])
 rm=mk(n,'MapRange',161,148,'使用痕迹');rm.inputs[1].default_value=.34;rm.inputs[2].default_value=.65;rm.inputs[3].default_value=.551;rm.inputs[4].default_value=.742
 link(fac,rm.inputs[0]);link(rm.outputs[0],bs.inputs['Roughness'])
track_material()
