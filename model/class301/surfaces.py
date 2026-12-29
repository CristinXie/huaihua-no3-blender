# SPDX-License-Identifier: GPL-3.0-or-later
"""The photograph shows a darker, speckled terrazzo floor, champagne-metal
board framing and stitched dark tracksuits with sky-blue sleeve tape."""
material('clTile','青灰水磨石','484B4A',.48,noise=(135.,'B4B6B2'),bump=(197.,.00037,.24),coat=.056)
material('clJoint','石材深色勾缝','34393B',.91)
material('clMetal','香槟金氧化铝','BB955B',.3,.61,noise=(115.,'E3C586'))
material('clShine','亮铜窄边','DEBB7F',.213,.8)
material('clEvergreen','磁性绿板','153B35',.872,noise=(4.4,'466359'),bump=(211.,.00024,.128))
material('clTrace','旧板擦痕','4A665F',.93,noise=(52.,'2D4943'))
material('clPowder','粉笔粉末','BFCAC1',.795,noise=(80.,'F3EAD9'))
material('clRubber','软木告示板','BD9972',.777,noise=(245.,'DDC69C'))
material('clSalmon','粉色纸','DD8B91',.81,noise=(53.,'F0B1AE'))
material('clPale','便笺黄','EAC87D',.77)
material('clPoster','海报浅蓝','A5D7D4',.62)
material('clCord','灯芯咖色','673628',.42,noise=(17.,'945341'),bump=(137.,.00028,.2))
material('clDesk','课桌钴蓝','155DDA',.336,.027,noise=(41.,'2476EA'),coat=.223,spec=.28)
material('clEdge','桌椅卡扣','1049AA',.416,.091,coat=.161)
material('clInk','水笔墨','214871',.598)
material('clCase','天蓝笔盒','6BAFCE',.487,.07,noise=(118.,'A6D0DD'),bump=(268.,.00031,.151))
material('clGlass','表盘黑漆','1D272E',.279,.15,coat=.273)
material('clNavy','藏蓝运动外套','101932',.71,noise=(124.,'202D4D'),bump=(215.,.00065,.271))
material('clSky','天青织带','118DCA',.705,noise=(102.,'4BB6DF'),bump=(230.,.00054,.245))
material('clZipper','拉链嵌条','232F41',.51,.21)
material('clWhite','运动衫白边','C4CCD0',.716,noise=(95.,'EFEFEB'),bump=(207.,.00036,.147))
material('clFold','棉麻窗布','CBC2AC',.81,noise=(69.,'E2DDD0'),bump=(141.,.00093,.228))
material('clStitch','棉线包边','AA9E8A',.717,noise=(86.,'C5BEA9'))
material('clUphol','作业本衬页','E5DCBD',.79,noise=(87.,'F0E9DD'))
material('clGouache','丙烯橙红','D7663B',.617)
material('clBook','书脊浅青','446D72',.619)
material('clRuler','笔盒饰条','AEBEC8',.318,.373)
# Irregular exposed stone flakes are at real-world millimetre sizes.
def speckle():
 nt=MAT['clTile'].node_tree;nodes=nt.nodes;connect=nt.links.new
 g=next(n for n in nodes if n.type=='NEW_GEOMETRY')
 bs=nodes.get('Principled BSDF')
 def nd(typ,name,x,y):
  n=nodes.new('ShaderNode'+typ);n.label=name;n.location=(x,y);return n
 vor=nd('TexVoronoi','石子 · 6 毫米',-1012,-382);vor.voronoi_dimensions='3D';vor.feature='F1';vor.inputs['Scale'].default_value=151.13
 connect(g.outputs['Position'],vor.inputs['Vector'])
 snap=nd('ValToRGB','抛光石粒',-751,-425)
 rr=snap.color_ramp
 for el,pos,v in [(rr.elements[0],.263,.94),(rr.elements[1],.452,0.)]:
  el.position=pos;el.color=(v,v,v,1)
 connect(vor.outputs['Distance'],snap.inputs[0])
 speck=nd('ValToRGB','白石与黑砂',-433,-682)
 rr=speck.color_ramp;rr.interpolation='CONSTANT'
 rr.elements[0].position=.001;rr.elements[0].color=rgba('252C31')
 rr.elements[1].position=.639;rr.elements[1].color=rgba('DFDFD7')
 rr.elements.new(.418).color=rgba('777D79')
 connect(vor.outputs['Color'],speck.inputs[0])
 mix=nd('MixRGB','水磨石成品',-132,-259)
 connect(snap.outputs[0],mix.inputs[0]);connect(bs.inputs['Base Color'].links[0].from_socket,mix.inputs[1]);connect(speck.outputs[0],mix.inputs[2])
 connect(mix.outputs[0],bs.inputs['Base Color'])
speckle()
# Assign the finish to the upper face of this bay. Do not add a second plane
# over it: moving the base slab should take the paving with it.
block=one('结构楼板 · 留空梯井',floors[3].all_objects)
if block.data.users>1:block.data=block.data.copy()
mesh=block.data
slabfaces=[]
for p in mesh.polygons:
 if p.normal.z<.999:continue
 x,y,z=local301(block.matrix_world@p.center)
 if abs(x)<.341 and abs(y)<.342 and abs(z)<.012:slabfaces.append(p)
assert len(slabfaces)==1,(block.name,len(slabfaces))
mesh.materials.append(MAT['clTile']);slabfaces[0].material_index=len(mesh.materials)-1
zone('301/301 · 石材、收边与顶棚')
with room():
 with part('301 · 水磨石拼缝与走廊侧踢脚'):
  for v in seq(-4.20,4.20,15):
   line(v,-4.422,v,4.422,.00095,.0057,'clJoint')
   line(-4.201,v,4.20,v,.00103,.0057,'clJoint')
  for s in [-1,1]:
   for u in range(14):
    if s==1 and u not in range(2,12):continue
    v=-3.9+.60*u
    box(4.218*s,v,.073,.025,.597,.783,'porcelain')
    box(4.218*s,v,.0,.037,.599,.078,'slate')
    box(4.201*s,v,.855,.058,.594,.031,'tile2')
 with part('301 · 灯槽、天花线与护角'):
  for v in [-3.776,-1.374,1.374,3.776]:
   box(v,0,3.467,.121,8.659,.057,'milk')
  for sign in [-1,1]:
   box(sign*4.066,0,3.192,.294,8.63,.071,'whitewall')
   box(sign*4.034,0,3.166,.279,8.63,.025,'cream')
   box(0,sign*4.326,3.209,8.427,.256,.289,'whitewall')
   box(0,sign*4.238,3.188,8.422,.118,.024,'cream')
 with part('301 · 黑板灯与教室顶灯',.0013):
  for xx in [-2.676,0,2.676]:
   for y in [-2.654,-.079,2.58]:fluoro(xx,y,3.492,1.245,.143)
  for x in [-1.425,1.425]:fluoro(x,3.636,3.51,1.198,.218)
 # The motor body stays fixed. Blades share a single data block, with
 # individual pivots and small speed variations.
 spinners301=[]
 with asset('blades301','301 · 吊扇三片叶与连接板',.00073):
  cyl(0,0,-.007,.109,.029,'porcelain',32)
  cyl(0,0,-.012,.099,.008,'steel',28)
  for a0 in (0,120,240):
   with frame(0,0,0,a0):
    slab([(.086,-.022),(.148,-.036),(.165,.039),(.082,.019)],-.004,.013,'steel')
    slab([(.124,-.038),(.407,-.102),(.473,-.097),(.49,-.061),(.491,.022),(.477,.045),(.144,.043)],0,.009,'milk')
    for xx,yy in ((.142,-.016),(.146,.012),(.178,-.004)):
     cyl(xx,yy,-.004,.0045,.015,'alum',8)
 for j,p in enumerate([(-1.36,-1.506),(1.36,-1.506),(-1.36,1.497),(1.36,1.497)]):
  title='301 · 吊扇 '+str(j+1)
  with part(title+' 固定吊杆与电机',.00098):
   with frame(p[0],p[1],3.51,19+47*j):
    rod((0,0,0),(0,0,-.286),.016,'steel',10)
    cyl(0,0,-.062,.081,.062,'porcelain',18,.116)
    cyl(0,0,-.303,.101,.098,'alum',23)
    cyl(0,0,-.367,.058,.046,'steel',16,.104)
    cyl(0,0,-.347,.103,.0529,'porcelain',28)
    cyl(0,0,-.376,.052,.012,'milk',16)
  rotor=inst('blades301',p[0],p[1],3.51-.316,19+47*j,name=title+' 可动叶片')
  rotor['教室']=301;rotor['动作']='旋转';rotor['部件']='吊扇'
  rotor['转轴']=2;rotor['相对转速']=(.981,1.,.972,.993)[j]
  spinners301.append(rotor)
# A separate linked pair of chair / desk meshes with brighter blue polypropylene.
for typ,objects in [('课桌',desk),('座位',chairs)]:
 m=objects[1].data.copy();m.name='301 · 蓝面金属'+typ
 for j,key in enumerate(list(m.materials)):
  code=key.name.split('  ·  ')[-1]
  if code=='dblue':m.materials[j]=MAT['clDesk']
  if code=='seatblue':m.materials[j]=MAT['clEdge']
 for ob in objects.values():ob.data=m
