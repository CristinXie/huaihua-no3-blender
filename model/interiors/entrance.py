# SPDX-License-Identifier: GPL-3.0-or-later
"""Connect the inferred rear of the lecture room to the model's library
stair. The entrance threshold, upper landing, walls and intermediate flight
all use the physical levels of the two existing wings."""
sitegroup('02  入口、玻璃移门与六级短梯')
frontY=97.461
def woodleaf(w,sg,h=2.258):
 with frame(sg*w*.5,0,0):
  for side in [-1,1]:
   box(side*(w/2-.058),0,.0,.116,.068,h,'frToffee')
  box(0,0,.0,w-.218,.068,1.124,'frToffee')
  box(0,0,h-.233,w-.218,.068,.233,'frToffee')
  window(0,.0,1.114,w-.189,h-1.332,'glass','frOil',1,0,.046,sill=False,deep=.071)
  for side in [-1,1]:
   y=side*.041
   box(0,y,.049,w-.086,.014,.151,'titanium')
   box(0,y,.277,w-.242,.021,.709,'wood')
   box(0,side*.056,.312,w-.321,.013,.647,'frToffee')
   xp=sg*(w/2-.076)
   box(xp,side*.039,.87,.068,.017,.211,'chrome')
   rod((xp,side*.037,.98),(xp,side*.101,.98),.0139,'chrome',10)
   rod((xp,side*.101,.98),(xp-sg*.133,side*.101,.98),.015,'chrome',10)
   rod((xp,side*.035,.922),(xp,side*.051,.922),.014,'frPorch',11)
   box(0,y,h-.191,.168,.021,.089,'brass')
   txt('推'if side==-1 else'拉',0,side*.058,h-.151,.05,.048,'darkwood','bold',.004,0 if side==-1 else 180,res=2)
with frame(0,0,HZ):
 with part('门厅 · 原大台阶至报告厅的活动空间'):
  # A small sloping sill connects the last granite stair to the new floor.
  incline(31.08,31.449,94.021,100.881,-.036,.002,.031,'granite')
  box(32.991,97.468,-.029,3.096,6.718,.031,'frBase')
  box(33.481,102.568,-.029,2.049,3.707,.031,'frBase')
  box(32.689,94.094,0,3.719,.138,3.051,'porcelain')
  box(31.715,100.84,0,1.623,.144,3.061,'porcelain')
  box(32.548,102.601,0,.143,3.51,3.843,'porcelain')
  box(33.56,104.352,0,1.966,.13,3.894,'porcelain')
  box(34.518,98.078,0,.136,8.107,3.846,'porcelain')
  box(34.488,104.246,.0,.148,.301,3.915,'porcelain')
  box(32.679,97.493,3.028,3.771,6.852,.053,'whitewall')
  box(33.496,102.633,3.808,2.012,3.521,.107,'whitewall')
  box(33.469,100.903,3.031,2.019,.098,.841,'whitewall')
  for x in [31.629,32.43,33.231,34.032]:
   box(x,97.5,.002,.0058,6.677,.0011,'grout')
  for y in seq(94.581,100.181,8):
   box(32.928,y,.002,3.01,.006,.0012,'grout')
  for x in [31.611,33.823]:
   for y in [94.784,96.078,97.366,98.652,99.938]:
    cyl(x,y,2.986,.107,.05,'alum',18)
    cyl(x,y,2.98,.081,.014,'frLamp',18)
  for y in [101.673,103.696]:
   cyl(33.505,y,3.777,.12,.058,'milk',19)
   cyl(33.505,y,3.77,.102,.018,'frLamp',19)
  for y in [94.185,100.724]:
   box(31.692,y,0,1.724,.08,.12,'frPorch')
  for x in (31.183,31.22,31.263):
   box(x,97.454,-.026+(x-31.183)*.10,.022,6.471,.004,'steel')
  for i in [-1,1]:
   box(31.059,frontY+3.401*i,-.026,.417,.172,3.077,'slate')
  with frame(30.917,frontY,-.034,-90):
   # The two centre panels slide fully aside against the side lights.
   for s in [-1,1]:
    with frame(2.257*s,0,0):
     window(0,0,.011,2.161,2.411,'glass','darkalu',2,0,.065,sill=False)
    for dx in [1.759]:
     with frame(s*dx,.139,.014):
      window(0,0,0,1.149,2.388,'clear','darkalu',1,0,.063,sill=False)
      for side in [-1,1]:
       x=-s*.471
       rod((x,side*.113,.855),(x,side*.113,1.603),.021,'chrome',14)
       for z in [.926,1.537]:rod((x,.0,z),(x,side*.113,z),.014,'chrome',11)
    box(s*2.246,-.016,1.011,2.142,.012,.125,'teal')
    txt('怀 化 三 中    |    图 书 馆',s*2.246,-.026,1.071,1.411,.071,'paper','bold',.005,res=2)
    box(s*3.34,.04,.05,.097,.183,2.91,'darkalu')
   box(0,.056,2.386,6.81,.293,.169,'slate')
   window(0,.016,2.526,6.75,.519,'seas','darkalu',6,0,.058,sill=False)
   box(0,-.098,2.379,2.166,.078,.266,'darkalu')
   txt('图 书 馆',0,-.147,2.495,1.035,.154,'textgold','kai',.017,res=3)
 with part('门厅 · 短梯与扶手'):
  x=33.54;start=99.313;run0=2.193
  stair(x,start,.003,1.926,run0,LAST,6,'frBase','frPorch',True,.014)
  box(33.511,102.919,-.009,1.999,2.845,LAST+.012,'frBase')
  for i in range(6):
   for off in [.052,.082]:box(x,start+i*run0/6+off,.003+LAST*(i+1)/6,1.879,.014,.002,'brass')
  for sgn in [-1,1]:
   xx=x+sgn*.807
   a=(xx,start-.051,.893);b=(xx,start+run0,1.921)
   rod(a,b,.035,'frOil',13)
   rod((xx,start+run0,1.921),(xx,start+run0+.396,1.921),.035,'frOil',13)
   for j in range(4):
    y=start+j/3*run0;z=.904+j/3*LAST
    rod((xx,y,z-.106),(xx,y,z),.012,'chrome',9)
    rod((xx,y,z-.106),(xx+sgn*.14,y,z-.106),.013,'chrome',8)
    rod((xx+sgn*.116,y,z-.106),(xx+sgn*.158,y,z-.106),.041,'chrome',13)
    if sgn<0 and j<3:
     zz=.003+LAST*(1+2*j)/6
     cyl(xx,y+.031,zz,.022,z-zz-.015,'chrome',12)
     cyl(xx,y+.031,zz,.046,.042,'steel')
  # Balustrade protects the open side of the short stair.
  railing((32.596,99.34),(32.596,100.87),.15,.816,'steel',.58,True,'frOil',.866)
 with part('门厅 · 书目展架与指引',.0015):
  with frame(34.428,96.86,.01,-90):
   box(.12,.0,.084,4.773,.09,2.832,'frToffee')
   for x in [-2.061,2.284]:box(x,-.066,.127,.041,.062,2.781,'frOil')
   box(.137,-.085,2.009,4.312,.086,.657,'frOil')
   txt('书 香 满 园',.164,-.134,2.348,2.717,.337,'brass','kai',.027,res=4)
   for k in [0,1,2]:
    xx=.113+(k-1)*1.394
    # Custom shallow, open stacks for the lobby.
    box(xx,-.132,.109,1.333,.281,1.641,'frOak')
    box(xx,-.28,.12,1.239,.033,1.555,'frRose')
    for j in range(4):
     base=.191+j*.369
     box(xx,-.367,base,1.337,.318,.042,'wood')
     for side in [-1,1]:box(xx+side*.634,-.374,base,.057,.327,.366,'wood')
     pos=xx-.571
     while pos<xx+.483:
      w=rnd(.028,.061);hh=rnd(.183,.294);cc=pick(BOOK)
      box(pos+w/2,-.373,base+.043,w,.182,hh,cc)
      box(pos+w/2,-.467,base+.054,w*.87,.005,.019,'paper')
      if w>.036:box(pos+w/2,-.468,base+hh-.023,.013,.005,.048,'ivory')
      pos+=w+.003
  with frame(34.411,100.461,.222,-90):
   box(0,0,1.583,1.497,.081,.691,'frToffee')
   box(0,-.047,1.617,1.438,.03,.612,'teal')
   ink('学术报告厅',-.045,-.067,1.935,1.019,.176,'paper')
   ink('图书馆',.383,-.067,1.693,.316,.065,'paper')
   for a,b in [((-.516,-.071,1.712),(-.102,-.071,1.712)),((-.517,-.071,1.712),(-.411,-.071,1.787)),((-.517,-.071,1.712),(-.411,-.071,1.637))]:rod(a,b,.009,'chalk',8)
  # From the audience, the turn to the library lobby is to the left.
  with frame(32.64,103.049,LAST+.006,90):
   box(0,.007,.884,1.671,.054,.836,'frOil')
   box(0,-.026,.924,1.606,.023,.748,'teal')
   ink('图书馆门厅',.161,-.039,1.389,1.041,.201,'paper')
   ink('小心台阶',.197,-.039,1.097,.68,.122,'frWhite')
   for p,q in [((-.68,1.296),(-.397,1.296)),((-.68,1.296),(-.543,1.439)),((-.68,1.296),(-.543,1.153))]:
    rod((p[0],-.047,p[1]),(q[0],-.047,q[1]),.017,'frWhite',8)
   box(0,-.019,.004,2.161,.077,.114,'frPorch')
  indoor_plant(33.929,94.508,.004,1.314,'ivory',26)
  indoor_plant(31.747,100.384,.005,.943,'ivory',25)
 frlight('入口灯',(32.691,96.911,2.845),(32.691,96.911,.736),198,1.676,4.623)
 frlight('短梯灯',(33.552,102.549,3.574),(33.412,101.551,1.161),109,1.25,1.66)
 frlight('图书架',(33.16,96.832,2.795),(34.427,96.862,1.296),73,.477,3.73)
with auditorium(),frame(rearpos,YBACK,LAST):
 with part('门厅 · 报告厅双扇门框',.002):
  for sgn in [-1,1]:
   box(sgn*.971,0,.003,.119,.396,2.457,'frToffee')
   for dy in [-.191,.191]:box(sgn*.987,dy,.006,.173,.071,2.467,'frToffee')
   box(sgn*.993,-.232,.035,.022,.016,2.389,'frOil')
  for dy in [-.191,.191]:box(0,dy,2.341,2.131,.079,.155,'frToffee')
  box(0,0,2.309,1.96,.391,.134,'frToffee')
  box(0,0,-.006,1.819,.431,.016,'frPorch')
  box(0,-.228,2.366,1.435,.103,.268,'frOil')
  txt('学 术 报 告 厅',0,-.291,2.498,1.041,.157,'gold','bold',.008,res=2)
  for sgn in [-1,1]:
   with frame(sgn*.894,.252,.016,-90*sgn):
    woodleaf(.878,-sgn)
