# SPDX-License-Identifier: GPL-3.0-or-later
def decorative_sprig(x,y,z,sc=.8):
 with frame(x,y,z):
  cyl(0,0,0,.163*sc,.381*sc,'Fcream',16,.217*sc)
  cyl(0,0,.343*sc,.227*sc,.058*sc,'Fmint',16)
  cyl(0,0,.394*sc,.213*sc,.004,'Foak',16)
  for j in range(31):
   t=tau*RNG.random()
   dx=cos(t);dy=sin(t)
   span=(.22+RNG.random()*.211)*sc
   top=(.837+RNG.random()*.433)*sc
   base=(dx*.073*sc,dy*.073*sc,.373*sc)
   mid=(dx*.44*span,dy*.44*span,top-.311*sc)
   rod(base,mid,.0069*sc,'Fpea',6,.0025*sc)
   edge=(span*dx,span*dy,top-.155*sc)
   ray=.084*sc
   geom([mid,(.77*span*dx+dy*ray,.77*span*dy-dx*ray,top-.132*sc),(.77*span*dx,.77*span*dy,top),(.77*span*dx-dy*ray,.77*span*dy+dx*ray,top-.132*sc),edge],[(0,1,2),(2,1,4),(0,2,3),(3,2,4)],['Fpea','Fsea','Fpea','Fsea'][j%4])
def accessories():
 with part('前厅 · 迎面两侧的浅色木饰与挂画',.003):
  for s in (-1,1):
   for x in [5.871,7.629]:
    box(s*x,8.22,1.346,1.348,.069,1.18,'Fteak')
    box(s*x,8.177,1.392,1.272,.026,1.082,'Fclear')
    box(s*x,8.158,1.946,1.039,.023,.071,'Fmint')
    title=['一粥一饭','当思来处不易','一丝一缕','恒念物力维艰'][(0 if s<0 else 2)+int(x<7 if s<0 else x>7)]
    ink(title,s*x,8.129,1.806,min(len(title)*.167,1.015),.197,'Fpt','kai')
    for j in range(5):
     xx=s*x+(.056*j-.159)
     zz=2.136+.034*j
     rod((xx,8.137,zz),(xx+.033,8.137,zz+.059),.014,'Fspice')
    rod((s*x-.177,8.14,2.112),(s*x+.128,8.14,2.274),.007,'Fpea')
   with frame(9.156*s,5.468,0,-s*90):
    box(0,-.012,1.458,3.813,.068,.959,'Fteak')
    box(0,-.049,1.516,3.656,.051,.838,'Ftrim')
    ink('惜食如金   节俭有我'if s>0 else '爱惜粮食   文明就餐',0,-.083,1.939,2.968,.256,'Fmenu','kai')
  # Return-facing lettering is readable from the serving bay.
  with frame(0,2.94,0.,180):
   box(0,.098,.01,8.417,.096,3.173,'Fmint')
   for j in range(88):box((j-43.5)*.095,.027,.063,.072,.079,3.077,'Fteak')
   box(0,-.029,1.508,4.801,.099,1.254,'Ftrim')
   box(0,-.092,1.639,4.331,.022,.018,'Fteak')
   ink('知 味 堂',0,-.092,2.224,2.513,.458,'Fmenu','kai')
   ink('怀化三中',0,-.109,1.795,.808,.145,'Fcream','song')
   for i in [-1,1]:
    x=3.19*i
    box(x,-.159,.015,1.877,.32,.81,'Ftrim')
    box(x,-.171,.826,1.936,.375,.075,'Fclear')
    for j in range(6):box(x+.305*(j-2.5),-.332,.047,.286,.024,.721,'Foak')
    for j in [-1,1]:
     for z in range(7):cyl(x+j*.261,-.176,.899+z*.023,.067,.052,'Fcream',18,.091)
  for j in [-1,1]:
   decorative_sprig(j*8.674,3.48,0,.964)
   decorative_sprig(j*4.752,7.926,0,.791)
 with part('前厅 · 南侧回收架与北侧雨伞收纳',.002):
  box(6.966,1.45,.021,4.724,.874,.803,'Fmetal')
  box(6.971,1.477,.806,4.732,.923,.079,'Fpolish')
  for k in range(4):
   x=6.967+(k-1.5)*1.155
   box(x,1.897,.104,1.146,.054,.623,'Fback')
   box(x,1.932,.573,.089,.049,.029,'Fmetal')
   basin(x,1.475,.886,.918,.593,.171)
  for x in [-9.055,-4.863]:
   box(x,1.825,.087,.408,.912,.152,'Ftrim')
   for a in [-1,1]:
    for b in [-1,1]:cyl(x+.186*a,1.825+.417*b,.009,.016,.565,'Fmetal',10)
    box(x+a*.186,1.825,.55,.026,.838,.029,'Fmetal')
   for k in range(6):box(x,1.825+.163*(k-2.5),.547,.379,.022,.019,'Fmetal')
  for z in [.373,.973,1.573,2.173]:
   box(8.863,2.376,z,.552,.543,.03,'Fmetal')
   for k in range(7):box(8.853,2.367,z+.056+.021*k,.354,.378,.014,'Fmint' if k%2 else 'Fsea')
  for i in [-1,1]:
   for j in [-1,1]:cyl(8.863+i*.252,2.376+j*.247,0.,.015,2.391,'Fmetal',8)
