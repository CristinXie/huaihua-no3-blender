# SPDX-License-Identifier: GPL-3.0-or-later
# The typography and fittings are demonstrative, not exact school signage.
def framed_board(x,y,z,w,h,color='teal',edgeM='alum'):
 box(x,y,z-h/2,w,.052,h,edgeM)
 box(x,y-.028,z-h/2+.033,w-.066,.012,h-.066,color)
 for xx in [x-w*.5+.057,x+w*.5-.057]:
  for zz in [z-h*.5+.051,z+h*.5-.051]:rod((xx,y-.035,zz),(xx,y-.044,zz),.011,'steel',12)
def wall_trim(x,y,w):
 box(x,y,.007,w,.067,.116,'slate')
 box(x,y+.011,.124,w,.045,.792,'porcelain')
 box(x,y-.003,.911,w,.069,.042,'marble')
 for i in range(1,4):box(x,y-.013,.121+i*.2,w,.004,.004,'grout')
 for p in seq(x-w*.5+.14,x+w*.5-.14,max(2,int(w/.297))):box(p,y-.013,.134,.004,.004,.765,'grout')
def pendant(x,y,z,angle,energy):
 with frame(x,y,0,angle):
  fluoro(0,0,z,1.208,.089)
  if energy:
   area_light(tag+' · 走廊灯',(0,0,z-.215),(0,0,.76),energy,1.145,.162,'FFF4E1')
def hall_details(f,s,h):
 # The lighting fixtures are held a few millimetres below the structure.
 dense=f<=3
 side='西'if s<0 else'东'
 end_x=s*1.842
 with part(tag+' · 轴线灯具、楼层牌与护墙',.0034):
  x=-s*2.622
  wall_trim(-s*1.421,154.874,2.057)
  wall_trim(-s*2.58,154.873,.26)
  wall_trim(-s*3.994,154.881,.223)
  # Exterior and stair-facing number plaques at both ends of every gallery.
  with frame(-s*.309,156.441,0,90*s):
   framed_board(0,-.126,1.846,.57,.83,'teal','steps')
   txt(str(f),0,-.166,1.937,.268,.382,'paper','bold',.013,res=3)
   txt('F L O O R',0,-.165,1.603,.324,.055,'paper','bold',.008,res=2)
   if dense:
    framed_board(1.051*s,-.103,1.55,1.021,.328,'teal','alum')
    txt('靠右慢行',1.051*s,-.144,1.555,.793,.158,'paper','bold',.005,res=2)
  with frame(end_x+.126,155.174):
   box(0,0,h-.496,4.118,.345,.306,'tile2')
   framed_board(0,-.198,h-.34,1.293,.26,'teal','titanium')
   txt(side+'端楼梯',0,-.237,h-.338,.846,.123,'paper','bold',.007,res=2)
  # Partition room sign. No claim is made about which class uses this space.
  with frame(-s*3.267,154.831):
   framed_board(0,0,2.982,.907,.293,'navy','alum')
   txt('备课室',0,-.035,2.989,.5,.156,'paper','bold',.006,res=2)
  if s>0:
   wall_trim(0,151.606,7.902)
   with frame(.021,151.601,0,180):
    framed_board(0,0,2.016,5.646,1.39,'paper','darkwood')
    signrow('公笃诚勇',0,-.044,2.042,1.108,.771,'deepred','kai',.033)
  for a in (-2.017,1.883):pendant(a,153.032,h-.201,0,34 if f<=3 else 0)
  with frame(end_x,162.274):
   box(0,0,h+h/2-.219,1.282,.337,.043,'alum')
   box(0,0,h+h/2-.241,1.195,.282,.026,'tube')
  if dense:
   for a in (-1.921,1.985):pendant(-s*2.123,158.641+a,h-.201,0,33)
   # Gentle fill under the higher stair flight.
   area_light(tag+' · 梯间顶光',(end_x,162.226,h+h/2-.285),(end_x,160.11,h/2+.319),61,1.111,.325,'F5F7FF')
   with frame(s*4.041,153.423,0,s*90):
    area_light(tag+' · 端窗漫射',(0,.198,1.997),(0,4.47,1.39),69,2.001,1.796,'E2F4FF')
    for x0 in (-1.47,1.47):
     box(x0,.13,1.315,.217,.027,.615,'whitewall')
     box(x0,.142,1.915,.191,.062,.021,'marble')
 if dense:
  with part(tag+' · 端厅花盆和壁灯'):
   for off in (-1.42,1.343):indoor_plant(s*3.604,153.315+off,.013,.84,'ivory',36)
   if s>0:
    indoor_plant(-3.63,151.947,.012,1.072,'wood',38)
    with frame(-4.995,153.236,0,180):
     for xx in (-.421,.421):cyl(xx,0,h-.65,.012,.465,'titanium',8)
     framed_board(0,0,h-.707,1.211,.344,'navy','alum')
     txt('东侧走廊',0,-.039,h-.706,.924,.188,'paper','bold',.011,res=2)
     box(0,.029,h-.845,1.139,.014,.273,'navy')
     txt('教学南廊',0,.036,h-.706,.924,.188,'paper','bold',.008,180,res=2)
   else:
    # Globe under the lintel. It illuminates the junction, not the corridor.
    with frame(3.673,152.799,0,90):
     for xx in [-.411,.411]:cyl(xx,0,h-.646,.011,.445,'titanium',8)
     framed_board(0,0,h-.673,1.167,.34,'teal','alum')
     txt('西侧楼梯',0,-.039,h-.674,.961,.178,'paper','bold',.011,res=2)
     box(0,.028,h-.809,1.093,.014,.272,'teal')
     txt('教学南廊',0,.035,h-.674,.921,.179,'paper','bold',.008,180,res=2)
