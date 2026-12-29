# SPDX-License-Identifier: GPL-3.0-or-later
"""The LED clock is the photographed moment, not a live clock or driver."""
def pixel_emitter():
 me=MAT['ledDot'];nt=me.node_tree;link=nt.links.new;bs=nt.nodes.get('Principled BSDF')
 p=mk(nt,'NewGeometry',-1490,256,'像素定位');sep=mk(nt,'SeparateXYZ',-1304,219,'墙面');link(p.outputs['Position'],sep.inputs[0])
 join=mk(nt,'CombineXYZ',-1118,206,'墙面坐标');link(sep.outputs[1],join.inputs[0]);link(sep.outputs[2],join.inputs[1])
 v=mk(nt,'VectorMath',-911,215,'小间距点阵');v.operation='SCALE';v.inputs['Scale'].default_value=143.2;link(join.outputs[0],v.inputs[0])
 fr=mk(nt,'VectorMath',-723,212,'单元');fr.operation='FRACTION';link(v.outputs[0],fr.inputs[0])
 dis=mk(nt,'VectorMath',-529,208,'灯珠半径');dis.operation='DISTANCE';dis.inputs[1].default_value=(.5,.5,0.);link(fr.outputs[0],dis.inputs[0])
 ramp=mk(nt,'ValToRGB',-283,230,'间隙');cr=ramp.color_ramp;link(dis.outputs[1],ramp.inputs[0]);cr.elements[0].color=rgba('FF3C33');cr.elements[0].position=.326;cr.elements[1].color=rgba('581916');cr.elements[1].position=.529
 link(ramp.outputs[0],bs.inputs['Emission Color']);link(ramp.outputs[0],bs.inputs['Base Color']);bs.inputs['Emission Strength'].default_value=2.28
pixel_emitter()
def hoodcam(x,y,z,s=1,angle=0):
 with frame(x,y,z,angle):
  rod((0,0,.046*s),(0,-.202*s,.046*s),.021*s,'silverTrim')
  cyl(0,-.165*s,-.046*s,.027*s,.101*s,'silverTrim')
  box(0,-.207*s,-.122*s,.126*s,.188*s,.113*s,'dust')
  box(0,-.221*s,-.034*s,.145*s,.221*s,.048*s,'oldWhite')
  box(0,-.313*s,-.114*s,.109*s,.045*s,.092*s,'inkStone')
  rod((0,-.329*s,-.067*s),(0,-.357*s,-.081*s),.037*s,'steelGrey',14)
  rod((0,-.351*s,-.074*s),(0,-.368*s,-.082*s),.024*s,'glassFrame',14)
  tubepts([(0,.017,.029*s),(.059*s,-.081*s,-.098*s),(.069*s,-.124*s,-.127*s),(.061*s,-.174*s,-.098*s)],.007*s,'nightDoor')
def grate(x,y,z,w,d,m='iron'):
 box(x,y,z,w,d,.021,'nightDoor')
 rect(x,y,z+.015,w,d,.034,.013,'steelGrey')
 for tx in seq(x-w*.463,x+w*.463,int(w/.043)):
  box(tx,y,z+.021,.023,d-.032,.011,m)
 box(x,y,z+.022,w-.011,.027,.014,m)
def access_landing():
 # Short cross stair links the existing graded west approach with the passage.
 zone(district(3)+'/02   高三部入口')
 old=db.objects['东院 · 红楼之间的铺地和上坡路']
 # The old approach rail at x=85.191 is continuous through the new portal.
 strip_mesh(old,lambda x,y,z:85.125<x<85.269 and 78.132<y<83.863 and z>3.03)
 with part('西楼门前 · 接坡台阶、石材与扶手'):
  with frame(85.664,80.971,SZ,-90):
   box(0,-.221,-.47,5.851,1.209,.477,'steps')
   for k in range(7):
    a=-2.785+k*.7956
    dh=(88.01-(80.971-a))*(SZ-LIBZ-.116)/24.407
    n=ceil(dh/.18)
    stair(a+.398,-.804-.273*n,-dh,.801,.273*n,dh,n,'granite','steps')
   for s in [-1,1]:
    x=2.713*s
    dep=(7.013+x)*.133
    railn=ceil(dep/.18)
    railing((x,-.811-.273*railn),(x,-.809),.039-dep,.942,'steel',.956,1,'chrome',.031)
    railing((x,-.819),(x,-.012),.021,.946,'steel',.796,1,'chrome')
  with frame(0,0,SZ):
   # The entry apron bridges the oblique sport terrace and the west corridor.
   box(102.231,80.86,-.094,7.794,14.116,.133,'stoneEntry')
   grate(103.134,84.086,.018,.724,.813,'steelGrey')
   with frame(101.365,81.131,.039):
    # Recessed cast utility cover, flush pavers and slip-resistant ribs.
    box(0,0,-.014,1.038,.941,.017,'steelGrey')
    box(0,0,.003,1.004,.907,.003,'stoneEntry')
    for i,u in enumerate(seq(-.442,.442,16)):
     for j,v in enumerate(seq(-.406,.406,15)):
      if .144<abs(u)<.252 and abs(v)<.04:continue
      rb(u,v,.006,.051,.018,.0034,29 if j%2==0 else -29,'granite')
    for t in [-1,1]:
     box(.213*t,0,.006,.081,.032,.002,'steelGrey')
     box(.213*t,0,.008,.063,.013,.002,'darkalu')
    rect(0,0,.006,.939,.853,.023,.003,'granite')
    rect(0,0,.006,.983,.899,.021,.003,'steelGrey')
access_landing()
with frame(105.874,80.971,SZ,-90):
 zone(district(5)+'/02   南翼转角 · 高三部入口正对面')
 with part('南翼转角 · 红砖梯间和连廊'):
  box(0,3.318,-.021,6.079,6.624,16.58,'redWest')
  box(.024,3.364,.006,6.157,6.842,.826,'redBase')
  box(3.329,1.725,-.084,.574,3.589,16.292,'redWest')
  box(5.991,4.913,.035,6.11,3.466,15.091,'redWest')
  box(5.983,3.221,.013,6.206,.317,.769,'redBase')
  flatroof(.025,3.314,16.633,6.592,7.262,.354,'redWest','roofd')
  box(0,3.312,16.368,6.633,7.255,.206,'redWest')
  for j in range(4):
   with frame(0,0,3.666*j):
    box(5.8,1.618,-.212,4.813,3.527,.237,'ashWall')
    box(5.82,0,-.114,4.815,.233,.142,'redWest')
    if j>0:
     box(5.86,0,.009,4.82,.217,.885,'redWest')
     slimrail((3.352,0),(8.299,0),.897,.288)
    window(5.343,3.125,.732,2.173,1.991,'closedPane','sash',3)
    door(7.238,3.096,0,1.104,2.287,'wood2','sash')
    # Only the northern side of the return has the outside units
    with frame(-3.103,3.18,0,-90):
     window(1.605,-.067,.81,1.947,2.068,'mirror5','sash',3)
     if j>0:louvered_ac(2.529,-.117,.096,.953,.659)
    with frame(0,6.673,0,180):
     box(0,-.021,3.299,6.291,.283,.087,'claret')
     if j>0:
      louvered_ac(2.584,-.011,1.223,.941,.728)
      drainpipe(2.354,-.088,-.03,3.697,.047,'polyDrain')
   for p in [(-2.214,-.036),(.341,-.036)]:
    if j<2:continue
    box(p[0],p[1],3.666*j+2.062,.068,.129,.532,'silverTrim')
  box(6.088,3.365,14.465,5.949,6.811,.232,'ashWall')
  box(6.114,.058,14.662,5.961,.242,.653,'redWest')
  # Overhead rain pipe runs down the west facade behind the fascia.
  drainpipe(-1.568,-.105,.012,16.37,.058,'polyDrain')
  for z in [.205,.873,3.51,5.926,8.915,12.217]:cyl(-1.568,-.105,z,.067,.051,'polyDrain',14)
  rod((-1.568,-.111,.852),(-1.568,-.239,.852),.051,'polyDrain',12)
  rod((-1.568,-.232,.852),(-1.568,-.245,.852),.041,'nightDoor',12)
 with part('门头 · 铜边红底、灯箱与背架',.005):
  box(-.122,-.204,3.536,5.869,.317,1.291,'powderRed')
  plate(-.122,-.369,3.525,5.892,1.312,.049,.094,'boardTrim')
  box(-.14,-.206,3.515,5.922,.383,.052,'boardTrim')
  for x in [-2.792,-1.919,-.701,.487,1.629,2.54]:
   box(x,-.13,3.526,.064,.259,1.23,'claret')
  # Electrical trunking, fly leads and small cameras
  box(.06,-.072,2.923,5.869,.081,.099,'oldWhite')
  box(-2.832,-.072,2.98,.079,.071,.561,'oldWhite')
  for x in [.079,1.606]:
   box(x,-.079,2.93,.067,.075,.602,'oldWhite')
   hoodcam(x,-.079,3.267,.846,9.56 if x<1 else -11.224)
  for z in [2.76,2.831]:
   tubepts([(2.371,-.127,3.609),(2.39,-.129,z+.150),(2.442,-.129,z),(3.029,-.132,z),(3.378,-.203,z)],.012,'silverTrim',6)
 placard('不让任何一个学生掉队',-.134,-.436,4.161,5.483,.642,'boardGold','song',.085,res=5,bev=.003)
 with part('雨篷 · 镀锌钢板与挑梁'):
  ramp(-1.634,3.126,-.704,-.027,2.591,2.789,.037,'pearl')
  box(.745,-.692,2.537,4.761,.053,.063,'silverTrim')
  for x in [-1.482,-.511,.493,1.59,2.821]:
   beam((x,-.069,2.493),(x,-.553,2.602),.029,.042,'steelGrey')
   beam((x,-.058,2.735),(x,-.629,2.562),.027,.044,'silverTrim')
  with frame(.781,-.159,.899):
   box(0,.061,0,3.124,.153,1.691,'ledFace')
   plate(0,-.027,-.028,3.184,1.748,.047,.122,'glassFrame')
   for z in [.209,1.114]:box(0,.106,z,3.239,.123,.062,'iron')
   for x in [-1.56,1.56]:
    for z in [.014,.792,1.665]:rod((x,-.074,z),(x,-.093,z),.008,'steel',7)
 zone(district(5)+'/03   倒计时屏 · 照片时刻')
 for title,x,z,w,h in [('今天距2027年6月7日高考',.781,2.251,2.714,.187),('只 有',-.055,1.665,.682,.222),('291',.823,1.704,.792,.363),('天',1.496,1.677,.313,.229),('2026年08月19日  16:02:42',.781,1.139,2.569,.162)]:
  o=placard(title,x,-.181,z,w,h,'ledDot','song' if title!='天' else'bold',.004,4,0)
  o.name='倒计时 · '+title;o['时间说明']='照片原样静态显示 · 可单独选取替换'
